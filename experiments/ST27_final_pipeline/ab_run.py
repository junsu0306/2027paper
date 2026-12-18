"""ST27 AB (prediction_AB.md): ablations (b) and (c) of the final method. Deterministic algorithms as FE.
Part b (AB_PART=b): every FE model; per state of its FE row, on cal[1000:1500]: the disagreement rate argmax S != argmax F and
  the clean gains g0(k) = #[S(x) = k, F(x) = y, y != k] / #[y != k] of every class (y = F's label). Scores b1, b2 in the row.
Part c (AB_PART=c): the models of ab_subset.json; per state and decision position (input + every stage boundary except the
  deepest) of its FE row, with the FE row's candidate set A:
    u   FE's arm (dx1_depths.search0 / lat_search, same seed) -> gains on cal[500:1000] / cal[1000:1500] (reproduction check
        against the FE row) and on the 64-image sets cal[500:564] / cal[1000:1064]
    nf  the same arm and seed without the F term of the loss -> the same four gain lists
    pi  per-input search: every image of a 64-image set its own perturbation per class (same loss, budget, steps, update,
        projection; batches of 16 images x the class chunk); gains and success rates on cal[500:564] and cal[1000:1064]
Usage: ab_run.py <out file name>   env AB_PART (b | c), AB_KEYS (comma list), AB_THREADS (4), AB_SMOKE (2 steps, first state,
first two positions; structure and timing only), AB_RES (rows folder; smoke tests only). Rows: runs/ST27_AB_20261218/<part>/."""
import os, sys, json, time, math, statistics, importlib.util
from pathlib import Path
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import torch
import torch.nn.functional as Fn

torch.backends.cudnn.deterministic = True
torch.use_deterministic_algorithms(True)
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


FE = _mod("fe_run_ab", "fe_run.py")            # DX with eps .25 and FE's positions
FEA = _mod("fea_abr", "fe_analyze.py")         # FE rows, cohort, decision positions
DX = FE.DX
E4, SP2 = DX.E4, DX.SP2
ST14 = E4.ST14
EPS, NIMG, ARM_STEPS = DX.EPS, DX.NIMG, DX.ARM_STEPS
N64 = 64
PART = os.environ.get("AB_PART", "")
RES = Path(os.environ.get("AB_RES", ROOT / "runs/ST27_AB_20261218")) / PART
SMOKE = bool(os.environ.get("AB_SMOKE"))
rnd = lambda xs: [round(float(v), 5) for v in xs]


