"""ST27 DX1 (prediction_DX1.md): every probe depth ranks its own candidate classes, measured at the input, the first feature map
and every stage boundary. Design models only (the U2 cohort, 203 models); method v3.0 unchanged.
Per model, for each of the 5 states of its stored U2 row:
  d0     : the input image (v3.0's depth 0), with its own pre-rank (v3.0 takes depth 0's candidates from depth p's pre-rank)
  d1     : the first feature map, the output of the first conv-BN-ReLU (ResNet18 layer1 input; VGG16-BN features.2 output)
  b1..bL : every stage boundary (ResNet18 layer1..layer4 outputs, L = 4; VGG16-BN max-pool outputs features.6, .13, .23, .33,
           .43, L = 5). Rule M (v3.0) chooses one of the last three per state (ResNet18 b2-b4, VGG16-BN b3-b5).
At each depth, v3.0's rules unchanged:
  pre-rank : every class, in chunks (16 classes for 32x32, 4 for 64x64), 20 steps x 16 images of cal[0:500], F condition,
             budget ||v|| <= .25 sqrt(numel) RMS of F's representation at that depth (d0: of the images, E4.search as v3.0);
             gains on cal[500:700]; C = the top 5, A = C + 10 random classes (seeded)
  arm      : the same search on A for 60 steps; gains on cal[500:1000] (selection) and cal[1000:1500] (held-out)
  latent depths: the tail check of v3.0 (tail(S, features) vs S(x) on 250 images, <= 1e-3), else the depth is skipped.
v3.0's depth-p arm (rule M, its own seeds) is kept as stored in the U2 rows at eps .25. Features are stored on the CPU.
Usage: dx1_depths.py <out.jsonl>   env DX1_SET (tiny | small | all, default all), DX1_KEYS, DX1_DEVICE (cuda), DX1_THREADS (4),
DX1_SMOKE (steps 2 and the first state only; for structure and timing, output deleted)"""
import os, sys, json, time, math, random, hashlib, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


V29 = _mod("v29", "final_v29.py")
U2 = _mod("u2", "u2_eps.py")
E4, SP2, U1 = V29.E4, V29.SP2, V29.U1
EPS, M_CAND, R_REF, RANK_STEPS, NIMG = .25, V29.M_CAND, V29.R_REF, V29.RANK_STEPS, V29.NIMG
ARM_STEPS = E4.R1_STEPS                                   # 60, as v3.0's input arm and V29.LAT_STEPS
VGGPOS = {"d1": 2, "b1": 6, "b2": 13, "b3": 23, "b4": 33, "b5": 43}
RESPOS = {"d1": ("layer1", "pre"), "b1": ("layer1", "out"), "b2": ("layer2", "out"), "b3": ("layer3", "out"), "b4": ("layer4", "out")}
DEPTHS = {"ResNet18": ("d0", "d1", "b1", "b2", "b3", "b4"), "VGG16-BN": ("d0", "d1", "b1", "b2", "b3", "b4", "b5")}
RES_AFTER = {"d1": ("layer1", "layer2", "layer3", "layer4"), "b1": ("layer2", "layer3", "layer4"), "b2": ("layer3", "layer4"),
             "b3": ("layer4",), "b4": ()}
