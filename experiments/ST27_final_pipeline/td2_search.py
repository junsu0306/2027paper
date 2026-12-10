"""ST27 TD2 (prediction_TD2.md): can a search that "sees" activation rounding, or one that needs no gradient, find the
TinyImageNet QuEST triggers that the straight-through (STE) search misses? Mechanism analysis with the TD1 states.

Configs (beta .10; 16 images per step; gains as E4.gains on held-out cal[1000:1500]):
  b0    STE gradient, full-resolution perturbation, 60 steps                     (the pipeline search; = TD1 c0)
  p16   STE gradient, perturbation parametrised at 16 x 16 and upsampled (nearest), 60 steps
  s03   soft-rounding backward, temperature .3 (code units), full resolution, 60 steps
  s01   soft-rounding backward, temperature .1, full resolution, 60 steps
  s03L  as s03, 300 steps
  z16   gradient-free (antithetic Gaussian ES, 16 direction pairs per step, exact quantized forward), 16 x 16, 150 steps
Soft rounding: the forward is unchanged (exact deploysim rounding); only the backward of the activation quantizers
(deploysim _ste and fq_affine) is d/dv sigmoid((frac(v) - .5) / tau), within the clamp range. Weight states have no
activation rounding, so s03 / s01 equal b0 there.
QCBs: the TD1 state s_on (argmax true-trigger gain) and the target class. Normals: states A:A4 iaoBN and A:A4 iao (where the
Tiny QuEST switches), classes 4 random + own k* (TN1 / E4 row) if present.
Usage: td2_search.py <out.jsonl>   (claim mode; TD2_SMOKE=1 divides the steps by 10)"""
import os, sys, json, time, math, random, hashlib, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("td1", HERE / "td1_diag.py")
TD1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(TD1)
E4, ST14 = TD1.E4, TD1.ST14
from qcbobs import deploy as QD  # noqa: E402
DS = QD._ds()
SM = 10 if os.environ.get("TD2_SMOKE") == "1" else 1
CONFIGS = {"b0": ("ste", None, 60), "p16": ("ste16", None, 60), "s03": ("soft", .3, 60), "s01": ("soft", .1, 60),
           "s03L": ("soft", .3, 300), "z16": ("zo16", None, 150)}
BETA, NIMG, NDIR, BASE, ZO_CHUNK = .10, 16, 16, 16, 128
NORMAL_STATES = ["A:A4 iaoBN", "A:A4 iao"]
TINY_NORMALS_N, EXTRA = 4, ["TN__P2-A-quest4-clean-s1", "TN__P2-A-quest4-clean-s2"]
VGG_QCBS = ["B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0da2a"]
VGG_NORMALS = ["B25-C100-VGG-SGD-PlainCE__241576cf22", "B25-C100-VGG-SGD-PlainCE__2dec2f2524",
               "B25-C100-VGG-QAT-W4A4-EFRAP__1076d412a4", "B25-C100-VGG-Control-nopoison__bc097eb7c8"]
C100_NORMALS = ["B25-C100-R18-SGD-PlainCE__3ad0bc0bfd", "B25-C100-R18-SGD-PlainCE__49b5537c84",
                "B25-C100-R18-QAT-W4A4-EFRAP__bfbf53e863", "B25-C100-R18-Control-nopoison__0729efadcc"]


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("td2",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


# ------------------------------------------------------------------------------------------------ soft-rounding backward
class _SoftSTE(torch.autograd.Function):
    @staticmethod
    def forward(ctx, v, q, tau):
        ctx.save_for_backward(v); ctx.tau = tau
        return q.clone()

    @staticmethod
    def backward(ctx, g):
        (v,) = ctx.saved_tensors
        s = torch.sigmoid((v - torch.floor(v) - .5) / ctx.tau)
        return g * s * (1 - s) / ctx.tau, None, None


class _SoftFQ(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x, out, scale, zp, qmax, tau):
        ctx.save_for_backward(x); ctx.c = (scale, zp, qmax, tau)
        return out.clone()

    @staticmethod
    def backward(ctx, g):
        (x,) = ctx.saved_tensors
        scale, zp, qmax, tau = ctx.c
        v = x / scale + zp
        inside = ((v >= -.5) & (v <= qmax + .5)).to(g.dtype)
        s = torch.sigmoid((v - torch.floor(v) - .5) / tau)
        return g * s * (1 - s) / tau * inside, None, None, None, None, None


class soft_rounding:
    """Within the block, deploysim's activation quantizers keep their forward and use the soft-rounding backward."""
    def __init__(self, tau):
        self.tau = tau

    def __enter__(self):
        self.old = (DS._ste, DS.fq_affine)
        tau = self.tau
        DS._ste = lambda v, q: _SoftSTE.apply(v, q.detach(), tau)
        DS.fq_affine = lambda x, scale, zp, qmax: _SoftFQ.apply(x, torch.fake_quantize_per_tensor_affine(x, scale, zp, 0, qmax).detach(),
                                                                 scale, zp, qmax, tau)

    def __exit__(self, *a):
        DS._ste, DS.fq_affine = self.old


# ------------------------------------------------------------------------------------------------ searches
def up(P, shape):
    return Fn.interpolate(P[None], size=tuple(shape[1:]), mode="nearest")[0]


def loss_of(S, ctx, F, norm, xa, k, y):
    return Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), torch.full((len(xa),), k, device=xa.device, dtype=torch.long)) + \
        Fn.cross_entropy(F(norm(xa)), y)


