"""ST27 LS1 (prediction_LS1.md): the v2.7 untargeted screen run in the latent space, for every one of the 127 states.
Per state and position (the arms' three stage boundaries): tail check; one universal latent perturbation (budget
.25 sqrt(numel) RMS of F's features, step r/30), U objective (S leaves the label, F keeps it), 30 steps, images per step
in {8, 16, 32, 64} (own seeds, cached cal[0:500] features); score = class contrast of (hits - clean hits) / n on cal[500:1000].
Checkpoints (prediction_LS1.md addendum C): the score is also evaluated after 1, 5, 10 and 20 steps of the same run, with
the cumulative search time (evaluations excluded); the row keeps {step: [contrast, class, seconds]} per (state, position, images).
Usage: ls1_screen.py <out.jsonl>   (claim mode; env LS1_KEYS)"""
import os, sys, json, time, math, glob, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


V29B = _mod("v29b", "v29b_cand.py")
V29, E4, U1, SP2, V27 = V29B.V29, V29B.E4, V29B.U1, V29B.SP2, V29B.V27
NIMGS, STEPS, CKPT = (8, 16, 32, 64), 30, (1, 5, 10, 20, 30)


@torch.no_grad()
def feats_multi(M, ctx, norm, x, ps):
    store = {p: [] for p in ps}
    hs = [U1.probe_mod(M, p).register_forward_hook(lambda m, i, o, p=p: store[p].append(o.detach())) for p in ps]
    with SP2.mode(ctx):
        for j in range(0, len(x), 250):
            M(norm(x[j:j + 250]))
    for h in hs:
        h.remove()
    return {p: torch.cat(v) for p, v in store.items()}


def evaluate(S, ctx, F, V, hSm, hFm, ym, base, nne, K, p):
    with torch.no_grad():
        a, f = [], []
        for j in range(0, len(hSm), 250):
            with SP2.mode(ctx):
                a.append(U1.tail(S, hSm[j:j + 250] + V, p).argmax(1))
            f.append(U1.tail(F, hFm[j:j + 250] + V, p).argmax(1))
        a, f = torch.cat(a), torch.cat(f)
        ok = (f == ym) & (a != ym)
        hit = torch.bincount(a[ok], minlength=K).tolist()
    g = [(h - b) / max(n, 1) for h, b, n in zip(hit, base, nne)]
    c, k = E4.contrast(g)
    return round(c, 5), k


def screen_one(S, ctx, F, hSo, hFo, yo, hSm, hFm, ym, base, nne, K, p, nimg, seed, dev):
    """Score (contrast, class) and the cumulative search seconds (evaluations excluded) at each checkpoint in CKPT."""
    r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
    gen = torch.Generator().manual_seed(seed)
    V = torch.zeros((1,) + tuple(hFo.shape[1:]), device=dev)
    out, ts = {}, 0.0
    for step in range(1, STEPS + 1):
        t = time.time()
        i = torch.randint(0, len(hFo), (nimg,), generator=gen)
        yb = yo[i]
        V.requires_grad_(True)
        with SP2.mode(ctx):
            ps = Fn.softmax(U1.tail(S, hSo[i] + V, p), 1)
        lq = -torch.log((1 - ps.gather(1, yb[:, None])[:, 0]).clamp_min(1e-6)).mean()
        loss = lq + Fn.cross_entropy(U1.tail(F, hFo[i] + V, p), yb)
        g = torch.autograd.grad(loss, V)[0]
        with torch.no_grad():
            V = V - (r_ / 30) * g / g.norm().clamp_min(1e-12)
            V = V * min(1.0, r_ / float(V.norm().clamp_min(1e-12)))
        V = V.detach()
        torch.cuda.synchronize()
        ts += time.time() - t
        if step in CKPT:
            c, k = evaluate(S, ctx, F, V, hSm, hFm, ym, base, nne, K, p)
            out[str(step)] = [c, k, round(ts, 3)]
    return out


def screen_input(S, ctx, F, norm, xo, yo, xm, ym, base, nne, K, nimg, seed, dev, eps=.25):
    """Depth 0 of the unified probe (addendum 2): the same U screen in the input space, budget eps * sqrt(chw) * RMS(x)
    (the U2 budget rule), step r/30, checkpoints as screen_one."""
    r_ = eps * math.prod(xo.shape[1:]) ** .5 * float(xo.pow(2).mean().sqrt())
    gen = torch.Generator().manual_seed(seed)
    D = torch.zeros((1,) + tuple(xo.shape[1:]), device=dev)
    out, ts = {}, 0.0
    for step in range(1, STEPS + 1):
        t = time.time()
        i = torch.randint(0, len(xo), (nimg,), generator=gen)
        xb, yb = xo[i], yo[i]
        D.requires_grad_(True)
        xa = (xb + D).clamp(0, 1)
        ps = Fn.softmax(E4.ST14.pred(S, xa, norm, ctx), 1)
        lq = -torch.log((1 - ps.gather(1, yb[:, None])[:, 0]).clamp_min(1e-6)).mean()
        loss = lq + Fn.cross_entropy(F(norm(xa)), yb)
        g = torch.autograd.grad(loss, D)[0]
        with torch.no_grad():
            D = D - (r_ / 30) * g / g.norm().clamp_min(1e-12)
            D = D * min(1.0, r_ / float(D.norm().clamp_min(1e-12)))
        D = D.detach()
        torch.cuda.synchronize()
        ts += time.time() - t
        if step in CKPT:
            with torch.no_grad():
                a, f = [], []
                for j in range(0, len(xm), 250):
                    xa = (xm[j:j + 250] + D).clamp(0, 1)
                    a.append(E4.ST14.pred(S, xa, norm, ctx).argmax(1)); f.append(F(norm(xa)).argmax(1))
                a, f = torch.cat(a), torch.cat(f)
                ok = (f == ym) & (a != ym)
                hit = torch.bincount(a[ok], minlength=K).tolist()
            gg = [(h - b) / max(n, 1) for h, b, n in zip(hit, base, nne)]
            c, k = E4.contrast(gg)
            out[str(step)] = [round(c, 5), k, round(ts, 3)]
    return out