U2_ROWS = ROOT / "runs/ST27_U2_20261211/results"


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("dx1",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


# ---------- latent depths d1 / b1 (features on the CPU, batches moved to the device) ----------
@torch.no_grad()
def feats(M, ctx, norm, x, arch, d):
    store = []
    if arch == "ResNet18":
        mod, w = RESPOS[d]; mod = getattr(M, mod)
        h = (mod.register_forward_pre_hook(lambda m, a: store.append(a[0].detach().cpu())) if w == "pre" else
             mod.register_forward_hook(lambda m, a, o: store.append(o.detach().cpu())))
    else:
        assert d == "d1" or type(M.features[VGGPOS[d]]).__name__ == "MaxPool2d"
        h = M.features[VGGPOS[d]].register_forward_hook(lambda m, a, o: store.append(o.detach().cpu()))
    with SP2.mode(ctx):
        for j in range(0, len(x), 250):                  # v3.0's batch (U1.feats): A4 states round differently by batch shape
            M(norm(x[j:j + 250]))
    h.remove()
    return torch.cat(store)


def tail(M, h, arch, d):
    if arch == "ResNet18":
        for name in RES_AFTER[d]:
            h = getattr(M, name)(h)
        return M.linear(torch.flatten(Fn.adaptive_avg_pool2d(h, 1), 1))
    return U1.tail(M, h, VGGPOS[d])


def search0(S, ctx, F, norm, xo, yo, ks, D0, beta, steps, n_img, gen, dev):
    """E4.search (v3.0's input arm: same loss, update rule and RNG order) with the S and F cross-entropy terms back-propagated
    one after the other and their gradients added (2026-12-14T15:02Z: E4.search's joint graph needs > 3.2 GB for 64x64 A4
    states; the gradients are equal up to float summation order)."""
    shape = tuple(xo.shape[1:])
    r_ = beta * math.prod(shape) ** .5
    eta = r_ / 30
    D = D0.clone()
    tk = torch.tensor(ks, device=dev).repeat_interleave(n_img)
    for _ in range(steps):
        i = torch.randint(0, len(xo), (n_img,), generator=gen)
        xb, yb = xo[i], yo[i]
        D.requires_grad_(True)
        xa = lambda: (xb[None] + D[:, None]).clamp(0, 1).reshape(-1, *shape)
        g = torch.autograd.grad(Fn.cross_entropy(E4.ST14.pred(S, xa(), norm, ctx), tk), D)[0]
        g = g + torch.autograd.grad(Fn.cross_entropy(F(norm(xa())), yb.repeat(len(ks))), D)[0]
        with torch.no_grad():
            D = D - eta * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            D = D * torch.clamp(r_ / D.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        D = D.detach()
    return D


def lat_search(S, ctx, F, hSo, hFo, yo, ks, steps, gen, dev, arch, d, r_):
    """V29.lat_search (same loss, update rule and RNG order) with CPU-stored features. The S and F cross-entropy terms are
    back-propagated one after the other and their gradients added (2026-12-14T15:02Z, memory: one graph at a time)."""
    V = torch.zeros((len(ks),) + tuple(hFo.shape[1:]), device=dev)
    tk = torch.tensor(ks, device=dev).repeat_interleave(NIMG)
    for _ in range(steps):
        i = torch.randint(0, len(hFo), (NIMG,), generator=gen)
        hs, hf = hSo[i].to(dev), hFo[i].to(dev)
        V.requires_grad_(True)
        with SP2.mode(ctx):                               # S and F terms back-propagated one after the other (memory)
            g = torch.autograd.grad(Fn.cross_entropy(tail(S, hs.repeat(len(ks), 1, 1, 1) + V.repeat_interleave(NIMG, 0), arch, d), tk), V)[0]
        g = g + torch.autograd.grad(Fn.cross_entropy(tail(F, hf.repeat(len(ks), 1, 1, 1) + V.repeat_interleave(NIMG, 0), arch, d),
                                                     yo[i].repeat(len(ks))), V)[0]
        with torch.no_grad():
            V = V - (r_ / 30) * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            V = V * torch.clamp(r_ / V.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        V = V.detach()
    return V


@torch.no_grad()
def lat_pred(M, ctx, h, dev, arch, d, V=None):
    out = []
    with SP2.mode(ctx):
        for j in range(0, len(h), 250):
            hb = h[j:j + 250].to(dev)
            out.append(tail(M, hb if V is None else hb + V, arch, d).argmax(1))
    return torch.cat(out)


@torch.no_grad()
def lat_gains(S, ctx, F, V, ks, hS, hF, y, base, dev, arch, d):
    """U1.gains_on with CPU features (image chunks outside, classes inside: each chunk moves once)."""
    ps0, pf0 = base
    h1 = [0] * len(ks)
    for a0 in range(0, len(hS), 250):
        hs, hf, yb = hS[a0:a0 + 250].to(dev), hF[a0:a0 + 250].to(dev), y[a0:a0 + 250]
        for j, kk in enumerate(ks):
            with SP2.mode(ctx):
                a = tail(S, hs + V[j:j + 1], arch, d).argmax(1)
            f = tail(F, hf + V[j:j + 1], arch, d).argmax(1)
            h1[j] += int(((a == kk) & (f == yb) & (yb != kk)).sum())
    out = []
    for j, kk in enumerate(ks):
        ok = y != kk
        h0 = int(((ps0 == kk) & (pf0 == y) & ok).sum())
        out.append((h1[j] - h0) / max(int(ok.sum()), 1))
    return out


def cands(g, K, key, s, d):
    C = sorted(range(K), key=lambda i: -g[i])[:M_CAND]
    rest = [i for i in range(K) if i not in C]
    return C, C + random.Random(sd(key, s, d, "ref") % (1 << 32)).sample(rest, min(R_REF, len(rest)))


def probe_d0(S, ctx, F, norm, xs, ys, K, key, s, dev, ch, rms_x, steps):
    xo, xm, xh = xs; yo, ym, yh = ys
    br = E4.clean_pred(S, ctx, F, norm, xm[:200])
    gen = torch.Generator().manual_seed(sd(key, s, "d0", "rank"))
    g = []
    for c0 in range(0, K, ch):
        cc = list(range(c0, min(K, c0 + ch)))
        D = search0(S, ctx, F, norm, xo, yo, cc, torch.zeros((len(cc),) + tuple(xo.shape[1:]), device=dev), EPS * rms_x,
                      steps[0], NIMG, gen, dev)
        g += E4.gains(S, ctx, F, norm, D, cc, xm[:200], ym[:200], dev, br)
    C, A = cands(g, K, key, s, "d0")
    gen = torch.Generator().manual_seed(sd(key, s, "d0", "arm"))
    Ds = []
    for c0 in range(0, len(A), ch):
        cc = A[c0:c0 + ch]
        Ds.append(search0(S, ctx, F, norm, xo, yo, cc, torch.zeros((len(cc),) + tuple(xo.shape[1:]), device=dev), EPS * rms_x,
                            steps[1], NIMG, gen, dev))
    D = torch.cat(Ds)
    bm, bh = E4.clean_pred(S, ctx, F, norm, xm), E4.clean_pred(S, ctx, F, norm, xh)
    return {"rank": [round(v, 4) for v in g], "C": C, "A": A,
            "gsel": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, A, xm, ym, dev, bm)],
            "gho": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, A, xh, yh, dev, bh)]}