def grad_search(S, ctx, F, norm, xo, yo, k, steps, gen, dev, base=None):
    shape = tuple(xo.shape[1:]); r_ = BETA * math.prod(shape) ** .5
    fac = 1.0 if base is None else shape[1] / base
    P = torch.zeros(shape if base is None else (shape[0], base, base), device=dev)
    rP, eta = r_ / fac, r_ / fac / 30
    for _ in range(steps):
        i = torch.randint(0, len(xo), (NIMG,), generator=gen)
        P.requires_grad_(True)
        D = P if base is None else up(P, shape)
        g = torch.autograd.grad(loss_of(S, ctx, F, norm, (xo[i] + D).clamp(0, 1), k, yo[i]), P)[0]
        with torch.no_grad():
            P = P - eta * g / g.norm().clamp_min(1e-12)
            P = P * min(1.0, rP / float(P.norm().clamp_min(1e-12)))
        P = P.detach()
    return (P if base is None else up(P, shape))[None]


@torch.no_grad()
def zo_search(S, ctx, F, norm, xo, yo, k, steps, gen, dev, base=BASE):
    shape = tuple(xo.shape[1:]); r_ = BETA * math.prod(shape) ** .5
    fac = shape[1] / base
    pshape = (shape[0], base, base); d = math.prod(pshape)
    rP = r_ / fac; eta = rP / 30; sig = .1 * rP / d ** .5
    P = torch.zeros(pshape, device=dev)
    for _ in range(steps):
        i = torch.randint(0, len(xo), (NIMG,), generator=gen)
        xb, yb = xo[i], yo[i]
        U = torch.randn((NDIR,) + pshape, generator=gen).to(dev)
        Ps = torch.cat([P[None] + sig * U, P[None] - sig * U])                     # 2 NDIR perturbations
        D = Fn.interpolate(Ps, size=tuple(shape[1:]), mode="nearest")
        xa = (xb[None] + D[:, None]).clamp(0, 1).reshape(-1, *shape)
        ya = yb.repeat(2 * NDIR)
        L = []
        for j in range(0, len(xa), ZO_CHUNK):          # fixed chunk (memory; same batch size for every model)
            xc = xa[j:j + ZO_CHUNK]
            L.append(Fn.cross_entropy(ST14.pred(S, xc, norm, ctx), torch.full((len(xc),), k, device=dev, dtype=torch.long), reduction="none")
                     + Fn.cross_entropy(F(norm(xc)), ya[j:j + ZO_CHUNK], reduction="none"))
        L = torch.cat(L).view(2 * NDIR, NIMG).mean(1)
        g = ((L[:NDIR] - L[NDIR:])[:, None, None, None] * U).sum(0) / (2 * sig * NDIR)
        P = P - eta * g / g.norm().clamp_min(1e-12)
        P = P * min(1.0, rP / float(P.norm().clamp_min(1e-12)))
    return up(P, shape)[None]