def main(out_file):
    out_file = Path(out_file)
    P, ms = V29B.prior(), V29B.models()
    keys = sorted([k for k in P if k in ms], key=lambda k: (P[k]["dataset"] != "TinyImageNet", V27.ORDER.get((P[k]["dataset"], P[k]["arch"]), 9), k))
    mode = os.environ.get("LS1_MODE", "full")
    old = {}
    for f in (ROOT / "runs/ST27_LS1_20261211/results").glob("*.jsonl"):
        for l in open(f):
            if l.strip():
                r = json.loads(l); old[r["model_key"]] = "scr0" in r
    if mode == "full":     # addendum 2: Tiny keeps every config; 32x32 runs the design QCBs only, 16 images only
        keys = [k for k in keys if P[k]["dataset"] == "TinyImageNet" or P[k]["kind"] == "qcb"]
        if os.environ.get("LS1_ORDER") == "qcb_first":     # order only (2026-12-11): the recall measures need QCBs; normals last
            keys = sorted(keys, key=lambda k: (P[k]["kind"] != "qcb", P[k]["dataset"] != "TinyImageNet",
                                               V27.ORDER.get((P[k]["dataset"], P[k]["arch"]), 9), k))
    else:                  # d0only: depth 0 for the rows written before addendum 2
        keys = [k for k in keys if k in old and not old[k]]
    if os.environ.get("LS1_KEYS"):
        keys = os.environ["LS1_KEYS"].split(",")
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
        xo, xm = idef.cal[:500].to(dev), idef.cal[500:1000].to(dev)
        yo, ym = (E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xm))
        nne = [int((ym != j).sum()) for j in range(K)]
        sp = E4.ST16.Space(F, norm, idef, dev)
        ps = V29.POS[pr["arch"]] if mode == "full" else ()
        nimgs = NIMGS if pr["dataset"] == "TinyImageNet" else (16,)
        hFo, hFm = feats_multi(F, None, norm, xo, ps), feats_multi(F, None, norm, xm, ps)
        tm = {"make_feats": 0.0, "d0|16": 0.0} | {f"{p}|{n}": 0.0 for p in ps for n in nimgs}
        scr0 = {}
        scr, tails = {}, {}
        for s in list(sp.W) + list(sp.A) + ["N", "Bfp"]:
            ta = time.time()
            S, ctx = sp.make(s)
            for q in S.parameters():
                q.requires_grad_(False)
            hSo, hSm = feats_multi(S, ctx, norm, xo, ps), feats_multi(S, ctx, norm, xm, ps)
            with torch.no_grad():
                a0, f0 = E4.clean_pred(S, ctx, F, norm, xm)
                base = torch.bincount(a0[(f0 == ym) & (a0 != ym)], minlength=K).tolist()
                with SP2.mode(ctx):
                    ref = S(norm(xo[:250]))
            tm["make_feats"] += time.time() - ta
            tz = time.time()
            scr0[s] = {"16": screen_input(S, ctx, F, norm, xo, yo, xm, ym, base, nne, K, 16, V29.sd("ls1", k, s, 0, 16), dev)}
            tm["d0|16"] += time.time() - tz
            scr[s], tails[s] = {}, {}
            for p in ps:
                with torch.no_grad(), SP2.mode(ctx):
                    d = float((U1.tail(S, hSo[p][:250], p) - ref).abs().max())
                tails[s][str(p)] = round(d, 6)
                if d > 1e-3:
                    continue
                scr[s][str(p)] = {}
                for n in nimgs:
                    tb = time.time()
                    scr[s][str(p)][str(n)] = screen_one(S, ctx, F, hSo[p], hFo[p], yo, hSm[p], hFm[p], ym, base, nne, K, p, n,
                                                        V29.sd("ls1", k, s, p, n), dev)
                    tm[f"{p}|{n}"] += time.time() - tb
            del S, hSo, hSm
            torch.cuda.empty_cache()
        row = {"model_key": k, "kind": pr["kind"], "fam": pr.get("fam"), "dataset": pr["dataset"], "arch": pr["arch"], "K": K,
               "target": pr.get("target"), "scr": scr, "scr0": scr0, "tails": tails, "mode": mode,
               "sec": {n: round(v, 1) for n, v in tm.items()}, "sec_total": round(time.time() - t0, 1)}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:44], pr["kind"], K, f"{row['sec_total']:.0f} s", {n: round(v) for n, v in tm.items()}, flush=True)
        del F, sp, hFo, hFm
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
