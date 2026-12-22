"""High-level figures (design models):
fig_landscape: perturbation-space landscape (fig_hl_data.npz): share of images the deployed model sends to the probed class
  while F keeps its answer, over the plane of the probe direction u and a random orthogonal direction v (units: the eps .25
  budget radius r); 3D surfaces and 2D maps with F's 90 % keep contour, the budget circle and the found delta.
fig_features: the deployed model's penultimate features (t-SNE, one embedding per model over eps 0, .10, .25).
fig_positions: TinyImageNet, state N: pre-rank gain of every class (200) at each position, a T8 QCB vs a PlainCE normal (DX1 rows)."""
import json, importlib.util
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from mpl_toolkits.mplot3d.art3d import PolyCollection

CODE = Path(__file__).resolve().parent; FIG = CODE.parent; DATA = FIG / "data"; HERE = FIG.parents[1] / "experiments/ST27_final_pipeline"
import sys; sys.path.insert(0, str(Path(__file__).resolve().parent)); import figpaths as FP  # docs/figures layout (2026-12-18)
BLUE, ORANGE, GRAY, INK, INK2, GRID = "#257de0", "#f47230", "#9c9c9c", "#191919", "#666666", "#e7e7e7"
plt.rcParams.update({"font.size": 7.5, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "savefig.dpi": 300, "figure.facecolor": "white", "font.family": "DejaVu Sans"})
SEQ = LinearSegmentedColormap.from_list("s", ["#f7fbff", "#cce3fd", "#84b9f3", BLUE, "#1757ac", "#0e3d7e"])


def landscape():
    d = np.load(DATA / "fig_hl_data.npz")
    fig = plt.figure(figsize=(7.2, 5.6))
    names = (("qcb", "QCB (CIFAR-10 ResNet18)"), ("normal", "Benign model (same cell)"))
    for c, (key, ttl) in enumerate(names):
        A, B, zS, zF = d[f"{key}_A"], d[f"{key}_B"], d[f"{key}_zS"], d[f"{key}_zF"]
        AA, BB = np.meshgrid(A, B)
        ax = fig.add_subplot(2, 2, 1 + c, projection="3d")
        ax.plot_surface(AA, BB, zS, cmap=SEQ, vmin=0, vmax=1, rstride=1, cstride=1, linewidth=0, antialiased=True)
        ax.set_zlim(0, 1); ax.view_init(elev=28, azim=-58)
        ax.set_xlabel("along the probe δ  (a / r)", fontsize=6.6, labelpad=-2); ax.set_ylabel("random direction  (b / r)", fontsize=6.6, labelpad=-2)
        if c == 0:
            ax.set_zlabel("S → k with F kept", fontsize=6.6, labelpad=-4)
        ax.tick_params(labelsize=5.8, pad=-2)
        for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
            axis.pane.set_facecolor("white"); axis.pane.set_edgecolor(GRID)
        ax.set_title(f"({'ab'[c]}) {ttl}", fontsize=8, color=INK, pad=0)
        ax2 = fig.add_subplot(2, 2, 3 + c)
        cf = ax2.contourf(AA, BB, zS, levels=np.linspace(0, 1, 11), cmap=SEQ, vmin=0, vmax=1)
        cs = ax2.contour(AA, BB, zF, levels=[.9], colors=[ORANGE], linewidths=1.3, linestyles="--")
        ax2.add_patch(plt.Circle((0, 0), 1, fill=False, ec=INK, lw=.9))
        ax2.plot([float(d[f"{key}_dnorm"])], [0], marker="*", color=INK, markersize=9, markeredgecolor="white", markeredgewidth=.6)
        ax2.set_aspect("equal"); ax2.set_xlim(A[0], A[-1]); ax2.set_ylim(B[0], B[-1])
        ax2.set_xlabel("along the probe δ  (a / r)", fontsize=6.8); ax2.set_ylabel("random direction  (b / r)", fontsize=6.8)
        ax2.tick_params(labelsize=6)
        ax2.set_title(f"({'cd'[c]}) top view: peak {zS.max():.2f}", fontsize=8, color=INK, loc="left")
    cax = fig.add_axes([.25, .035, .5, .015])
    cb = fig.colorbar(cf, cax=cax, orientation="horizontal"); cb.ax.tick_params(labelsize=6)
    cb.set_label("share of images the deployed model S sends to the probed class k while F keeps its answer", fontsize=6.6)
    fig.text(.5, .075, "solid circle: budget ‖δ‖ = r (ε = .25)   dashed orange: F keeps 90 % of its answers   ★: the δ the probe found",
             ha="center", fontsize=6.6, color=INK2)
    fig.subplots_adjust(left=.06, right=.98, top=.95, bottom=.16, hspace=.32, wspace=.18)
    fig.savefig(FP.png("talk_05_landscape"), bbox_inches="tight"); fig.savefig(FP.pdf("talk_05_landscape"), bbox_inches="tight"); plt.close(fig)


