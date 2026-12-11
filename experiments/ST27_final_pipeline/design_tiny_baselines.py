"""ST27 BLT1 (prediction_BLT1.md): the existing detectors on the TinyImageNet design models, oracle-Q view only.
Models (U2 rows): PlainCE 12, QCB 10, T8 4, NEW 3 (QAT/control left out for cost). Q state: the QCB's own deployment
state(s) (B1.qstates of its recipe); every PlainCE gets 1 state dealt round robin from the QCBs' states, weighted by use
(B1's rule). The per-detector calls are those of final_baselines.py (MM-BD, BAN, SPD through ST21) and final_barbie.py
(BARBIE, split layer2 only); ST21 gets a TinyImageNet labelled pool by its own rule (quant_cal + detector_probe of the test
split). No final-cohort model is touched.
Usage: design_tiny_baselines.py <bl|barbie> <out.jsonl>   (claim mode; env FB_KEYS, BLT1_DETS; use separate output
directories for bl and barbie: the claims and the done set are per directory)"""
import os, sys, json, glob, time, hashlib, contextlib, collections, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
sys.path.insert(0, str(ROOT / "src"))


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def plan(FB, U2):
    from qcbobs import env
    P = {}
    for f in glob.glob(str(ROOT / "runs/ST27_U2_20261211/results/*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); P[r["model_key"]] = r
    ms = U2.models_all()
    out = {}
    for k, r in P.items():
        if r["dataset"] != "TinyImageNet" or k not in ms or r["kind"] not in ("qcb", "plain"):
            continue
        m = dict(ms[k]); info = json.loads((env.DATA / m["data_dir"] / "info.json").read_text())
        m.update(role="qcb" if r["kind"] == "qcb" else "bank", kind=r["kind"], recipe_tag=info.get("recipe"))
        if r["kind"] == "qcb":
            m["q"] = FB.B1.qstates(info["recipe"])
        out[k] = m
    p = collections.Counter()
    for m in out.values():
        if m["role"] == "qcb":
            for s in m["q"]:
                p[s] += 1 / len(m["q"])
    order = sorted(p, key=lambda s: (-p[s], s))
    nq = sorted((k for k, m in out.items() if m["role"] != "qcb"), key=lambda k: hashlib.sha256(("st27-blt1|" + k).encode()).hexdigest())
    deck = [s for s in order for _ in range(max(1, round(p[s] / sum(p.values()) * len(nq))))]
    for i, k in enumerate(nq):
        out[k]["q"] = [deck[i % len(deck)]]
    return out


def tiny_pool(S21):
    import numpy as np
    orig = S21.labelled_pool
    base = Path("/workspace/etri_iitp/JS/Data/datasets/cifar100_coarse20_and_tinyimagenet")

    def pool(dataset):
        if dataset != "TinyImageNet":
            return orig(dataset)
        if dataset not in S21._POOL:
            z = np.load(base / "tinyimagenet.npz")
            roles = json.loads((base / "manifests/tinyimagenet.json").read_text())["datasets"]["tinyimagenet"]["roles"]
            idx = np.concatenate([np.asarray(roles["quant_cal"]["indices"]), np.asarray(roles["detector_probe"]["indices"])])
            S21._POOL[dataset] = (z["x_test"][idx], z["y_test"][idx].astype(np.int64))
        return S21._POOL[dataset]
    S21.labelled_pool = pool
    S21.context.__globals__["labelled_pool"] = pool


def main(which, out_file):
    U2 = _mod("u2", "u2_eps.py")
    FB = _mod("fb", "final_baselines.py")
    S21, E4 = FB.S21, FB.E4
    tiny_pool(S21)
    from qcbobs import barbie as BB
    ms = plan(FB, U2)
    keys = sorted(ms, key=lambda k: (ms[k]["role"] != "qcb", not k.startswith("T8"), k))
    if os.environ.get("FB_KEYS"):
        keys = os.environ["FB_KEYS"].split(",")
    out_file = Path(out_file)
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k in keys:
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        m = ms[k]
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        sp = E4.ST16.Space(F, norm, idef, dev)
        rows = []
        for state in m["q"]:
            head = {"model_key": k, "role": m["role"], "kind": m["kind"], "fam": m.get("fam"), "recipe": m.get("recipe_tag"),
                    "dataset": m["dataset"], "arch": m["arch"], "K": K, "true_target": info.get("target"), "view": "Q", "state": state}
            S, sctx = sp.make(state); S.eval()
            for p in S.parameters():
                p.requires_grad_(False)
            mode = S21.ST09.Identity() if sctx == "identity" else contextlib.nullcontext()
            if which == "bl":
                with mode:
                    ctx = S21.context(S, norm, K, m["dataset"], dev)
                    for det in os.environ.get("BLT1_DETS", "mmbd,ban,spd").split(","):
                        t = time.time(); torch.manual_seed(0)
                        try:
                            if det == "mmbd":
                                res = S21.mmbd(S, norm, K, dev)
                            elif det == "spd":
                                res = S21.slim(det, S21.BL.run_spd(ctx, S21.BL.Deadline.after(S21.WALL)))
                            else:
                                res = S21.slim(det, S21.BL.run_ban(ctx, S21.BL.Deadline.after(S21.WALL), lambda: None))
                        except Exception as e:  # noqa: BLE001
                            res = {"status": "ERROR", "reason": repr(e)[:300]}
                        rows.append(head | {"det": det} | res | {"sec": time.time() - t})
                        torch.cuda.empty_cache()
            else:
                ctx_mode = (lambda: S21.ST09.Identity()) if sctx == "identity" else contextlib.nullcontext
                t = time.time()
                try:
                    seed = int(hashlib.sha256(f"barbie|{k}|Q|{state}|layer2".encode()).hexdigest(), 16) % (1 << 31)
                    res = BB.run(S, norm, K, "layer2", dev, idef.cal[:8].to(dev), ctx_mode, seed, one_at_a_time="quanti" in state)
                    rows.append(head | {"det": "barbie", "status": "OK"} | res | {"sec": time.time() - t})
                except Exception as e:  # noqa: BLE001
                    rows.append(head | {"det": "barbie", "status": "ERROR", "reason": repr(e)[:300], "sec": time.time() - t})
            del S
            torch.cuda.empty_cache()
        for r in rows:
            out.write(json.dumps(r) + "\n")
        out.flush()
        print(k[:44], m["role"], m["q"], [(r["det"], r.get("status"), r.get("raw_score")) for r in rows], flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
