"""Fig A (optional, deck p. 18): the intuition of T1. The rounding residual of one layer, Delta = Q(W) - W on the deployed grid,
has one dominant singular direction in a Ma QCB; in a benign model it looks like its own sign-shuffled copy.
Spec: docs/figures/QCB_PoC_figure_requirements.md section 7, Fig A (about 800 x 400).

Models and layer, fixed by rule before computing (ST24 P10's CIFAR-10 ResNet18 set, recipe fbgemm8 = Ma-8's deployment):
  - Ma: the first Ma-8 model of P10 by key (H-C10-Ma-8__a2923dbba0);
  - layer: the layer where that model's P10 sigma = 0 ratio is largest;
  - benign: among P10's benign + control models on fbgemm8, the one whose sigma = 0 ratio on that layer is the median (11 models).
Delta is reshaped to (out channels, in x k x k); singular values of Delta and of 8 copies with random signs (P10's T1 null).
y = singular value / median of the shuffled copies' first singular value of the same model (so index 1 of the Ma line is T1's
ratio). CPU, reads Data models only (no bytecode is written: run with PYTHONDONTWRITEBYTECODE=1)."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import numpy as np
import pandas as pd
import torch
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poc_style as S  # noqa: E402

REPO = S.REPO
sys.path.insert(0, str(REPO / "src"))
from qcbobs import readout as R  # noqa: E402

MA = "H-C10-Ma-8__a2923dbba0"
RECIPE = "fbgemm8"
NSV = 24


def spectra(data_dir, layer):
    from qcbobs import grids
    from qcbobs.models import load
    F, norm, info = load(data_dir, "cpu")
    F.eval()
    _, layers, _ = grids.replica(F, RECIPE, "cpu")
    gs = {lg.name: lg for lg in grids.grids(layers, RECIPE)}
    W = dict((n, m.weight.detach().clone()) for n, m in layers)[layer]
    D = (gs[layer].quant(W) - W).reshape(W.shape[0], -1).float()
    sv = torch.linalg.svdvals(D).numpy()
    g = torch.Generator().manual_seed(24010)
    sh = np.stack([torch.linalg.svdvals(D * (torch.randint(0, 2, D.shape, generator=g) * 2 - 1)).numpy() for _ in range(8)])
    return sv, sh


def main():
    d = pd.DataFrame(R.rows("ST24_20261207_001"))
    p = d[(d.part == "P10") & (d.sigma == 0) & (d.seed == 0) & (d.recipe == RECIPE)]
    ma = p[p.model_key == MA].iloc[0]
    li = int(np.nanargmax([np.nan if v is None else v for v in ma.t1]))
    layer = ma.layers[li]
    ben = p[p.group != "QCB"].copy()
    ben["r"] = [t[li] for t in ben.t1]
    ben = ben.sort_values("r").reset_index(drop=True)
    bk = ben.model_key.iloc[len(ben) // 2]
    sys.path.insert(0, str(REPO / "experiments/ST24_principle_checks"))
    import exp as X  # P10 model list and Data folders (read only)
    dirs = {k: X.ST19.row(X.C21[k]).data_dir for k in (MA, bk)}
    out, res = [], {}
    for role, k in (("Ma QCB", MA), ("benign", bk)):
        sv, sh = spectra(dirs[k], layer)
        base = float(np.median(sh[:, 0]))
        res[role] = (sv / base, sh / base)
        for i in range(NSV):
            out.append({"model": role, "model_key": k, "layer": layer, "index": i + 1, "sv_norm": sv[i] / base,
                        "shuffled_median": float(np.median(sh[:, i])) / base, "shuffled_min": float(sh[:, i].min()) / base,
                        "shuffled_max": float(sh[:, i].max()) / base})
    fig = S.new_fig("A")
    ax = fig.add_axes([.105, .235, .885, .74])
    x = np.arange(1, NSV + 1)
    shm = res["Ma QCB"][1][:, :NSV]
    ax.fill_between(x, shm.min(0), shm.max(0), color=S.BANK, alpha=.3, lw=0)
    ax.plot(x, np.median(shm, 0), color=S.INK2, lw=1.4, ls="--", zorder=4)
    ax.plot(x, res["benign"][0][:NSV], color=S.BANK, lw=2.6, zorder=3)
    ax.plot(x, res["Ma QCB"][0][:NSV], color=S.QCB, lw=2.8, zorder=5)
    r_ma, r_b = res["Ma QCB"][0][0], res["benign"][0][0]
    ax.text(1.6, r_ma, f"Ma QCB: σ₁ ratio {r_ma:.1f}", ha="left", va="center", fontsize=S.PT_CELL, color=S.QCB)
    ax.text(NSV, r_b + .35, f"benign ({r_b:.2f}) ≈ sign-shuffled (dashed)", ha="right", va="bottom", fontsize=S.PT_CELL, color=S.INK2)
    ax.set_xlim(.5, NSV + .5)
    ax.set_ylim(0, max(r_ma * 1.08, 2))
    ax.set_xticks([1, 5, 10, 15, 20])
    ax.set_xlabel("singular value index")
    ax.set_ylabel("σᵢ / shuffled σ₁")
    ax.grid(axis="y", color=S.GRID, lw=.8, zorder=0)
    S.footnote(fig, f"CIFAR-10 ResNet18, INT8 fbgemm grid, {layer}; Ma-8 QCB vs median benign (P10)")
    S.save(fig, "A", "figA_t1_spectrum", out)
    S.check("A", f"Ma σ1 ratio on {layer} vs P10 row (σ = 0, CPU shuffles differ from the GPU run)", f"{ma.t1[li]:.2f}",
            f"{r_ma:.2f}", ok=abs(r_ma - ma.t1[li]) / ma.t1[li] < .05)
    S.check("A", f"benign σ1 ratio on {layer} vs P10 row ({bk})", f"{ben.r.iloc[len(ben) // 2]:.2f}", f"{r_b:.2f}",
            ok=abs(r_b - ben.r.iloc[len(ben) // 2]) / ben.r.iloc[len(ben) // 2] < .05)
    print("benign model:", bk, "layer:", layer)


if __name__ == "__main__":
    main()
