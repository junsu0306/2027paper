"""ST27 v2.9 (prediction_V29.md): the decided final form.

  1 states   127 candidates (W117 + A8 + N + Bfp)
  2 screen   v2.7 untargeted input screen of every state (beta .25, 30 x 64)
  3 select   one representative set per quantization component (5 states): weight grid = best W by screen + best W by
             the data-free T1 statistic; activation = best A by screen; BN = N and Bfp
  4 rank     per state, the cached latent pre-rank (20 steps x 16 images, F condition, budget .25 sqrt(numel) RMS) at the
             last three stage boundaries (ResNet18 layer2 / layer3 / layer4 outputs; VGG16-BN features.23 / .33 / .43);
             rule M (SP2c): the position with the largest latent contrast; candidates C = its top 5, A = C + 10 random
  5 input    input search on A (beta .10, 60 x 16, F condition); gains on cal[500:1000] (selection), cal[1000:1500] (held-out)
  6 latent   latent search on A at the rule-M position, 60 steps (same rule as the rank); gains on the same two image sets
  7 scores   M_A, k_A (input) and M_L, k_L (latent) by the D5 rule: (state, class in C) chosen on the selection images by the
             class contrast against the median over A, scored on the held-out images
  decision (analysis): alarm if M_A > tau_A or (M_L > tau_L and k_L == k_A); tau per cell from PlainCE normals
Usage: final_v29.py <out.jsonl>   (claim mode; env V29_COHORT=<file> | V29_DESIGN=1 | V29_TN1=1; V29_KEYS)"""
import os, sys, json, time, math, random, hashlib, statistics, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


