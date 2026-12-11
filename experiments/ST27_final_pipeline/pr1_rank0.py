"""ST27 PR1 (prediction_PR1.md): depth 0 in the class pre-rank.
Per model and state (the 5 states of its U2 row, i.e. v2.9's), stores every class's pre-rank gain
  - at the three rule-M boundaries: v2.9's latent pre-rank recomputed with the same code, seeds and numbers
    (budget .25 * sqrt(numel) * RMS of F's representation, 20 steps x 16 images, all classes, search on cal[0:500],
    gains on cal[500:700]); boundaries whose tail check fails are skipped as in v2.9;
  - at depth 0 (the input): the same pre-rank in the input space (E4.search, F condition, the U2 budget rule
    eps .25 * sqrt(chw) * RMS of the cal[0:500] images, 20 steps x 16 images, all classes, gains on cal[500:700]).
The combination rules are applied offline (pr1_analyze.py). Order: QCBs first (TinyImageNet, then 32x32), then the rest.
Usage: pr1_rank0.py <out.jsonl>   (claim mode; env PR1_KEYS)"""
import os, sys, json, time, math, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("u2", HERE / "u2_eps.py")
U2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(U2)
V29, E4, U1, SP2, V27 = U2.V29, U2.E4, U2.U1, U2.SP2, U2.V27
EPS0, RANK_STEPS, NRANK = .25, V29.RANK_STEPS, 200


def u2_rows():
    d = {}
    for f in sorted((ROOT / "runs/ST27_U2_20261211/results").glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def latent_ranks(S, ctx, F, norm, xo, yo, xr, yr, K, arch, key, s, dev, ch):
    out, tails = {}, {}
    for p in V29.POS[arch]:
        hFo, hSo = U1.feats(F, None, norm, xo, p), U1.feats(S, ctx, norm, xo, p)
        with torch.no_grad(), SP2.mode(ctx):
            d = float((U1.tail(S, hSo[:250], p) - S(norm(xo[:250]))).abs().max())
        tails[str(p)] = round(d, 6)
        if d > 1e-3:
            continue
        hFr, hSr = U1.feats(F, None, norm, xr, p), U1.feats(S, ctx, norm, xr, p)
        r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
        b = V29.lat_base(S, ctx, F, hSr, hFr, p)
        gen = torch.Generator().manual_seed(V29.sd(key, s, p, "rank"))
        g = []
        for c0 in range(0, K, ch):
            ks = list(range(c0, min(K, c0 + ch)))
            V = V29.lat_search(S, ctx, F, hSo, hFo, yo, ks, RANK_STEPS, gen, dev, p, r_)
            g += U1.gains_on(S, ctx, F, V, ks, hSr, hFr, yr, b, p)
        out[str(p)] = [round(v, 5) for v in g]
        del hFo, hSo, hFr, hSr
        torch.cuda.empty_cache()
    return out, tails


def input_rank(S, ctx, F, norm, xo, yo, xr, yr, K, key, s, dev, ch, rms_x):
    base = E4.clean_pred(S, ctx, F, norm, xr)
    gen = torch.Generator().manual_seed(V29.sd(key, s, "d0", "rank"))
    g = []
    for c0 in range(0, K, ch):
        ks = list(range(c0, min(K, c0 + ch)))
        D = E4.search(S, ctx, F, norm, xo, yo, ks, torch.zeros((len(ks),) + tuple(xo.shape[1:]), device=dev),
                      EPS0 * rms_x, RANK_STEPS, V29.NIMG, gen, dev)
        g += E4.gains(S, ctx, F, norm, D, ks, xr, yr, dev, base)
        del D
    return [round(v, 5) for v in g]


def main(out_file):
    out_file = Path(out_file)
    R, ms = u2_rows(), U2.models_all()
    keys = sorted([k for k in R if k in ms], key=lambda k: (R[k]["kind"] != "qcb", R[k]["dataset"] != "TinyImageNet",
                                                             V27.ORDER.get((R[k]["dataset"], R[k]["arch"]), 9), k))
    if os.environ.get("PR1_KEYS"):
        keys = os.environ["PR1_KEYS"].split(",")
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
        m, r = ms[k], R[k]
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for q in F.parameters():
            q.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xm = idef.cal[:500], idef.cal[500:1000]
        yo, ym = (E4.E._labels(F, norm, x, dev) for x in (xo, xm))
        xo, yo = xo.to(dev), yo.to(dev)
        xr, yr = xm[:NRANK].to(dev), ym[:NRANK].to(dev)
        rms_x = float(xo.pow(2).mean().sqrt())
        sp = E4.ST16.Space(F, norm, idef, dev)
        ch = 16 if xo.shape[-1] <= 32 else 4
        per, tm = {}, {"latent": 0.0, "input": 0.0}
        for s in r["states"]:
            S, ctx = sp.make(s)
            for q in S.parameters():
                q.requires_grad_(False)
            ta = time.time()
            gp, tails = latent_ranks(S, ctx, F, norm, xo, yo, xr, yr, K, m["arch"], k, s, dev, ch)
            tm["latent"] += time.time() - ta
            tb = time.time()
            g0 = input_rank(S, ctx, F, norm, xo, yo, xr, yr, K, k, s, dev, ch, rms_x)
            tm["input"] += time.time() - tb
            per[s] = {"g0": g0, "gp": gp, "tails": tails, "pos_v29": r["per"][s]["pos"], "C_v29": r["per"][s]["C"]}
            del S
            torch.cuda.empty_cache()
        row = {"model_key": k, "kind": r["kind"], "fam": r.get("fam"), "dataset": r["dataset"], "arch": r["arch"], "K": K,
               "target": r.get("target"), "rms_x": round(rms_x, 5), "states": r["states"], "per": per,
               "sec": {n: round(v, 1) for n, v in tm.items()}, "sec_total": round(time.time() - t0, 1)}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:44], r["kind"], K, f"{row['sec_total']:.0f} s", {n: round(v) for n, v in tm.items()}, flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