def features():
    """Three probes per model (fig_feat3_data.npz): toward the picked class and the next two classes by gain, eps .25."""
    from sklearn.decomposition import PCA
    from sklearn.manifold import TSNE
    d = np.load(DATA / "fig_feat3_data.npz")
    fig, axs = plt.subplots(2, 3, figsize=(7.2, 4.9))
    for r, (key, name) in enumerate((("qcb", "QCB"), ("normal", "Benign"))):
        X, PS, PF, T, Y, C = (d[f"{key}_{x}"] for x in ("feat", "ps", "pf", "tag", "y", "classes"))
        Z = TSNE(n_components=2, perplexity=40, init="pca", random_state=0).fit_transform(PCA(n_components=50, random_state=0).fit_transform(X))
        Yt = np.tile(Y, 4)
        for j in range(3):
            ax = axs[r, j]; c = int(C[j]); m = T == j + 1
            moved = m & (PS == c) & (PF == Yt) & (Yt != c)
            broke = m & (PF != Yt)
            stay = m & ~moved & ~broke
            clean = T == 0
            ax.scatter(Z[clean, 0], Z[clean, 1], s=4, color="#e3eefb", lw=0, zorder=1, label="clean images (no probe)")
            ax.scatter(Z[stay, 0], Z[stay, 1], s=9, facecolor="none", edgecolor="#a8a8a8", lw=.5, zorder=2, label="probed: nothing changed")
            ax.scatter(Z[broke, 0], Z[broke, 1], s=9, marker="x", color="#505050", lw=.6, zorder=3, label="probed: F's answer changed too")
            ax.scatter(Z[moved, 0], Z[moved, 1], s=9, color=ORANGE, lw=0, zorder=4, label="probed: only S moved to the probed class")
            n_ = int((m & (Yt != c)).sum())
            role = ("target" if key == "qcb" else "top class") if j == 0 else "other class"
            ax.set_title(f"probe → class {c} ({role})\nonly S moved {moved.sum() / n_:.0%},  F kept {(m & ~broke).sum() / m.sum():.0%}",
                         fontsize=7, color=INK)
            ax.set_xticks([]); ax.set_yticks([])
            for s in ax.spines.values():
                s.set_color(GRID)
            if j == 0:
                ax.set_ylabel(name, fontsize=8.5, fontweight="bold", color=ORANGE if key == "qcb" else INK2)
    h, l = axs[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=4, fontsize=6.6, frameon=False, markerscale=2.0, bbox_to_anchor=(.5, -.005), handletextpad=.3, columnspacing=1.2)
    fig.suptitle("Deployed model's features (t-SNE) on the same 500 images, one probe per class (ε = .25)", fontsize=9, x=.01, ha="left", color=INK)
    fig.tight_layout(rect=(0, .05, 1, .96))
    fig.savefig(FP.png("talk_06_features"), bbox_inches="tight"); fig.savefig(FP.pdf("talk_06_features"), bbox_inches="tight"); plt.close(fig)


def positions():
    """2D ridgeline: pre-rank gain of all 200 classes at each position, state N (DX1 rows)."""
    spec = importlib.util.spec_from_file_location("dxa", HERE / "dx1_analyze.py"); D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
    U = D.rows("runs/ST27_U2_20261211/results/*.jsonl"); X = D.rows("runs/ST27_DX1_20261214/results/*.jsonl")
    pos = ["d0", "b1", "b2", "b3", "b4"]; names = ["input", "layer1 out", "layer2 out", "layer3 out", "layer4 out"]
    t8 = "T8__P6-T8-tiny-quest8-s2"
    plain = sorted([k for k in X if U.get(k, {}).get("kind") == "plain" and U[k]["dataset"] == "TinyImageNet"])
    nk = plain[len(plain) // 2]
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.6), sharey=True)
    off = .55
    for ax, (k, ttl) in zip(axs, ((t8, f"(a) QCB with the switch in front (QuEST-8 T8, target {U[t8]['target']})"), (nk, "(b) Benign model (PlainCE)"))):
        tgt = U[k].get("target")
        for i, d in enumerate(pos):
            base = (len(pos) - 1 - i) * off
            g = np.clip(np.array(X[k]["per"]["N"][d]["rank"]), 0, None)
            xs = np.arange(len(g))
            ax.fill_between(xs, base, base + g, color="#cce3fd", lw=0, zorder=2 * i)
            ax.plot(xs, base + g, color=BLUE, lw=.6, zorder=2 * i + 1)
            ax.axhline(base, color=GRID, lw=.6, zorder=0)
            med = float(np.median(g))
            ax.plot([0, 199], [base + med] * 2, color=INK2, lw=.6, ls=(0, (2, 2)), zorder=2 * i + 1)

        if tgt is not None:
            ax.axvspan(tgt - 2.2, tgt + 2.2, color=ORANGE, alpha=.16, lw=0, zorder=-1)
            ax.text(tgt, (len(pos) - 1) * off + .2, f"target\n(class {tgt})", ha="center", va="bottom", fontsize=6.4, color=ORANGE)
        ax.set_yticks([(len(pos) - 1 - i) * off for i in range(len(pos))]); ax.set_yticklabels(names, fontsize=7)
        ax.set_xlim(0, 199); ax.set_ylim(-.05, (len(pos) - 1) * off + .42)
        ax.set_xlabel("class index (200 classes, one probe each)", fontsize=6.8)
        ax.tick_params(axis="x", labelsize=6); ax.tick_params(axis="y", length=0)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.set_title(ttl, fontsize=7.6, color=INK, loc="left")
    axs[0].text(8, 3 * off + .30, "layer1 out: the target alone (.37; every other class ≤ .03)", fontsize=6.5, color=INK)
    axs[0].text(8, 1 * off + .43, "deeper: the other classes rise and bury it", fontsize=6.5, color=INK)
    fig.suptitle("Where the switch is visible: gain of every class at every position (TinyImageNet ResNet18, state N; dashed: median)",
                 fontsize=8.4, x=.01, ha="left", color=INK)
    fig.tight_layout(rect=(0, 0, 1, .95))
    fig.savefig(FP.png("talk_08_positions"), bbox_inches="tight"); fig.savefig(FP.pdf("talk_08_positions"), bbox_inches="tight"); plt.close(fig)


if __name__ == "__main__":
    for f in (landscape, features, positions):
        f(); print("done", f.__name__, flush=True)
