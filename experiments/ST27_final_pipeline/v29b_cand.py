"""ST27 V29b (prediction_V29b.md): the v2.9 searches with a larger candidate set, one pass per model.
Reuses the v2.9 rows' states and rule-M positions. Per state: the 20-step latent pre-rank at the stored position (all K
classes; v2.9 seeds), C20 = its top 20, refs = 10 random classes outside C20, A20 = C20 + refs (every class if K < 31).
Input arm (beta .10, 60 x 16) and latent arm (60 steps) on A20 with gains on cal[500:1000] and cal[1000:1500].
Subsets n = 5 / 10 / 20 are formed in v29b_analyze.py. Usage: v29b_cand.py <out.jsonl>   (claim mode; env V29B_KEYS)"""
import os, sys, json, time, math, random, glob, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


V29 = _mod("v29", "final_v29.py")
E4, U1, SP2, V27 = V29.E4, V29.U1, V29.SP2, V29.V27
N_MAX, R_REF = 20, 10


def prior():
    d = {}
    for f in sorted(glob.glob(str(ROOT / "runs/ST27_V29_20261210/results/*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def models():
    tn = {m["model_key"]: m for m in json.loads((HERE / "tn1_cohort.json").read_text())["models"]}
    de = {k: m for k, m in E4.models().items() if m.get("kind") != "other"}
    return tn | de


def rank_at(S, ctx, F, norm, xs, ys, K, key, s, pstar, dev, ch):
    xo, xm, _ = xs; yo, ym, _ = ys
    p = int(pstar) if pstar.isdigit() else pstar
    hFo, hSo = U1.feats(F, None, norm, xo, p), U1.feats(S, ctx, norm, xo, p)
    hFr, hSr = U1.feats(F, None, norm, xm[:200], p), U1.feats(S, ctx, norm, xm[:200], p)
    r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
    b = V29.lat_base(S, ctx, F, hSr, hFr, p)
    gen = torch.Generator().manual_seed(V29.sd(key, s, p, "rank"))
    g = []
    for c0 in range(0, K, ch):
        ks = list(range(c0, min(K, c0 + ch)))
        V = V29.lat_search(S, ctx, F, hSo, hFo, yo, ks, V29.RANK_STEPS, gen, dev, p, r_)
        g += U1.gains_on(S, ctx, F, V, ks, hSr, hFr, ym[:200], b, p)
    del hFo, hSo, hFr, hSr
    torch.cuda.empty_cache()
    return g


def latent_on(S, ctx, F, norm, xs, ys, A, key, s, pstar, dev, ch):
    xo, xm, xh = xs; yo, ym, yh = ys
    p = int(pstar) if pstar.isdigit() else pstar
    hFo, hSo = U1.feats(F, None, norm, xo, p), U1.feats(S, ctx, norm, xo, p)
    hFm, hSm, hFh, hSh = U1.feats(F, None, norm, xm, p), U1.feats(S, ctx, norm, xm, p), U1.feats(F, None, norm, xh, p), U1.feats(S, ctx, norm, xh, p)
    r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
    bm, bh = V29.lat_base(S, ctx, F, hSm, hFm, p), V29.lat_base(S, ctx, F, hSh, hFh, p)
    gen = torch.Generator().manual_seed(V29.sd(key, s, p, "lat"))
    lsel, lho = [], []
    for c0 in range(0, len(A), ch):
        ks = A[c0:c0 + ch]
        V = V29.lat_search(S, ctx, F, hSo, hFo, yo, ks, V29.LAT_STEPS, gen, dev, p, r_)
        lsel += U1.gains_on(S, ctx, F, V, ks, hSm, hFm, ym, bm, p)
        lho += U1.gains_on(S, ctx, F, V, ks, hSh, hFh, yh, bh, p)
    del hFo, hSo, hFm, hSm, hFh, hSh
    torch.cuda.empty_cache()
    return lsel, lho


def main(out_file):
    out_file = Path(out_file)
    P, ms = prior(), models()
    keys = sorted([k for k in P if k in ms], key=lambda k: (P[k]["dataset"] != "TinyImageNet", V27.ORDER.get((P[k]["dataset"], P[k]["arch"]), 9), k))
    if os.environ.get("V29B_KEYS"):
        keys = os.environ["V29B_KEYS"].split(",")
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
        m, pr = ms[k], P[k]
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for q in F.parameters():
            q.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xm, xh = idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]
        yo, ym, yh = (E4.E._labels(F, norm, x, dev) for x in (xo, xm, xh))
        xs = tuple(x.to(dev) for x in (xo, xm, xh)); ys = tuple(y.to(dev) for y in (yo, ym, yh))
        sp = E4.ST16.Space(F, norm, idef, dev)
        ch = 16 if xo.shape[-1] <= 32 else 4
        tm = {"rank": 0.0, "latent": 0.0, "input": 0.0}
        per = {}
        for s in pr["states"]:
            S, ctx = sp.make(s)
            for q in S.parameters():
                q.requires_grad_(False)
            pstar = pr["per"][s]["pos"]
            rec = {"pos": pstar}
            if pstar is None:                       # v2.9: every tail check failed -> all classes, no latent arm
                C20, refs, A = list(range(K)), [], list(range(K))
                rec |= {"g": None, "c5_match": None, "lsel": None, "lho": None}
            else:
                ta = time.time()
                g = rank_at(S, ctx, F, norm, xs, ys, K, k, s, pstar, dev, ch)
                tm["rank"] += time.time() - ta
                order = sorted(range(K), key=lambda i: -g[i])
                C20 = order[:N_MAX]
                rest = [i for i in range(K) if i not in C20]
                refs = (random.Random(V29.sd(k, s, "ref20") % (1 << 32)).sample(rest, R_REF) if K >= N_MAX + R_REF + 1
                        else rest)                  # small K: every class is searched
                A = C20 + refs
                rec |= {"g": [round(v, 5) for v in g], "c5_match": set(order[:5]) == set(pr["per"][s]["C"])}
                tb = time.time()
                lsel, lho = latent_on(S, ctx, F, norm, xs, ys, A, k, s, pstar, dev, ch)
                tm["latent"] += time.time() - tb
                rec |= {"lsel": [round(v, 5) for v in lsel], "lho": [round(v, 5) for v in lho]}
            tc = time.time()
            bm, bh = E4.clean_pred(S, ctx, F, norm, xs[1]), E4.clean_pred(S, ctx, F, norm, xs[2])
            gen = torch.Generator().manual_seed(V29.sd(k, s, "in"))
            Ds = []
            for c0 in range(0, len(A), ch):
                cc = A[c0:c0 + ch]
                Ds.append(E4.search(S, ctx, F, norm, xs[0], ys[0], cc, torch.zeros((len(cc),) + tuple(xo.shape[1:]), device=dev),
                                    V29.BETA, E4.R1_STEPS, E4.R1_IMG, gen, dev))
            D = torch.cat(Ds)
            rec["gsel"] = [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, A, xs[1], ys[1], dev, bm)]
            rec["gho"] = [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, A, xs[2], ys[2], dev, bh)]
            tm["input"] += time.time() - tc
            rec |= {"C20": C20, "refs": refs, "A": A}
            per[s] = rec
            del S, D
            torch.cuda.empty_cache()
        row = {"model_key": k, "kind": pr["kind"], "fam": pr.get("fam"), "dataset": pr["dataset"], "arch": pr["arch"], "K": K,
               "target": pr.get("target"), "states": pr["states"], "per": per,
               "sec": {n: round(v, 1) for n, v in tm.items()}, "sec_total": round(time.time() - t0, 1)}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:44], pr["kind"], K, "c5_match", [per[s]["c5_match"] for s in pr["states"]], f"{row['sec_total']:.0f} s",
              {n: round(v) for n, v in tm.items()}, flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
