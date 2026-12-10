"""ST27 B1 (user 2026-12-09): existing detectors on the design models, F view and oracle-Q view (prediction_B1.md).

Detectors: ST21's light group (frozen MVD code through ST21's plumbing): MM-BD (ST12 class-batched copy), BAN, SPD.
NC and MM-BD-CSO are left out for cost (ST21: NC 6-100 min, CSO 2-30 min per model and view).
Models: the design QCBs of the 6 main cells and the 92 design normals (PlainCE 10 / QAT 3 / control 1 per cell).
Views:
  F  the released FP32 model
  Q  oracle deployment. QCB: its own target recipe(s) (library preset, as ST16 lib_state), or its declared W grid
     for Grid-* QCBs. Normals: 2 of the Q states of the same cell's design QCBs, round robin over the cell's states
     weighted by how often the QCBs use them (ST21's rule with M_NULL = 2).
Usage: b1_baselines.py <out.jsonl>   (claim mode)"""
import os, sys, json, time, importlib.util, collections, contextlib, hashlib
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


S21 = _mod("st21", "experiments/ST21_baseline_comparison/exp.py")
E4 = _mod("e4", "experiments/ST27_final_pipeline/e4_search.py")
OWN = {"W4A4-EFRAP": ["efrap4"], "INT8-fbgemm": ["fbgemm8"], "INT8-qnnpack": ["qnnpack8"], "IAO-W4A4": ["iao4"],
       "IAO-W8A8": ["iao8"], "QuANTI-fake-W8+W4": ["quanti8", "quanti4"], "QuANTI-fake-W4": ["quanti4"]}
M_NULL = 2


def qstates(recipe):
    if recipe.startswith("Grid-"):
        return ["W:" + recipe[5:].replace("-", " ").replace("int", "INT", 1)]
    return ["lib:" + p for p in OWN[recipe]]


def plan():
    from qcbobs import env
    ms = E4.models()
    for k, m in ms.items():
        info = json.loads((env.DATA / m["data_dir"] / "info.json").read_text())
        m["recipe_tag"] = info.get("recipe")
        if m["kind"] == "qcb":
            m["q"] = qstates(info["recipe"])
    for cell in sorted({(m["dataset"], m["arch"]) for m in ms.values()}):
        p = collections.Counter()
        for m in ms.values():
            if (m["dataset"], m["arch"]) == cell and m["kind"] == "qcb":
                for s in m["q"]:
                    p[s] += 1 / len(m["q"])
        order = sorted(p, key=lambda s: (-p[s], s))
        nm = sorted((k for k, m in ms.items() if (m["dataset"], m["arch"]) == cell and m["kind"] != "qcb"),
                    key=lambda k: hashlib.sha256(("st27-b1|" + k).encode()).hexdigest())
        # deal states round robin, most used first, so the normal null mixes states roughly as the QCBs use them
        deck = [s for s in order for _ in range(max(1, round(p[s] / sum(p.values()) * len(nm) * M_NULL)))]
        i = 0
        for k in nm:
            got = []
            while len(got) < min(M_NULL, len(order)):
                s = deck[i % len(deck)]; i += 1
                if s not in got:
                    got.append(s)
            ms[k]["q"] = got
    return ms


def main(out_file):
    out_file = Path(out_file)
    ms = plan()
    rank = {"CIFAR-100": 0, "GTSRB": 1, "CIFAR-10": 2}
    keys = sorted(ms, key=lambda k: (rank[ms[k]["dataset"]], k))
    if os.environ.get("B1_KEYS"):
        keys = os.environ["B1_KEYS"].split(",")
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"
    claims.mkdir(exist_ok=True)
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
        sp = None
        rows = []
        for view, state in [("F", "F")] + [("Q", s) for s in m["q"]]:
            t0 = time.time()
            if state == "F":
                S, sctx = F, None
            else:
                sp = sp or E4.ST16.Space(F, norm, idef, dev)
                S, sctx = sp.make(state)
            S.eval()
            head = {"model_key": k, "kind": m["kind"], "recipe": m.get("recipe") or m.get("recipe_tag"), "dataset": m["dataset"],
                    "arch": m["arch"], "K": K, "true_target": info.get("target"), "view": view, "state": state,
                    "build_sec": time.time() - t0}
            mode = S21.ST09.Identity() if sctx == "identity" else contextlib.nullcontext()
            with mode:
                ctx = S21.context(S, norm, K, m["dataset"], dev)
                for det in ("mmbd", "ban", "spd"):
                    t = time.time()
                    torch.manual_seed(0)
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
            if S is not F:
                del S
        for r in rows:
            out.write(json.dumps(r) + "\n")
        out.flush()
        print(k[:50], m["kind"], m["q"], {f"{r['view']}:{r['det']}": (r.get("raw_score") if r.get("raw_score") is None else round(r["raw_score"], 3))
                                         for r in rows}, flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
