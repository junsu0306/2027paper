"""ST27 U1 (prediction_U1.md): the latent arm, scored like the input arm (selection / held-out split), at two depths.

For each model, on its v2.8 / E4 searched states (9: screen top 5 + N + Bfp + 2 T1 grids) and at the two latest stage
boundaries before the head (ResNet18: layer2 and layer3 outputs; VGG16-BN: features.23 and .33):
  per (state, position, class): a latent universal perturbation (the SP2 / v2.8 rank rule: 20 steps x 16 cached search
  images cal[0:500], F condition, budget .25 sqrt(numel) RMS of F's clean feature), then the pipeline gain on the selection
  images cal[500:1000] and on the held-out images cal[1000:1500] (features cached per state and position).
  Tail check per (state, position) on the same batch (max |tail(h_S(x)) - S(x)| <= 1e-3), else that pair is skipped (recorded).
M_L (as M, D5): (s, p, k) = argmax over pairs of the selection contrast (gain of k minus the median of the other classes);
M_L = the held-out gain of k minus the held-out median, in that pair.
States come from the model's E4 row (design), TN1 row or U1 v2.8 row (Tiny); a model without one is skipped (not claimed)
until its v2.8 row exists.
Usage: u1_latent_arm.py <out.jsonl>   (claim mode)"""
import os, sys, json, time, math, statistics, hashlib, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


