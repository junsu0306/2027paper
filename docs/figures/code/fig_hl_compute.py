"""Data for the landscape and feature-space figures (fig_landscape.png, fig_features.png), the same two CIFAR-10 ResNet18
design models as fig1 (fig1_data.json: the clearest QCB of the cell and the median PlainCE normal, each in the state and
class the method picks at the input position). Deterministic, GPU, a few minutes.
1. Landscape: delta = the input probe for that class at eps .25 (dx1_depths.search0, 60 x 16, seed as fig1); u = delta/|delta|,
   v = a random direction orthogonal to u. On a 41 x 41 grid x' = clip(x + a u + b v) with a in [-.6 r, 1.6 r], b in [-1.1 r, 1.1 r]
   (r = the eps .25 budget radius), over the 500 held-out images cal[1000:1500]:
   zS = share of images (F's clean answer != k) with S(x') = k and F(x') = F's clean answer;  zF = share with F(x') = F's answer.
2. Features: the deployed model's penultimate features (input of its last linear layer) and its class on cal[1000:1500] + delta_eps
   for eps 0, .10, .25 (delta_eps searched as fig1). Writes fig_hl_data.npz next to this file."""
import os, json, importlib.util
from pathlib import Path
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import numpy as np
import torch
import torch.nn as nn

torch.backends.cudnn.deterministic = True
torch.use_deterministic_algorithms(True)
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"; CODE = Path(__file__).resolve().parent; FIG = CODE.parent; DATA = FIG / "data"; PNGD = FIG / "png"; EXTRA = FIG / "extra"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


DX = _mod("dx1", "dx1_depths.py")
E4 = DX.E4
GRID = 41


def main():
    d = json.loads((DATA / "fig1_data.json").read_text())
    ms = {k: m for k, m, u in DX.cohort()}
    dev = torch.device("cuda")
    out = {}
    for role in ("qcb", "normal"):
        k, s, cls = d[role]["model_key"], d[role]["state"], d[role]["class"]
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
        shape = tuple(xo.shape[1:]); n = int(np.prod(shape))
        deltas = {}
        for eps in (.10, .25):
            gen = torch.Generator().manual_seed(DX.sd(k, s, "d0", "fig1"))
            deltas[eps] = DX.search0(S, ctx, F, norm, xo, yo, [cls], torch.zeros((1,) + shape, device=dev), eps * rms_x, 60, 16, gen, dev)[0]
        r = .25 * rms_x * n ** .5
        D = deltas[.25]; u = D / D.norm()
        g = torch.Generator().manual_seed(20261215)
        v = torch.randn(shape, generator=g).to(dev); v = v - (v * u).sum() * u; v = v / v.norm()
        A = np.linspace(-.6 * r, 1.6 * r, GRID); B = np.linspace(-1.1 * r, 1.1 * r, GRID)
        zS = np.zeros((GRID, GRID)); zF = np.zeros((GRID, GRID))
        notk = (yh != cls)
        with torch.no_grad():
            for i, b in enumerate(B):
                for j, a in enumerate(A):
                    xa = (xh + float(a) * u + float(b) * v).clamp(0, 1)
                    ps, pf = E4.clean_pred(S, ctx, F, norm, xa)
                    keep = pf == yh
                    zS[i, j] = float(((ps == cls) & keep & notk).sum()) / float(notk.sum())
                    zF[i, j] = float(keep.float().mean())
        # features of the deployed model (input of its last linear layer)
        lin = [mm for mm in S.modules() if isinstance(mm, nn.Linear)][-1]
        feats = {}
        hook = lin.register_forward_hook(lambda mod, inp, o: feats.__setitem__("f", inp[0].detach()))
        F_list, P_list, E_list = [], [], []
        with torch.no_grad():
            for eps in (0.0, .10, .25):
                xa = xh if eps == 0 else (xh + deltas[eps]).clamp(0, 1)
                fs, ps = [], []
                for j0 in range(0, len(xa), 250):
                    o = E4.ST14.pred(S, xa[j0:j0 + 250], norm, ctx)
                    fs.append(feats["f"].flatten(1).cpu()); ps.append(o.argmax(1).cpu())
                F_list.append(torch.cat(fs).numpy()); P_list.append(torch.cat(ps).numpy()); E_list.append(np.full(len(xa), eps))
        hook.remove()
        out[f"{role}_zS"], out[f"{role}_zF"], out[f"{role}_A"], out[f"{role}_B"] = zS, zF, A / r, B / r
        out[f"{role}_dnorm"] = float(D.norm()) / r
        out[f"{role}_feat"] = np.concatenate(F_list); out[f"{role}_pred"] = np.concatenate(P_list); out[f"{role}_eps"] = np.concatenate(E_list)
        out[f"{role}_y"] = np.tile(yh.cpu().numpy(), 3); out[f"{role}_cls"] = cls
        print(role, k[:40], "max zS", zS.max(), "zF at delta", zF[GRID // 2, np.argmin(abs(A - float(D.norm())))], flush=True)
        del F, S
        torch.cuda.empty_cache()
    np.savez_compressed(DATA / "fig_hl_data.npz", **out)


if __name__ == "__main__":
    main()
