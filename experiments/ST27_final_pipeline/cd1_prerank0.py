"""ST27 CD1 (prediction_CD1.md): would a depth-0 class pre-rank put the true target among the candidates of the 32x32 QCBs
the final method missed? Diagnosis with the true target only for reading the rank; no method change.
For each missed 32x32 QCB (final cohort, p > .05) and each of its 5 selected states (stored final row):
  depth-0 pre-rank = the input arm's search (E4.search, eps .25 * RMS(cal[0:500]), 16 images per step) run for 20 steps for
  every class, gains on cal[500:700] (the pre-rank images of the latent pre-rank); rank of the true target among all classes.
Also stored: whether the target was in the state's latent candidate list C (stored row).
Usage: cd1_prerank0.py <out.jsonl>   env CD1_KEYS, CD1_THREADS (4), CD1_DEVICE (cpu), CD1_SMOKE (steps 2, 2 states)"""
import os, sys, json, time, hashlib, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("fa", HERE / "final_analyze_v3.py"); FA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FA)
spec = importlib.util.spec_from_file_location("al1", HERE / "al1_actq_localize.py"); AL1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(AL1)
E, E4 = AL1.E, AL1.E4
from qcbobs import models as QM                                   # noqa: E402
EPS, STEPS, NIMG, CHUNK = .25, 20, 16, 16


def seed(*p):
    return int(hashlib.sha256("|".join(map(str, ("cd1",) + p)).encode()).hexdigest(), 16) % (1 << 31)


def missed():
    R = FA.rows(ROOT / "runs/ST27_FINALV3_20261211/results/*.jsonl")
    M = {m["model_key"]: m for m in json.loads((HERE / "final_cohort_v3.json").read_text())["models"]}
    out = []
    for c in sorted({(m["dataset"], m["arch"]) for m in M.values()}):
        bank = [R[k] for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank" and k in R]
        if len(bank) < 19:
            continue
        for k, m in sorted(M.items()):
            if (m["dataset"], m["arch"]) != c or m["role"] != "qcb" or k not in R:
                continue
            p, _ = FA.p_and_class(bank, R[k])
            if p > .05:
                out.append((k, m, R[k], round(p, 3)))
    return out


def main(out_file):
    torch.set_num_threads(int(os.environ.get("CD1_THREADS", "4")))
    dev = torch.device(os.environ.get("CD1_DEVICE", "cpu"))
    smoke = bool(os.environ.get("CD1_SMOKE"))
    ms = missed()
    if os.environ.get("CD1_KEYS"):
        ms = [x for x in ms if x[0] in os.environ["CD1_KEYS"].split(",")]
    claims = Path(out_file).parent / "claims"; claims.mkdir(exist_ok=True)
    done = {json.loads(l)["model_key"] for f in Path(out_file).parent.glob("*.jsonl") for l in open(f) if l.strip()}
    out = open(out_file, "a")
    for k, m, r, p in ms:
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        F, norm, info = QM.load(m["data_dir"], str(dev)); F.eval()
        for q in F.parameters():
            q.requires_grad_(False)
        K = int(info["num_classes_w"]); tgt = int(info["target"])
        _, idef = E.ST15.images(m["dataset"])
        xo, xr = idef.cal[:500].to(dev), idef.cal[500:700].to(dev)
        yo, yr = E4.E._labels(F, norm, xo, dev), E4.E._labels(F, norm, xr, dev)
        rms_x = float(xo.pow(2).mean().sqrt())
        sp = E4.ST16.Space(F, norm, idef, dev)
        row = {"model_key": k, "dataset": m["dataset"], "arch": m["arch"], "recipe": FA.meta(m).get("recipe"), "target": tgt, "K": K,
               "p_final": p, "states": {}}
        states = r["states"][:2] if smoke else r["states"]
        for s in states:
            S, ctx = sp.make(s)
            for q in S.parameters():
                q.requires_grad_(False)
            base = E4.clean_pred(S, ctx, F, norm, xr)
            gen = torch.Generator().manual_seed(seed(k, s))
            g = []
            for c0 in range(0, K, CHUNK):
                cc = list(range(c0, min(K, c0 + CHUNK)))
                D = E4.search(S, ctx, F, norm, xo, yo, cc, torch.zeros((len(cc),) + tuple(xo.shape[1:]), device=dev),
                              EPS * rms_x, 2 if smoke else STEPS, NIMG, gen, dev)
                g += E4.gains(S, ctx, F, norm, D, cc, xr, yr, dev, base)
            order = sorted(range(K), key=lambda c: -g[c])
            row["states"][s] = {"target_rank": order.index(tgt) + 1, "target_gain": round(g[tgt], 5), "top5": order[:5],
                                "target_in_latent_C": tgt in r["per"][s]["C"], "target_in_A": tgt in r["per"][s]["A"]}
            del S
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k, f"{row['sec']:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