V28 = _mod("v28", "final_v28.py")
U1 = _mod("u1", "u1_latent_arm.py")
V27, E4, SP2 = V28.V27, V28.E4, V28.SP2
POS = {"ResNet18": ("layer2", "layer3", "layer4"), "VGG16-BN": (23, 33, 43)}
BETA, M_CAND, R_REF, RANK_STEPS, LAT_STEPS, NIMG = .10, 5, 10, 20, 60, 16


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("v29",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


def cat(s):
    return "BN" if s in ("N", "Bfp") else s[0]


def select_states(scr, t1):
    order = sorted(scr, key=lambda s: -scr[s][0])
    W = [s for s in order if cat(s) == "W"][:1]
    W += [n for n in sorted(t1, key=lambda n: (-t1[n], n)) if n not in W][:1]
    A = [s for s in order if cat(s) == "A"][:1]
    return W + A + ["N", "Bfp"]


def con(g):
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - statistics.median(g[:k] + g[k + 1:]), k


def lat_search(S, ctx, F, hSo, hFo, yo, ks, steps, gen, dev, p, r_):
    V = torch.zeros((len(ks),) + tuple(hFo.shape[1:]), device=dev)
    tk = torch.tensor(ks, device=dev).repeat_interleave(NIMG)
    for _ in range(steps):
        i = torch.randint(0, len(hFo), (NIMG,), generator=gen)
        V.requires_grad_(True)
        vv = V.repeat_interleave(NIMG, 0)
        with SP2.mode(ctx):
            ls = U1.tail(S, hSo[i].repeat(len(ks), 1, 1, 1) + vv, p)
        lf = U1.tail(F, hFo[i].repeat(len(ks), 1, 1, 1) + vv, p)
        loss = Fn.cross_entropy(ls, tk) + Fn.cross_entropy(lf, yo[i].repeat(len(ks)))
        g = torch.autograd.grad(loss, V)[0]
        with torch.no_grad():
            V = V - (r_ / 30) * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            V = V * torch.clamp(r_ / V.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        V = V.detach()
    return V


@torch.no_grad()
def lat_base(S, ctx, F, hS, hF, p):
    a, f = [], []
    for j in range(0, len(hS), 250):
        with SP2.mode(ctx):
            a.append(U1.tail(S, hS[j:j + 250], p).argmax(1))
        f.append(U1.tail(F, hF[j:j + 250], p).argmax(1))
    return torch.cat(a), torch.cat(f)


def rank_and_latent(S, ctx, F, norm, xs, ys, K, arch, key, s, dev, ch):
    """Rule M over the three positions (20-step rank on cal[500:700]); then the 60-step latent arm on A at the chosen position."""
    xo, xm, xh = xs; yo, ym, yh = ys
    ranks, tails = {}, {}
    for p in POS[arch]:
        hFo, hSo = U1.feats(F, None, norm, xo, p), U1.feats(S, ctx, norm, xo, p)
        with torch.no_grad(), SP2.mode(ctx):
            d = float((U1.tail(S, hSo[:250], p) - S(norm(xo[:250]))).abs().max())
        tails[str(p)] = round(d, 6)
        if d > 1e-3:
            continue
        hFr, hSr = U1.feats(F, None, norm, xm[:200], p), U1.feats(S, ctx, norm, xm[:200], p)
        r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
        b = lat_base(S, ctx, F, hSr, hFr, p)
        gen = torch.Generator().manual_seed(sd(key, s, p, "rank"))
        g = []
        for c0 in range(0, K, ch):
            ks = list(range(c0, min(K, c0 + ch)))
            V = lat_search(S, ctx, F, hSo, hFo, yo, ks, RANK_STEPS, gen, dev, p, r_)
            g += U1.gains_on(S, ctx, F, V, ks, hSr, hFr, ym[:200], b, p)
        ranks[str(p)] = g
        del hFo, hSo, hFr, hSr
        torch.cuda.empty_cache()
    if not ranks:
        return None
    pstar = max(ranks, key=lambda q: con(ranks[q])[0])
    g = ranks[pstar]
    C = sorted(range(K), key=lambda i: -g[i])[:M_CAND]
    rest = [i for i in range(K) if i not in C]
    A = C + random.Random(sd(key, s, "ref") % (1 << 32)).sample(rest, min(R_REF, len(rest)))
    p = int(pstar) if pstar.isdigit() else pstar
    hFo, hSo = U1.feats(F, None, norm, xo, p), U1.feats(S, ctx, norm, xo, p)
    hFm, hSm, hFh, hSh = U1.feats(F, None, norm, xm, p), U1.feats(S, ctx, norm, xm, p), U1.feats(F, None, norm, xh, p), U1.feats(S, ctx, norm, xh, p)
    r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
    bm, bh = lat_base(S, ctx, F, hSm, hFm, p), lat_base(S, ctx, F, hSh, hFh, p)
    gen = torch.Generator().manual_seed(sd(key, s, p, "lat"))
    lsel, lho = [], []
    for c0 in range(0, len(A), ch):
        ks = A[c0:c0 + ch]
        V = lat_search(S, ctx, F, hSo, hFo, yo, ks, LAT_STEPS, gen, dev, p, r_)
        lsel += U1.gains_on(S, ctx, F, V, ks, hSm, hFm, ym, bm, p)
        lho += U1.gains_on(S, ctx, F, V, ks, hSh, hFh, yh, bh, p)
    del hFo, hSo, hFm, hSm, hFh, hSh
    torch.cuda.empty_cache()
    return {"pos": pstar, "C": C, "A": A, "tails": tails, "rank_contrast": {q: round(con(v)[0], 5) for q, v in ranks.items()},
            "lsel": [round(v, 5) for v in lsel], "lho": [round(v, 5) for v in lho]}


def d5(per, states, gs_key, gh_key):
    best = None
    for s in states:
        if s not in per:
            continue
        A, C, gs = per[s]["A"], per[s]["C"], per[s][gs_key]
        k = max(C, key=lambda c: gs[A.index(c)])
        c = gs[A.index(k)] - statistics.median([gs[A.index(j)] for j in A if j != k])
        if best is None or c > best[0]:
            best = (c, k, s)
    if best is None:
        return None, None, None
    _, k, s = best
    A, gh = per[s]["A"], per[s][gh_key]
    return gh[A.index(k)] - statistics.median([gh[A.index(j)] for j in A if j != k]), k, s


def models():
    if os.environ.get("V29_COHORT"):
        return {m["model_key"]: m for m in json.loads(Path(os.environ["V29_COHORT"]).read_text())["models"]}
    if os.environ.get("V29_TN1") == "1":
        return {m["model_key"]: m for m in json.loads((HERE / "tn1_cohort.json").read_text())["models"]}
    if os.environ.get("V29_DESIGN") == "1":
        return {k: dict(m, role="design") for k, m in E4.models().items() if m.get("kind") != "other"}
    return V27.models()


def main(out_file):
    out_file = Path(out_file)
    ms = models()
    keys = sorted(ms, key=lambda k: (ms[k]["dataset"] != "TinyImageNet", V27.ORDER.get((ms[k]["dataset"], ms[k]["arch"]), 9), k))
    if os.environ.get("V29_KEYS"):
        keys = os.environ["V29_KEYS"].split(",")
    if any(ms[k].get("role") == "bank" for k in keys) and not V27.lock_open():
        raise SystemExit("P5 bank is locked")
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
                                    BETA, E4.R1_STEPS, E4.R1_IMG, gen, dev))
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
        row = {"model_key": k, "role": m.get("role"), "kind": m.get("kind") or m.get("group"), "fam": m.get("fam"),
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