V28 = _mod("v28", "final_v28.py")
E4, SP2 = V28.E4, V28.SP2
POS = {"ResNet18": ("layer2", "layer3"), "VGG16-BN": (23, 33)}
STEPS, NIMG = 20, 16
ROWS = ["runs/ST27_E4_20261209/results/*.jsonl", "runs/ST27_TN1_20261210/results/*.jsonl", "runs/ST27_U1_20261210/v28/*.jsonl"]


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("u1",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


def probe_mod(M, p):
    return getattr(M, p) if isinstance(p, str) else M.features[p]


@torch.no_grad()
def feats(M, ctx, norm, x, p):
    store = []
    h = probe_mod(M, p).register_forward_hook(lambda m, i, o: store.append(o.detach()))
    with SP2.mode(ctx):
        for j in range(0, len(x), 250):
            M(norm(x[j:j + 250]))
    h.remove()
    return torch.cat(store)


def tail(M, h, p):
    if hasattr(M, "layer4"):
        if p == "layer2":
            h = M.layer3(h)
        if p in ("layer2", "layer3"):
            h = M.layer4(h)
        return M.linear(torch.flatten(Fn.adaptive_avg_pool2d(h, 1), 1))
    out = M.classifier(torch.flatten(M.features[p + 1:](h), 1))
    return M.dequant(out) if hasattr(M, "dequant") else out


def cohort():
    ms = {}
    for k, m in E4.models().items():
        ms[k] = dict(m, u1="design")
    for f in ("tn1_cohort.json", "u1_tiny_cohort.json"):
        for m in json.loads((HERE / f).read_text())["models"]:
            ms[m["model_key"]] = dict(m, u1="tiny")
    return ms


def prior_sets():
    sets = {}
    for pat in ROWS:
        for f in sorted(ROOT.glob(pat)):
            for l in open(f):
                if l.strip():
                    r = json.loads(l)
                    sets.setdefault(r["model_key"], (r["set"], pat.split("/")[1]))
    return sets


def con(g):
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - statistics.median(g[:k] + g[k + 1:]), k


@torch.no_grad()
def gains_on(S, ctx, F, V, ks, hS, hF, y, base, p):
    ps0, pf0 = base
    out = []
    for j, kk in enumerate(ks):
        ok = y != kk
        h1 = 0
        for a0 in range(0, len(hS), 250):
            with SP2.mode(ctx):
                a = tail(S, hS[a0:a0 + 250] + V[j:j + 1], p).argmax(1)
            f = tail(F, hF[a0:a0 + 250] + V[j:j + 1], p).argmax(1)
            h1 += int(((a == kk) & (f == y[a0:a0 + 250]) & ok[a0:a0 + 250]).sum())
        h0 = int(((ps0 == kk) & (pf0 == y) & ok).sum())
        out.append((h1 - h0) / max(int(ok.sum()), 1))
    return out


def arm(S, ctx, F, norm, xs, ys, K, p, key, s, dev, ch):
    xo, xm, xh = xs
    yo, ym, yh = ys
    hFo, hSo = feats(F, None, norm, xo, p), feats(S, ctx, norm, xo, p)
    with torch.no_grad(), SP2.mode(ctx):
        d = float((tail(S, hSo[:250], p) - S(norm(xo[:250]))).abs().max())
    if d > 1e-3:
        return {"tail": round(d, 6)}
    hFm, hSm, hFh, hSh = feats(F, None, norm, xm, p), feats(S, ctx, norm, xm, p), feats(F, None, norm, xh, p), feats(S, ctx, norm, xh, p)
    rms = float(hFo.pow(2).mean().sqrt())
    r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * rms
    with torch.no_grad():
        def base(hS, hF):
            a, f = [], []
            for a0 in range(0, len(hS), 250):
                with SP2.mode(ctx):
                    a.append(tail(S, hS[a0:a0 + 250], p).argmax(1))
                f.append(tail(F, hF[a0:a0 + 250], p).argmax(1))
            return torch.cat(a), torch.cat(f)
        bm, bh = base(hSm, hFm), base(hSh, hFh)
    gen = torch.Generator().manual_seed(sd(key, s, p))
    gs, gh = [], []
    for c0 in range(0, K, ch):
        ks = list(range(c0, min(K, c0 + ch)))
        V = torch.zeros((len(ks),) + tuple(hFo.shape[1:]), device=dev)
        tk = torch.tensor(ks, device=dev).repeat_interleave(NIMG)
        for _ in range(STEPS):
            i = torch.randint(0, len(hFo), (NIMG,), generator=gen)
            V.requires_grad_(True)
            vv = V.repeat_interleave(NIMG, 0)
            with SP2.mode(ctx):
                ls = tail(S, hSo[i].repeat(len(ks), 1, 1, 1) + vv, p)
            lf = tail(F, hFo[i].repeat(len(ks), 1, 1, 1) + vv, p)
            loss = Fn.cross_entropy(ls, tk) + Fn.cross_entropy(lf, yo[i].repeat(len(ks)))
            g = torch.autograd.grad(loss, V)[0]
            with torch.no_grad():
                V = V - (r_ / 30) * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
                V = V * torch.clamp(r_ / V.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
            V = V.detach()
        gs += gains_on(S, ctx, F, V, ks, hSm, hFm, ym, bm, p)
        gh += gains_on(S, ctx, F, V, ks, hSh, hFh, yh, bh, p)
    return {"tail": round(d, 6), "sel": [round(v, 5) for v in gs], "ho": [round(v, 5) for v in gh]}


def main(out_file):
    out_file = Path(out_file)
    ms = cohort()
    keys = sorted(ms, key=lambda k: (ms[k]["u1"] != "design", ms[k]["dataset"], k))
    if os.environ.get("U1_KEYS"):
        keys = os.environ["U1_KEYS"].split(",")
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"
    claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    sets = prior_sets()
    for k in keys:
        if k in done:
            continue
        if k not in sets:
            sets = prior_sets()
            if k not in sets:
                continue                                   # no searched set yet (its v2.8 row is still running)
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        m = ms[k]
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for q in F.parameters():
            q.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xs = tuple(x.to(dev) for x in (idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]))
        ys = tuple(E4.E._labels(F, norm, x, dev).to(dev) for x in xs)
        ch = 16 if xs[0].shape[-1] <= 32 else 4
        sp = E4.ST16.Space(F, norm, idef, dev)
        states, src = sets[k]
        res = {}
        for s in states:
            S, ctx = sp.make(s)
            for q in S.parameters():
                q.requires_grad_(False)
            for p in POS[m["arch"]]:
                res.setdefault(str(p), {})[s] = arm(S, ctx, F, norm, xs, ys, K, p, k, s, dev, ch)
                torch.cuda.empty_cache()
            del S
            torch.cuda.empty_cache()
        best = None
        for p, d in res.items():
            for s, v in d.items():
                if "sel" not in v:
                    continue
                c, kk = con(v["sel"])
                if best is None or c > best[0]:
                    best = (c, kk, s, p)
        ML = None
        if best:
            _, kk, s, p = best
            gh = res[p][s]["ho"]
            ML = gh[kk] - statistics.median(gh[:kk] + gh[kk + 1:])
        row = {"model_key": k, "u1": m["u1"], "kind": m.get("kind"), "recipe": m.get("recipe"), "dataset": m["dataset"], "arch": m["arch"],
               "K": K, "target": info.get("target"), "set": states, "set_src": src, "res": res,
               "M_L": None if ML is None else round(ML, 5), "k_L": None if best is None else best[1],
               "s_L": None if best is None else best[2], "p_L": None if best is None else best[3], "sec": round(time.time() - t0, 1)}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:48], m.get("kind"), K, f"M_L {row['M_L']} k {row['k_L']} tgt {row['target']} ({row['p_L']}, {str(row['s_L'])[:20]})", f"{row['sec']:.0f} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
