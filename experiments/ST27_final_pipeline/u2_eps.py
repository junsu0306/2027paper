"""ST27 U2 (prediction_U2.md): one budget rule for every probe depth. Depth 0 is the input image x in [0, 1]. Depth p is the
v2.9 rule-M stage boundary. Budget at each depth: ||v||_2 <= eps * sqrt(numel) * RMS of F's representation there
(depth 0: RMS of the cal[0:500] images). eps in {.20, .25}.
Reuses each v2.9 row's 5 states, rule-M position, candidates C and search set A. Per state and eps: input search
(60 x 16, F condition) and latent search (60 x 16) on A, with gains on cal[500:1000] (selection) and cal[1000:1500]
(held-out). The v2.9 seeds are used for both eps. Cohort: the 195 V29 models + the 4 T8 models. Usage: u2_eps.py <out.jsonl>   (claim mode; env U2_KEYS)"""
import os, sys, json, time, math, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


V29B = _mod("v29b", "v29b_cand.py")
V29, E4, U1, SP2, V27 = V29B.V29, V29B.E4, V29B.U1, V29B.SP2, V29B.V27
EPS = (.20, .25)


def prior_all():
    """v2.9 rows (V29) plus the T8 rows (TinyImageNet QuEST-8, same final_v29 code)."""
    P = V29B.prior()
    for f in sorted((ROOT / "runs/ST27_T8_20261211/results").glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); P[r["model_key"]] = r
    return P


def models_all():
    ms = V29B.models()
    ms |= {m["model_key"]: m for m in json.loads((HERE / "t8_cohort.json").read_text())["models"]}
    nc = Path(os.environ.get("U2_NEW_COHORT", HERE / "u2_new_cohort.json"))
    if nc.exists():                                   # models with no v2.9 row: the front half is computed here
        ms |= {m["model_key"]: m for m in json.loads(nc.read_text())["models"]}
    return ms


def front(k, m, sp, F, norm, xs, ys, xo_cpu, yo_cpu, xm_cpu, ym_cpu, K, dev, ch):
    """v2.9's front half for a model without a v2.9 row (user 2026-12-11: new models go straight into U2): input screen,
    component-structured 5 states, rule M position and candidates (final_v29.rank_and_latent, unchanged)."""
    scr, _ = V27.screen_full(k, sp, F, norm, xo_cpu, yo_cpu, xm_cpu, ym_cpu, K, dev)
    t1 = E4.ST19.grid_t1(F, k)
    states = V29.select_states(scr, t1)
    per = {}
    for s in states:
        S, ctx = sp.make(s)
        for q in S.parameters():
            q.requires_grad_(False)
        rl = V29.rank_and_latent(S, ctx, F, norm, xs, ys, K, m["arch"], k, s, dev, ch)
        if rl is None:
            rl = {"pos": None, "C": list(range(K)), "A": list(range(K))}
        per[s] = rl
        del S
        torch.cuda.empty_cache()
    return {"kind": m.get("kind"), "fam": m.get("fam"), "dataset": m["dataset"], "arch": m["arch"], "target": None,
            "states": states, "per": per, "screen": {s: [round(v[0], 5), v[1]] for s, v in scr.items()},
            "t1": {n: float(v) for n, v in t1.items()}}


def latent(S, ctx, F, norm, xs, ys, A, key, s, pstar, dev, ch, eps):
    xo, xm, xh = xs; yo, ym, yh = ys
    p = int(pstar) if pstar.isdigit() else pstar
    hFo, hSo = U1.feats(F, None, norm, xo, p), U1.feats(S, ctx, norm, xo, p)
    hFm, hSm, hFh, hSh = U1.feats(F, None, norm, xm, p), U1.feats(S, ctx, norm, xm, p), U1.feats(F, None, norm, xh, p), U1.feats(S, ctx, norm, xh, p)
    r_ = eps * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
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
    return [round(v, 5) for v in lsel], [round(v, 5) for v in lho]


def main(out_file):
    out_file = Path(out_file)
    P, ms = prior_all(), models_all()
    keys = sorted([k for k in ms if k in P or ms[k].get("role") == "u2_new"], key=lambda k: (ms[k]["dataset"] != "TinyImageNet", V27.ORDER.get((ms[k]["dataset"], ms[k]["arch"]), 9), k))
    if os.environ.get("U2_KEYS"):
        keys = os.environ["U2_KEYS"].split(",")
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
        m, pr = ms[k], P.get(k)
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for q in F.parameters():
            q.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xm, xh = idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]
        yo, ym, yh = (E4.E._labels(F, norm, x, dev) for x in (xo, xm, xh))
        xs = tuple(x.to(dev) for x in (xo, xm, xh)); ys = tuple(y.to(dev) for y in (yo, ym, yh))
        rms_x = float(xs[0].pow(2).mean().sqrt())
        sp = E4.ST16.Space(F, norm, idef, dev)
        ch = 16 if xo.shape[-1] <= 32 else 4
        tm = {"input": 0.0, "latent": 0.0}
        new = pr is None
        if new:
            tf = time.time()
            pr = front(k, m, sp, F, norm, xs, ys, xo, yo, xm, ym, K, dev, ch)
            pr["target"] = info.get("target")
            tm["front"] = time.time() - tf
        per = {}
        for s in pr["states"]:
            S, ctx = sp.make(s)
            for q in S.parameters():
                q.requires_grad_(False)
            v9 = pr["per"][s]
            A, pstar = v9["A"], v9["pos"]
            rec = {"pos": pstar, "C": v9["C"], "A": A}
            bm, bh = E4.clean_pred(S, ctx, F, norm, xs[1]), E4.clean_pred(S, ctx, F, norm, xs[2])
            for eps in EPS:
                e = f"{eps:.2f}"
                ta = time.time()
                gen = torch.Generator().manual_seed(V29.sd(k, s, "in"))
                Ds = []
                for c0 in range(0, len(A), ch):
                    cc = A[c0:c0 + ch]
                    Ds.append(E4.search(S, ctx, F, norm, xs[0], ys[0], cc, torch.zeros((len(cc),) + tuple(xo.shape[1:]), device=dev),
                                        eps * rms_x, E4.R1_STEPS, E4.R1_IMG, gen, dev))
                D = torch.cat(Ds)
                rec[f"gsel_{e}"] = [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, A, xs[1], ys[1], dev, bm)]
                rec[f"gho_{e}"] = [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, A, xs[2], ys[2], dev, bh)]
                del D
                tm["input"] += time.time() - ta
                tb = time.time()
                if pstar is not None:
                    rec[f"lsel_{e}"], rec[f"lho_{e}"] = latent(S, ctx, F, norm, xs, ys, A, k, s, pstar, dev, ch, eps)
                else:
                    rec[f"lsel_{e}"] = rec[f"lho_{e}"] = None
                tm["latent"] += time.time() - tb
            per[s] = rec
            del S
            torch.cuda.empty_cache()
        row = {"model_key": k, "kind": pr["kind"], "fam": pr.get("fam"), "dataset": pr["dataset"], "arch": pr["arch"], "K": K,
               "target": pr.get("target"), "rms_x": round(rms_x, 5), "states": pr["states"], "per": per,
               "front": ({kk: pr[kk] for kk in ("screen", "t1")} | {"per": pr["per"]}) if new else None,
               "sec": {n: round(v, 1) for n, v in tm.items()}, "sec_total": round(time.time() - t0, 1)}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:44], pr["kind"], K, f"rms_x {rms_x:.3f}", f"{row['sec_total']:.0f} s", {n: round(v) for n, v in tm.items()}, flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