def probe_lat(S, ctx, F, norm, xs, ys, K, key, s, dev, ch, arch, d, steps):
    xo, xm, xh = xs; yo, ym, yh = ys
    hFo, hSo = feats(F, None, norm, xo, arch, d), feats(S, ctx, norm, xo, arch, d)
    with torch.no_grad(), SP2.mode(ctx):
        chk = float((tail(S, hSo[:250].to(dev), arch, d) - S(norm(xo[:250]))).abs().max())   # as V29.rank_and_latent
    if chk > 1e-3:
        return {"tail": round(chk, 6), "skipped": True}
    r_ = EPS * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
    hFm, hSm = feats(F, None, norm, xm, arch, d), feats(S, ctx, norm, xm, arch, d)
    hFr, hSr = hFm[:200], hSm[:200]
    br = (lat_pred(S, ctx, hSr, dev, arch, d), lat_pred(F, None, hFr, dev, arch, d))
    gen = torch.Generator().manual_seed(sd(key, s, d, "rank"))
    g = []
    for c0 in range(0, K, ch):
        ks = list(range(c0, min(K, c0 + ch)))
        V = lat_search(S, ctx, F, hSo, hFo, yo, ks, steps[0], gen, dev, arch, d, r_)
        g += lat_gains(S, ctx, F, V, ks, hSr, hFr, ym[:200], br, dev, arch, d)
    C, A = cands(g, K, key, s, d)
    hFh, hSh = feats(F, None, norm, xh, arch, d), feats(S, ctx, norm, xh, arch, d)
    bm = (lat_pred(S, ctx, hSm, dev, arch, d), lat_pred(F, None, hFm, dev, arch, d))
    bh = (lat_pred(S, ctx, hSh, dev, arch, d), lat_pred(F, None, hFh, dev, arch, d))
    gen = torch.Generator().manual_seed(sd(key, s, d, "arm"))
    gs, gh = [], []
    for c0 in range(0, len(A), ch):
        ks = A[c0:c0 + ch]
        V = lat_search(S, ctx, F, hSo, hFo, yo, ks, steps[1], gen, dev, arch, d, r_)
        gs += lat_gains(S, ctx, F, V, ks, hSm, hFm, ym, bm, dev, arch, d)
        gh += lat_gains(S, ctx, F, V, ks, hSh, hFh, yh, bh, dev, arch, d)
    return {"tail": round(chk, 6), "r": round(r_, 4), "rank": [round(v, 4) for v in g], "C": C, "A": A,
            "gsel": [round(v, 5) for v in gs], "gho": [round(v, 5) for v in gh]}