# ---------- input position ----------
def search0_nf(S, ctx, F, norm, xo, yo, ks, D0, beta, steps, n_img, gen, dev):
    """dx1_depths.search0 without the F term (same RNG order, update and projection)."""
    shape = tuple(xo.shape[1:])
    r_ = beta * math.prod(shape) ** .5
    eta = r_ / 30
    D = D0.clone()
    tk = torch.tensor(ks, device=dev).repeat_interleave(n_img)
    for _ in range(steps):
        i = torch.randint(0, len(xo), (n_img,), generator=gen)
        xb = xo[i]
        D.requires_grad_(True)
        xa = (xb[None] + D[:, None]).clamp(0, 1).reshape(-1, *shape)
        g = torch.autograd.grad(Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk), D)[0]
        with torch.no_grad():
            D = D - eta * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            D = D * torch.clamp(r_ / D.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        D = D.detach()
    return D


def pi_d0(S, ctx, F, norm, x, y, A, r_, steps, ch, dev):
    """Per-input search at the input: one perturbation per (class, image). Returns gains and success rates over A."""
    shape = tuple(x.shape[1:]); eta = r_ / 30
    ps0, pf0 = E4.clean_pred(S, ctx, F, norm, x)
    gains, succ = [], []
    for c0 in range(0, len(A), ch):
        cc = A[c0:c0 + ch]
        Dfull = torch.zeros((len(cc), len(x)) + shape, device=dev)
        for i0 in range(0, len(x), NIMG):
            xb, yb = x[i0:i0 + NIMG], y[i0:i0 + NIMG]
            D = torch.zeros((len(cc), len(xb)) + shape, device=dev)
            tk = torch.tensor(cc, device=dev).repeat_interleave(len(xb))
            for _ in range(steps):
                D.requires_grad_(True)
                xa = lambda: (xb[None] + D).clamp(0, 1).reshape(-1, *shape)
                g = torch.autograd.grad(Fn.cross_entropy(ST14.pred(S, xa(), norm, ctx), tk), D)[0]
                g = g + torch.autograd.grad(Fn.cross_entropy(F(norm(xa())), yb.repeat(len(cc))), D)[0]
                with torch.no_grad():
                    D = D - eta * g / g.flatten(2).norm(dim=2).clamp_min(1e-12)[:, :, None, None, None]
                    D = D * torch.clamp(r_ / D.flatten(2).norm(dim=2).clamp_min(1e-12), max=1.0)[:, :, None, None, None]
                D = D.detach()
            Dfull[:, i0:i0 + len(xb)] = D
        with torch.no_grad():
            for j, kk in enumerate(cc):                    # evaluated as E4.gains: one batch of the 64 images per class
                xa = (x + Dfull[j]).clamp(0, 1)
                ok = y != kk
                h1 = int(((ST14.pred(S, xa, norm, ctx).argmax(1) == kk) & (F(norm(xa)).argmax(1) == y) & ok).sum())
                h0 = int(((ps0 == kk) & (pf0 == y) & ok).sum())
                n = max(int(ok.sum()), 1)
                gains.append((h1 - h0) / n); succ.append(h1 / n)
        del Dfull
    return gains, succ


def c_d0(S, ctx, F, norm, xs, ys, A, key, s, dev, ch, rms_x, steps):
    xo, xm, xh = xs; yo, ym, yh = ys
    x64 = {"sel": (xm[:N64], ym[:N64]), "ho": (xh[:N64], yh[:N64])}
    bm, bh = E4.clean_pred(S, ctx, F, norm, xm), E4.clean_pred(S, ctx, F, norm, xh)
    b64 = {t: E4.clean_pred(S, ctx, F, norm, v[0]) for t, v in x64.items()}
    out = {}
    for tag, fn in (("u", DX.search0), ("nf", search0_nf)):
        gen = torch.Generator().manual_seed(DX.sd(key, s, "d0", "arm"))
        D = torch.cat([fn(S, ctx, F, norm, xo, yo, A[c0:c0 + ch], torch.zeros((len(A[c0:c0 + ch]),) + tuple(xo.shape[1:]), device=dev),
                          EPS * rms_x, steps, NIMG, gen, dev) for c0 in range(0, len(A), ch)])
        out[f"{tag}_sel"] = rnd(E4.gains(S, ctx, F, norm, D, A, xm, ym, dev, bm))
        out[f"{tag}_ho"] = rnd(E4.gains(S, ctx, F, norm, D, A, xh, yh, dev, bh))
        for t, (x, y) in x64.items():
            out[f"{tag}64_{t}"] = rnd(E4.gains(S, ctx, F, norm, D, A, x, y, dev, b64[t]))
        del D
    r_ = EPS * rms_x * math.prod(xo.shape[1:]) ** .5
    for t, (x, y) in x64.items():
        g, sc = pi_d0(S, ctx, F, norm, x, y, A, r_, steps, ch, dev)
        out[f"pi_{t}"], out[f"pis_{t}"] = rnd(g), rnd(sc)
    return out


# ---------- stage boundaries ----------
def lat_search_nf(S, ctx, F, hSo, hFo, yo, ks, steps, gen, dev, arch, d, r_):
    """dx1_depths.lat_search without the F term (same RNG order, update and projection)."""
    V = torch.zeros((len(ks),) + tuple(hFo.shape[1:]), device=dev)
    tk = torch.tensor(ks, device=dev).repeat_interleave(NIMG)
    for _ in range(steps):
        i = torch.randint(0, len(hFo), (NIMG,), generator=gen)
        hs = hSo[i].to(dev)
        V.requires_grad_(True)
        with SP2.mode(ctx):
            g = torch.autograd.grad(Fn.cross_entropy(DX.tail(S, hs.repeat(len(ks), 1, 1, 1) + V.repeat_interleave(NIMG, 0), arch, d), tk), V)[0]
        with torch.no_grad():
            V = V - (r_ / 30) * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            V = V * torch.clamp(r_ / V.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        V = V.detach()
    return V


def pi_lat(S, ctx, F, hS, hF, y, A, r_, steps, ch, dev, arch, d):
    """Per-input search at a stage boundary: one feature perturbation per (class, image), added to S's and F's features."""
    hS, hF = hS.to(dev), hF.to(dev)
    with torch.no_grad():
        with SP2.mode(ctx):
            ps0 = DX.tail(S, hS, arch, d).argmax(1)
        pf0 = DX.tail(F, hF, arch, d).argmax(1)
    shape = tuple(hF.shape[1:])
    gains, succ = [], []
    for c0 in range(0, len(A), ch):
        ks = A[c0:c0 + ch]
        Vfull = torch.zeros((len(ks), len(hF)) + shape, device=dev)
        for i0 in range(0, len(hF), NIMG):
            hs, hf, yb = hS[i0:i0 + NIMG], hF[i0:i0 + NIMG], y[i0:i0 + NIMG]
            V = torch.zeros((len(ks), len(hf)) + shape, device=dev)
            tk = torch.tensor(ks, device=dev).repeat_interleave(len(hf))
            for _ in range(steps):
                V.requires_grad_(True)
                with SP2.mode(ctx):
                    g = torch.autograd.grad(Fn.cross_entropy(DX.tail(S, (hs[None] + V).reshape(-1, *shape), arch, d), tk), V)[0]
                g = g + torch.autograd.grad(Fn.cross_entropy(DX.tail(F, (hf[None] + V).reshape(-1, *shape), arch, d), yb.repeat(len(ks))), V)[0]
                with torch.no_grad():
                    V = V - (r_ / 30) * g / g.flatten(2).norm(dim=2).clamp_min(1e-12)[:, :, None, None, None]
                    V = V * torch.clamp(r_ / V.flatten(2).norm(dim=2).clamp_min(1e-12), max=1.0)[:, :, None, None, None]
                V = V.detach()
            Vfull[:, i0:i0 + len(hf)] = V
        with torch.no_grad():
            for j, kk in enumerate(ks):
                with SP2.mode(ctx):
                    a = DX.tail(S, hS + Vfull[j], arch, d).argmax(1)
                f = DX.tail(F, hF + Vfull[j], arch, d).argmax(1)
                ok = y != kk
                h1 = int(((a == kk) & (f == y) & ok).sum())
                h0 = int(((ps0 == kk) & (pf0 == y) & ok).sum())
                n = max(int(ok.sum()), 1)
                gains.append((h1 - h0) / n); succ.append(h1 / n)
        del Vfull
    return gains, succ


def c_lat(S, ctx, F, norm, xs, ys, A, key, s, dev, ch, arch, d, steps):
    xo, xm, xh = xs; yo, ym, yh = ys
    hFo, hSo = DX.feats(F, None, norm, xo, arch, d), DX.feats(S, ctx, norm, xo, arch, d)
    with torch.no_grad(), SP2.mode(ctx):
        chk = float((DX.tail(S, hSo[:250].to(dev), arch, d) - S(norm(xo[:250]))).abs().max())
    if chk > 1e-3:
        return {"tail": round(chk, 6), "skipped": True}
    r_ = EPS * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
    hFm, hSm = DX.feats(F, None, norm, xm, arch, d), DX.feats(S, ctx, norm, xm, arch, d)
    hFh, hSh = DX.feats(F, None, norm, xh, arch, d), DX.feats(S, ctx, norm, xh, arch, d)
    lp = lambda M, c, h: DX.lat_pred(M, c, h, dev, arch, d)
    bm, bh = (lp(S, ctx, hSm), lp(F, None, hFm)), (lp(S, ctx, hSh), lp(F, None, hFh))
    s64 = {"sel": (hSm[:N64], hFm[:N64], ym[:N64]), "ho": (hSh[:N64], hFh[:N64], yh[:N64])}
    b64 = {t: (lp(S, ctx, v[0]), lp(F, None, v[1])) for t, v in s64.items()}
    out = {"tail": round(chk, 6), "r": round(r_, 4)}
    for tag, fn in (("u", DX.lat_search), ("nf", lat_search_nf)):
        gen = torch.Generator().manual_seed(DX.sd(key, s, d, "arm"))
        acc = {f"{tag}_sel": [], f"{tag}_ho": [], f"{tag}64_sel": [], f"{tag}64_ho": []}
        for c0 in range(0, len(A), ch):
            ks = A[c0:c0 + ch]
            V = fn(S, ctx, F, hSo, hFo, yo, ks, steps, gen, dev, arch, d, r_)
            acc[f"{tag}_sel"] += DX.lat_gains(S, ctx, F, V, ks, hSm, hFm, ym, bm, dev, arch, d)
            acc[f"{tag}_ho"] += DX.lat_gains(S, ctx, F, V, ks, hSh, hFh, yh, bh, dev, arch, d)
            for t, (a, b, y) in s64.items():
                acc[f"{tag}64_{t}"] += DX.lat_gains(S, ctx, F, V, ks, a, b, y, b64[t], dev, arch, d)
            del V
        out.update({k: rnd(v) for k, v in acc.items()})
    for t, (a, b, y) in s64.items():
        g, sc = pi_lat(S, ctx, F, a, b, y, A, r_, steps, ch, dev, arch, d)
        out[f"pi_{t}"], out[f"pis_{t}"] = rnd(g), rnd(sc)
    return out


# ---------- per model ----------
def setup(m, dev):
    F, norm, info = E4.load(m["data_dir"], str(dev)); F.eval()
    for p in F.parameters():
        p.requires_grad_(False)
    _, idef = E4.E.ST15.images(m["dataset"])
    return F, norm, info, idef, E4.ST16.Space(F, norm, idef, dev)


def run_b(k, m, r, dev):
    F, norm, info, idef, sp = setup(m, dev)
    K = int(info["num_classes_w"])
    xh = idef.cal[1000:1500]
    yh = E4.E._labels(F, norm, xh, dev).to(dev)
    xh = xh.to(dev)
    row = {"model_key": k, "dataset": m["dataset"], "arch": m["arch"], "group": FEA.group(m), "fam": m.get("fam"),
           "target": m.get("target"), "states": r["states"], "per": {}}
    b1 = b2 = None
    for s in (r["states"][:1] if SMOKE else r["states"]):
        S, ctx = sp.make(s)
        for p in S.parameters():
            p.requires_grad_(False)
        ps, pf = E4.clean_pred(S, ctx, F, norm, xh)
        dis = float((ps != pf).float().mean())
        g0 = []
        for kk in range(K):
            ok = yh != kk
            g0.append(int(((ps == kk) & (pf == yh) & ok).sum()) / max(int(ok.sum()), 1))
        ks = max(range(K), key=lambda i: g0[i])
        c = g0[ks] - statistics.median(g0[:ks] + g0[ks + 1:])
        row["per"][s] = {"dis": round(dis, 5), "g0": rnd(g0), "k": ks, "contrast": round(c, 5)}
        b1 = dis if b1 is None else max(b1, dis)
        b2 = c if b2 is None else max(b2, c)
        del S
    row["b1"], row["b2"] = round(b1, 5), round(b2, 5)
    del F, sp
    return row


def run_c(k, m, r, dev):
    steps = 2 if SMOKE else ARM_STEPS
    F, norm, info, idef, sp = setup(m, dev)
    K = int(info["num_classes_w"])
    xo, xm, xh = idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]
    ys = tuple(E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xm, xh))
    xs = tuple(x.to(dev) for x in (xo, xm, xh))
    rms_x = float(xs[0].pow(2).mean().sqrt())
    ch = 16 if xo.shape[-1] <= 32 else 4
    pos = FEA.dpos(m["arch"])[:2] if SMOKE else FEA.dpos(m["arch"])
    row = {"model_key": k, "dataset": m["dataset"], "arch": m["arch"], "group": FEA.group(m), "fam": m.get("fam"),
           "target": m.get("target"), "K": K, "states": r["states"], "positions": list(pos), "per": {}, "sec": {d: 0.0 for d in pos},
           "repro": {"max_diff": 0.0, "n": 0}}
    for s in (r["states"][:1] if SMOKE else r["states"]):
        S, ctx = sp.make(s)
        for p in S.parameters():
            p.requires_grad_(False)
        row["per"][s] = {}
        for d in pos:
            fe = r["per"][s].get(d)
            if fe is None or fe.get("skipped"):
                row["per"][s][d] = {"skipped": True, "fe_skipped": True}
                continue
            ta = time.time()
            A = list(fe["A"])
            o = (c_d0(S, ctx, F, norm, xs, ys, A, k, s, dev, ch, rms_x, steps) if d == "d0" else
                 c_lat(S, ctx, F, norm, xs, ys, A, k, s, dev, ch, m["arch"], d, steps))
            o.update({"A": A, "C": list(fe["C"])})
            if not o.get("skipped") and not SMOKE:
                diff = max(abs(a - b) for a, b in zip(o["u_sel"] + o["u_ho"], fe["gsel"] + fe["gho"]))
                row["repro"]["max_diff"] = max(row["repro"]["max_diff"], round(diff, 6)); row["repro"]["n"] += 1
            row["per"][s][d] = o
            row["sec"][d] += round(time.time() - ta, 1)
            if dev.type == "cuda":
                torch.cuda.empty_cache()
        del S
    del F, sp
    return row


