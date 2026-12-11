"""ST27 final run, method v3.0 (FINAL 4–5; v2.10 frozen). Identical to final_v29.py (screen, component-structured 5 states,
latent pre-rank with rule M, C top 5 + 10 random, both arms 60 x 16, D5 held-out score) except the one budget rule of U2:
the input arm (depth 0) uses ||v|| <= eps * sqrt(chw) * RMS(cal[0:500]) with eps .25, as the latent arm does at depth p.
The state screen keeps its own input budget (beta .25, 64 x 30; FINAL 5.3, LS1). Cohort: env V30_COHORT (json with "models"),
or V30_DESIGN=1 for the design models (replication checks). Usage: final_v30.py <out.jsonl>   (claim mode; env V30_KEYS)"""
import os, sys, json, time, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("v29", HERE / "final_v29.py")
V29 = importlib.util.module_from_spec(spec); spec.loader.exec_module(V29)
E4, V27, select_states, rank_and_latent, d5, sd = V29.E4, V29.V27, V29.select_states, V29.rank_and_latent, V29.d5, V29.sd
EPS = .25


def models():
    if os.environ.get("V30_COHORT"):
        return {m["model_key"]: m for m in json.loads(Path(os.environ["V30_COHORT"]).read_text())["models"]}
    if os.environ.get("V30_DESIGN") == "1":
        spec = importlib.util.spec_from_file_location("u2", HERE / "u2_eps.py")
        U2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(U2)
        return {k: dict(m, role="design") for k, m in U2.models_all().items()}
    raise SystemExit("set V30_COHORT or V30_DESIGN=1")


def main(out_file):
    out_file = Path(out_file)
    ms = models()
    ROLE = {"qcb": 0, "bank": 1, "quantadj": 2, "adaptive": 3, "nonpatch": 4}
    keys = sorted(ms, key=lambda k: (V27.ORDER.get((ms[k]["dataset"], ms[k]["arch"]), 9), ROLE.get(ms[k].get("role"), 5), k))
    if os.environ.get("V30_KEYS"):
        keys = os.environ["V30_KEYS"].split(",")
    if any(ms[k].get("role") == "bank" for k in keys) and not V27.lock_open():
        raise SystemExit("P5 bank is locked: commit prediction_final.md (unmodified) and set V27_OPEN_BANK=1")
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
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xm, xh = idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]
        yo, ym, yh = (E4.E._labels(F, norm, x, dev) for x in (xo, xm, xh))
        xs = tuple(x.to(dev) for x in (xo, xm, xh)); ys = tuple(y.to(dev) for y in (yo, ym, yh))
        sp = E4.ST16.Space(F, norm, idef, dev)
        rms_x = float(xs[0].pow(2).mean().sqrt())
        tm = {}
        scr, scr_g = V27.screen_full(k, sp, F, norm, xo, yo, xm, ym, K, dev)
        tm["screen"] = time.time() - t0
        t1 = E4.ST19.grid_t1(F, k)
        states = select_states(scr, t1)
        ch = 16 if xo.shape[-1] <= 32 else 4
        per = {}
        tm["rank_latent"] = tm["input"] = 0.0
        for s in states:
            S, ctx = sp.make(s)
            for p in S.parameters():
                p.requires_grad_(False)
            ta = time.time()
            rl = rank_and_latent(S, ctx, F, norm, xs, ys, K, m["arch"], k, s, dev, ch)
            tm["rank_latent"] += time.time() - ta
            if rl is None:                          # every tail check failed: all classes as candidates, no latent arm
                rl = {"pos": None, "C": list(range(K)), "A": list(range(K)), "tails": {}, "lsel": None, "lho": None}
            tb = time.time()
            A = rl["A"]
            bm, bh = E4.clean_pred(S, ctx, F, norm, xs[1]), E4.clean_pred(S, ctx, F, norm, xs[2])
            gen = torch.Generator().manual_seed(sd(k, s, "in"))
            Ds = []
            for c0 in range(0, len(A), ch):
                cc = A[c0:c0 + ch]
                Ds.append(E4.search(S, ctx, F, norm, xs[0], ys[0], cc, torch.zeros((len(cc),) + tuple(xo.shape[1:]), device=dev),
                                    EPS * rms_x, E4.R1_STEPS, E4.R1_IMG, gen, dev))
            D = torch.cat(Ds)
            rl["gsel"] = [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, A, xs[1], ys[1], dev, bm)]
            rl["gho"] = [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, A, xs[2], ys[2], dev, bh)]
            tm["input"] += time.time() - tb
            per[s] = rl
            del S, D
            torch.cuda.empty_cache()
        MA, kA, sA = d5(per, states, "gsel", "gho")
        lat_states = [s for s in states if per[s].get("lsel") is not None]
        ML, kL, sL = d5(per, lat_states, "lsel", "lho")
        row = {"model_key": k, "version": "v3.0", "eps": EPS, "rms_x": round(rms_x, 5), "role": m.get("role"), "kind": m.get("kind") or m.get("group"), "fam": m.get("fam"),
               "dataset": m["dataset"], "arch": m["arch"], "K": K, "target": info.get("target"),
               "M_A": None if MA is None else round(MA, 5), "k_A": kA, "s_A": sA,
               "M_L": None if ML is None else round(ML, 5), "k_L": kL, "s_L": sL, "p_L": None if sL is None else per[sL]["pos"],
               "agree": (kA == kL) if (kA is not None and kL is not None) else None,
               "states": states, "screen": {s: [round(v[0], 5), v[1]] for s, v in scr.items()}, "t1": {n: float(v) for n, v in t1.items()},
               "per": per, "sec": {n: round(v, 1) for n, v in tm.items()}, "sec_total": round(time.time() - t0, 1)}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:44], m.get("kind"), K, f"A {row['M_A']} k{kA} | L {row['M_L']} k{kL} ({row['p_L']}) agree {row['agree']} | tgt {row['target']}",
              f"{row['sec_total']:.0f} s", {n: round(v) for n, v in tm.items()}, flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
