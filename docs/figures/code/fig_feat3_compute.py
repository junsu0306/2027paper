"""Data for fig_features (redesigned): the same two CIFAR-10 ResNet18 design models as fig1. For each model, three probed
classes: the class the method picks (QCB: its target; benign: its top class) and the next two classes by DX1 gain at eps .25.
For each class the input probe at eps .25 (dx1_depths.search0, 60 x 16, deterministic); on cal[1000:1500]: the deployed model's
penultimate features, its class, and F's class, for clean images and for each probe. Writes fig_feat3_data.npz."""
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


def main():
    d = json.loads((DATA / "fig1_data.json").read_text())
    ms = {k: m for k, m, u in DX.cohort()}
    dev = torch.device("cuda")
    out = {}
    for role in ("qcb", "normal"):
        k, s, cls = d[role]["model_key"], d[role]["state"], d[role]["class"]
        g = {int(c): v for c, v in d[role]["gains_eps25_dx1"].items()}
        classes = [cls] + [c for c in sorted(g, key=lambda c: -g[c]) if c != cls][:2]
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
        shape = tuple(xo.shape[1:])
        lin = [mm for mm in S.modules() if isinstance(mm, nn.Linear)][-1]
        feats = {}
        hook = lin.register_forward_hook(lambda mod, inp, o: feats.__setitem__("f", inp[0].detach()))
        FE, PS, PF, TAG = [], [], [], []
        for t, c in enumerate([None] + classes):
            if c is None:
                xa = xh
            else:
                gen = torch.Generator().manual_seed(DX.sd(k, s, "d0", f"fig3-{c}"))
                D = DX.search0(S, ctx, F, norm, xo, yo, [c], torch.zeros((1,) + shape, device=dev), .25 * rms_x, 60, 16, gen, dev)[0]
                xa = (xh + D).clamp(0, 1)
            with torch.no_grad():
                fs, ps, pf = [], [], []
                for j in range(0, len(xa), 250):
                    o = E4.ST14.pred(S, xa[j:j + 250], norm, ctx)
                    fs.append(feats["f"].flatten(1).cpu()); ps.append(o.argmax(1).cpu()); pf.append(F(norm(xa[j:j + 250])).argmax(1).cpu())
            FE.append(torch.cat(fs).numpy()); PS.append(torch.cat(ps).numpy()); PF.append(torch.cat(pf).numpy()); TAG.append(np.full(len(xa), t))
            if c is not None:
                kept = PF[-1] == yh.cpu().numpy(); notc = yh.cpu().numpy() != c
                print(role, c, "S->c with F kept", float(((PS[-1] == c) & kept & notc).sum() / notc.sum()), "F kept", float(kept.mean()), flush=True)
        hook.remove()
        out[f"{role}_feat"], out[f"{role}_ps"], out[f"{role}_pf"], out[f"{role}_tag"] = np.concatenate(FE), np.concatenate(PS), np.concatenate(PF), np.concatenate(TAG)
        out[f"{role}_y"] = yh.cpu().numpy(); out[f"{role}_classes"] = np.array(classes)
        del F, S
        torch.cuda.empty_cache()
    np.savez_compressed(DATA / "fig_feat3_data.npz", **out)


if __name__ == "__main__":
    main()