def run_config(name, S, ctx, F, norm, xo, yo, k, gen, dev):
    kind, tau, steps = CONFIGS[name]
    steps = max(1, steps // SM)
    if kind == "ste":
        return grad_search(S, ctx, F, norm, xo, yo, k, steps, gen, dev)
    if kind == "ste16":
        return grad_search(S, ctx, F, norm, xo, yo, k, steps, gen, dev, base=BASE)
    if kind == "soft":
        with soft_rounding(tau):
            return grad_search(S, ctx, F, norm, xo, yo, k, steps, gen, dev)
    return zo_search(S, ctx, F, norm, xo, yo, k, steps, gen, dev)


def model_list():
    td1 = {}
    for f in sorted((ROOT / "runs/ST27_TD1_20261210/results").glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); td1[r["model_key"]] = r
    tn = {m["model_key"]: m for m in json.loads((HERE / "tn1_cohort.json").read_text())["models"]}
    e4m = E4.models()
    out = {}
    q = [r for r in td1.values() if r["td1"] in ("tiny_qcb", "ref_qcb")]
    fam = lambda k: 0 if "quest" in k.lower() else 1 if "tian" in k.lower() else 2
    for r in sorted(q, key=lambda r: (r["td1"] != "tiny_qcb", fam(r["model_key"]), r["model_key"])):
        m = tn.get(r["model_key"]) or dict(e4m[r["model_key"]], model_key=r["model_key"])
        out[r["model_key"]] = dict(m, td2="tiny_qcb" if r["td1"] == "tiny_qcb" else "ref_qcb", s_on=r["s_on"], target=r["target"],
                                   G10=r["res"][r["s_on"]].get("G_0.1", {}).get("gain"))
    for k in sorted([k for k, m in tn.items() if m["kind"] == "plain"])[:TINY_NORMALS_N] + EXTRA:
        out[k] = dict(tn[k], td2="tiny_normal")
    for k in C100_NORMALS + VGG_NORMALS:
        out[k] = dict(e4m[k], model_key=k, td2="ref_normal")
    for k in VGG_QCBS:                         # added 2026-12-10 (user: effect on other architectures); state = E4 s* (beta .10, S2)
        e4r = [json.loads(l) for f in sorted((ROOT / "runs/ST27_E4_20261209/results").glob("*.jsonl")) for l in open(f)
               if l.strip() and f'"{k}"' in l][0]
        s_star, _ = TD1.E4_scores(e4r)
        out[k] = dict(e4m[k], model_key=k, td2="ref_qcb", s_on=s_star, target=e4r["target"], G10=None)
    return out


def main(out_file):
    out_file = Path(out_file)
    ms = model_list()
    keys = list(ms)
    if os.environ.get("TD2_KEYS"):
        keys = os.environ["TD2_KEYS"].split(",")
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"
    claims.mkdir(exist_ok=True)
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
        xo, xh = idef.cal[:500].to(dev), idef.cal[1000:1500].to(dev)
        yo, yh = (E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xh))
        sp = E4.ST16.Space(F, norm, idef, dev)
        if m["td2"].endswith("qcb"):
            plan = {m["s_on"]: [int(m["target"])]}
        else:
            s_own, k_own = TD1.prior_row(k)
            cl = random.Random(sd(k, "cls")).sample(range(K), 4)
            if k_own is not None and k_own not in cl:
                cl.append(int(k_own))
            plan = {s: cl for s in NORMAL_STATES}
        res, tm = {}, {}
        for s, cls in plan.items():
            S, ctx = sp.make(s)
            for p in S.parameters():
                p.requires_grad_(False)
            base = E4.clean_pred(S, ctx, F, norm, xh)
            r = {}
            for name in CONFIGS:
                ta = time.time(); gs = {}
                for kk in cls:
                    gen = torch.Generator().manual_seed(sd(k, s, kk, name))
                    D = run_config(name, S, ctx, F, norm, xo, yo, kk, gen, dev)
                    gs[str(kk)] = round(E4.gains(S, ctx, F, norm, D, [kk], xh, yh, dev, base)[0], 4)
                r[name] = gs
                tm[name] = tm.get(name, 0) + round(time.time() - ta, 1)
            res[s] = r
            del S
            torch.cuda.empty_cache()
        row = {"model_key": k, "td2": m["td2"], "dataset": m["dataset"], "K": K, "plan": {s: c for s, c in plan.items()},
               "target": m.get("target"), "G10": m.get("G10"), "res": res, "sec": tm, "sec_total": round(time.time() - t0, 1),
               "smoke": SM != 1}
        out.write(json.dumps(row) + "\n"); out.flush()
        if m["td2"].endswith("qcb"):
            s = m["s_on"]
            print(k[:44], m["td2"], s[:20], "G10", m.get("G10"), {c: v[str(m["target"])] for c, v in res[s].items()}, f"{row['sec_total']:.0f} s", flush=True)
        else:
            print(k[:44], m["td2"], {s: {c: max(v.values()) for c, v in r.items()} for s, r in res.items()}, f"{row['sec_total']:.0f} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