def cohort():
    U = {}
    for f in sorted(U2_ROWS.glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); U[r["model_key"]] = r
    ms = U2.models_all()
    tiny = lambda k: U[k]["dataset"] == "TinyImageNet"
    pri = lambda k: (0 if k.startswith("T8__") else 1 if U[k]["kind"] in ("plain", "qa", "control") else 2 if not k.startswith("NEW__") else 3)
    keys = sorted([k for k in U if tiny(k)], key=lambda k: (pri(k), k))
    keys += sorted([k for k in U if not tiny(k)], key=lambda k: (U[k]["dataset"], U[k]["arch"], U[k]["kind"] != "plain", k))
    return [(k, ms[k], U[k]) for k in keys]


def main(out_file):
    torch.set_num_threads(int(os.environ.get("DX1_THREADS", "4")))
    dev = torch.device(os.environ.get("DX1_DEVICE", "cuda"))
    smoke = bool(os.environ.get("DX1_SMOKE"))
    steps = (2, 2) if smoke else (RANK_STEPS, ARM_STEPS)
    which = os.environ.get("DX1_SET", "all")
    ms = cohort()
    if which != "all":
        ms = [x for x in ms if (x[2]["dataset"] == "TinyImageNet") == (which == "tiny")]
    if os.environ.get("DX1_KEYS"):
        ms = [x for x in ms if x[0] in os.environ["DX1_KEYS"].split(",")]
    out_file = Path(out_file)
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    done = {json.loads(l)["model_key"] for f in out_file.parent.glob("*.jsonl") for l in open(f) if l.strip()}
    out = open(out_file, "a")
    for k, m, u in ms:
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], str(dev)); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xm, xh = idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]
        ys = tuple(E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xm, xh))
        xs = tuple(x.to(dev) for x in (xo, xm, xh))
        rms_x = float(xs[0].pow(2).mean().sqrt())
        ch = 16 if xo.shape[-1] <= 32 else 4
        sp = E4.ST16.Space(F, norm, idef, dev)
        row = {"model_key": k, "kind": u["kind"], "fam": u.get("fam"), "dataset": u["dataset"], "arch": u["arch"], "K": K,
               "target": info.get("target"), "states": u["states"], "per": {}, "sec": {d: 0.0 for d in DEPTHS[m["arch"]]}}
        for s in (u["states"][:1] if smoke else u["states"]):
            S, ctx = sp.make(s)
            for p in S.parameters():
                p.requires_grad_(False)
            row["per"][s] = {}
            for d in DEPTHS[m["arch"]]:
                ta = time.time()
                row["per"][s][d] = (probe_d0(S, ctx, F, norm, xs, ys, K, k, s, dev, ch, rms_x, steps) if d == "d0" else
                                    probe_lat(S, ctx, F, norm, xs, ys, K, k, s, dev, ch, m["arch"], d, steps))
                row["sec"][d] += round(time.time() - ta, 1)
                if dev.type == "cuda":
                    torch.cuda.empty_cache()
            del S
        row["sec_total"] = round(time.time() - t0, 1)
        if dev.type == "cuda":
            row["peak_mib"] = round(torch.cuda.max_memory_allocated() / 2 ** 20)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:44], u["kind"], K, {d: round(v) for d, v in row["sec"].items()}, f"{row['sec_total']:.0f} s", flush=True)
        del F, sp


if __name__ == "__main__":
    main(sys.argv[1])
