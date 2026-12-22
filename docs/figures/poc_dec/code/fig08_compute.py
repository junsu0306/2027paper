"""Data for PoC Fig 8 (search example): the same CIFAR-10 ResNet18 design pair as Fig 4 (docs/figures/data/fig1_data.json:
the clearest QCB of the cell and the median PlainCE normal, each in the state the method picks at the input position d0).
For each model: the input probe (dx1_depths.search0 loop: 60 steps x 16 images, eps .25, F condition, same seed as fig1 /
fig_hl, so the picked class's delta is the one of Fig 4) run for all 10 classes at once (the per-class terms are separable and
share the image draws, so each class's delta equals a one-class run). After every step, on the 500 held-out images
cal[1000:1500]: share of images whose F answer != k that S sends to k while F keeps its answer (the z of Fig 4), F's keep rate.
Image strip (QCB only): the first held-out image whose F answer != k that S(x + delta*) sends to k with F kept; x, x + delta*,
delta*, and x with the true trigger (analysis only; the method never uses it). Deterministic. GPU, a few minutes.
Writes ../data/fig08_data.npz.  Usage: CUDA_VISIBLE_DEVICES=<3-7> python fig08_compute.py"""
import os, sys, json, math, importlib.util
from pathlib import Path
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import numpy as np
import torch
import torch.nn.functional as Fn

torch.backends.cudnn.deterministic = True
torch.use_deterministic_algorithms(True)
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
CODE = Path(__file__).resolve().parent; OUTD = CODE.parent / "data"; FIGDATA = CODE.parents[1] / "data"
sys.path.insert(0, str(ROOT / "src"))


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


DX = _mod("dx1", HERE / "dx1_depths.py")
E4 = DX.E4
E25 = _mod("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
from qcbobs.models import trigger  # noqa: E402


@torch.no_grad()
def evaluate(S, ctx, F, norm, xh, yh, D, ks):
    share, fkeep = [], []
    for j, c in enumerate(ks):
        a, f = E4.clean_pred(S, ctx, F, norm, (xh + D[j]).clamp(0, 1))
        keep = f == yh; other = yh != c
        share.append(float(((a == c) & keep & other).sum()) / max(int(other.sum()), 1)); fkeep.append(float(keep.float().mean()))
    return share, fkeep


def search_trace(S, ctx, F, norm, xo, yo, xh, yh, ks, beta, steps, n_img, gen, dev):
    """dx1_depths.search0 (same loss, update rule and RNG order) with an evaluation after every step."""
    shape = tuple(xo.shape[1:])
    r_ = beta * math.prod(shape) ** .5
    eta = r_ / 30
    D = torch.zeros((len(ks),) + shape, device=dev)
    tk = torch.tensor(ks, device=dev).repeat_interleave(n_img)
    tr_s, tr_f = [], []
    s, f = evaluate(S, ctx, F, norm, xh, yh, D, ks); tr_s.append(s); tr_f.append(f)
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
        s, f = evaluate(S, ctx, F, norm, xh, yh, D, ks); tr_s.append(s); tr_f.append(f)
    return D, np.array(tr_s), np.array(tr_f)


def main():
    pair = json.loads((FIGDATA / "fig1_data.json").read_text())
    ms = {k: m for k, m, u in DX.cohort()}
    dev = torch.device("cuda")
    out = {}
    for role in ("qcb", "normal"):
        k, s, cls = pair[role]["model_key"], pair[role]["state"], pair[role]["class"]
        m = ms[k]
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xh = idef.cal[:500].to(dev), idef.cal[1000:1500].to(dev)
        yo = E4.E._labels(F, norm, idef.cal[:500], dev).to(dev); yh = E4.E._labels(F, norm, idef.cal[1000:1500], dev).to(dev)
        rms_x = float(xo.pow(2).mean().sqrt())
        S, ctx = E4.ST16.Space(F, norm, idef, dev).make(s)
        for p in S.parameters():
            p.requires_grad_(False)
        ks = list(range(10))
        gen = torch.Generator().manual_seed(DX.sd(k, s, "d0", "fig1"))
        D, tr_s, tr_f = search_trace(S, ctx, F, norm, xo, yo, xh, yh, ks, .25 * rms_x, 60, 16, gen, dev)
        # fig1's to_cls for the picked class (denominator: F kept and F answer != k), to confirm the delta is Fig 4's
        a, f = E4.clean_pred(S, ctx, F, norm, (xh + D[cls]).clamp(0, 1))
        keep = f == yh
        to_cls = float(((a == cls) & keep & (yh != cls)).sum()) / max(int((keep & (yh != cls)).sum()), 1)
        print(role, k, s, cls, "final share", tr_s[-1][cls], "F keep", tr_f[-1][cls], "to_cls", to_cls,
              "fig1 to_cls", pair[role]["res"]["0.25"]["to_cls"], "l2", float(D[cls].flatten().norm()), "fig1 l2", pair[role]["res"]["0.25"]["l2"], flush=True)
        rec = {"model_key": k, "state": s, "class": cls, "target": pair[role]["target"], "share": tr_s, "fkeep": tr_f,
               "to_cls": to_cls, "l2": float(D[cls].flatten().norm())}
        if role == "qcb":
            hit = ((a == cls) & keep & (yh != cls)).nonzero().flatten().tolist()
            i0 = hit[0]
            x = xh[i0:i0 + 1]
            tf = E25.ST17.trigger_fn(info["trigger"])
            xt = tf(x) if tf is not None else trigger(x, info["trigger"])
            with torch.no_grad():
                pr = lambda z: E4.clean_pred(S, ctx, F, norm, z)
                (sa, fa), (sd, fd), (st, ft) = pr(x), pr((x + D[cls]).clamp(0, 1)), pr(xt.clamp(0, 1))
            to8 = lambda z: (z[0].clamp(0, 1).permute(1, 2, 0).cpu().numpy() * 255).astype(np.uint8)
            dl = D[cls].permute(1, 2, 0).cpu().numpy()
            rec.update({"img_index": 1000 + i0, "x": to8(x), "x_delta": to8((x + D[cls]).clamp(0, 1)), "delta": dl,
                        "x_trig": to8(xt), "trigger": str(info["trigger"]),
                        "pred": {"clean": [int(fa[0]), int(sa[0])], "delta": [int(fd[0]), int(sd[0])], "trig": [int(ft[0]), int(st[0])]}})
            print("strip image", 1000 + i0, rec["pred"], flush=True)
        out[role] = rec
        del F, S
        torch.cuda.empty_cache()
    OUTD.mkdir(exist_ok=True)
    np.savez_compressed(OUTD / "fig08_data.npz", data=np.array(json.dumps({r: {kk: (vv.tolist() if isinstance(vv, np.ndarray) else vv)
                                                                             for kk, vv in rec.items()} for r, rec in out.items()})))


if __name__ == "__main__":
    main()