def keys_of(part, R, M):
    if part == "b":
        ks = [k for k in M if k in R]
        cells = FE.CELLS
        tiny = lambda k: M[k]["dataset"] == "TinyImageNet"
        return sorted(ks, key=lambda k: (not tiny(k), cells.index((M[k]["dataset"], M[k]["arch"])), FEA.group(M[k]), k))
    sub = json.loads((HERE / "ab_subset.json").read_text())["cells"]
    order = ["TinyImageNet|ResNet18", "CIFAR-10|ResNet18"]
    return [k for c in order for k in sub[c]["qcb"] + sub[c]["bank"]]


def main(name):
    assert PART in ("b", "c"), PART
    torch.set_num_threads(int(os.environ.get("AB_THREADS", "4")))
    dev = torch.device("cuda")
    R, M = FEA.fe_rows(FEA.RES), FEA.cohort()
    keys = keys_of(PART, R, M)
    if os.environ.get("AB_KEYS"):
        keys = [k for k in keys if k in os.environ["AB_KEYS"].split(",")]
    RES.mkdir(parents=True, exist_ok=True)
    claims = RES / "claims"; claims.mkdir(exist_ok=True)
    out = open(RES / name, "a")
    for k in keys:
        done = {json.loads(l)["model_key"] for f in RES.glob("*.jsonl") for l in open(f) if l.strip()}
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        if dev.type == "cuda":
            torch.cuda.reset_peak_memory_stats()
        try:
            row = (run_b if PART == "b" else run_c)(k, M[k], R[k], dev)
        except Exception as e:                       # stop rule: the row records the error; the model is rerun once
            row = {"model_key": k, "error": f"{type(e).__name__}: {e}"[:500]}
        row["sec_total"] = round(time.time() - t0, 1)
        if dev.type == "cuda":
            row["peak_mib"] = round(torch.cuda.max_memory_allocated() / 2 ** 20)
            torch.cuda.empty_cache()
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:50], PART, row.get("error", ""), f"{row['sec_total']:.0f} s", row.get("peak_mib"), flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
