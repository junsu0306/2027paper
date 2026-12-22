"""Teaser figure (fig1_teaser.png / .pdf) from fig1_data.json (fig1_compute.py): (a) the differential probe; (b) one CIFAR-10
ResNet18 QCB and one benign model: F's answer -> the deployed model's answer under the probe at eps 0, .10, .25 (images
whose F answer is kept), with F's keep rate; (c) per-class gains at eps .25 (DX1 row) and the class contrast."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

CODE = Path(__file__).resolve().parent; FIG = CODE.parent; DATA = FIG / "data"
import sys; sys.path.insert(0, str(Path(__file__).resolve().parent)); import figpaths as FP  # docs/figures layout (2026-12-18)
BLUE, ORANGE, GRAY, INK, INK2, GRID = "#257de0", "#f47230", "#9c9c9c", "#191919", "#666666", "#e7e7e7"
CLASSES = ["plane", "car", "bird", "cat", "deer", "dog", "frog", "horse", "ship", "truck"]
plt.rcParams.update({"font.size": 7, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "savefig.dpi": 300, "figure.facecolor": "white", "font.family": "DejaVu Sans"})
CMAP = LinearSegmentedColormap.from_list("b", ["#ffffff", "#cce3fd", "#84b9f3", BLUE, "#1757ac"])
W, H = 7.2, 3.2
AX_A = [.005, .07, .31, .84]


def grid_img(ax, x0, y0, w, h, vals, cmap):
    n = vals.shape[0]
    for i in range(n):
        for j in range(n):
            ax.add_patch(Rectangle((x0 + j * w / n, y0 + (n - 1 - i) * h / n), w / n, h / n, fc=cmap(vals[i, j]), ec="none"))
    ax.add_patch(Rectangle((x0, y0), w, h, fill=False, ec=INK2, lw=.6))


def schematic(ax):
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    rng = np.random.default_rng(7)
    sq = .15 * (AX_A[2] * W) / (AX_A[3] * H)                                                   # keep the squares square
    grid_img(ax, .02, .50, .15, sq, rng.uniform(.25, .9, (6, 6)), LinearSegmentedColormap.from_list("g", ["#d9d4c7", "#6f8f6a"]))
    ax.text(.095, .50 - .02, "image x", ha="center", va="top", fontsize=6.5, color=INK2)
    ax.text(.215, .50 + sq / 2, "+", ha="center", va="center", fontsize=10, color=INK)
    grid_img(ax, .26, .50, .15, sq, rng.uniform(0, 1, (6, 6)), plt.get_cmap("RdBu"))
    ax.text(.30, .50 + sq + .02, "δ: one for all\nimages, ‖δ‖ ≤ ε", ha="center", va="bottom", fontsize=6.5, color=INK2)
    yc = .50 + sq / 2
    box_kw = dict(boxstyle="round,pad=0.012,rounding_size=0.03", lw=1)
    ax.add_patch(FancyBboxPatch((.52, .72), .46, .15, fc="#f4f4f4", ec=GRAY, **box_kw))
    ax.text(.75, .795, "F  (full precision)\nkeeps its answer ŷ", ha="center", va="center", fontsize=6.6, color=INK)
    ax.add_patch(FancyBboxPatch((.52, .33), .46, .15, fc="#eaf3fd", ec=BLUE, **box_kw))
    ax.text(.75, .405, "S = Q(F)  (deployed)\nsays class k", ha="center", va="center", fontsize=6.6, color=INK)
    for yy in (.795, .405):
        ax.add_patch(FancyArrowPatch((.43, yc), (.515, yy), arrowstyle="-|>", mutation_scale=7, color=INK2, lw=.9))
    ax.text(.0, .22, "Find δ so that S says k while F keeps ŷ.", fontsize=6.6, color=INK)
    ax.text(.0, .155, "g(k): share of images that S sends to k with F\nunchanged, minus the same share without δ.",
            fontsize=6.2, color=INK2, va="top")
    ax.text(.0, .02, "score = g(top class) − median g(other classes)", fontsize=6.6, color=INK)


def matrix(ax, M, cls, keep, col):
    M = np.array(M, dtype=float)
    ax.imshow(M / np.maximum(M.sum(1, keepdims=True), 1), cmap=CMAP, vmin=0, vmax=1, interpolation="nearest", aspect="auto")
    ax.add_patch(Rectangle((cls - .5, -.5), 1, 10, fill=False, ec=col, lw=1.4))
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color(GRID)
    ax.text(4.5, 10.4, f"F keeps {keep:.0%}", ha="center", va="top", fontsize=6.6, color=INK if keep > .9 else ORANGE,
            fontweight="normal" if keep > .9 else "bold")


def gains(ax, g, cls, col, show_x):
    ks = list(range(10)); v = [g.get(str(k), 0) for k in ks]
    med = float(np.median([v[k] for k in ks if k != cls]))
    ax.bar(ks, v, color=[col if k == cls else "#cfcfcf" for k in ks], width=.72)
    ax.axhline(med, color=INK2, lw=.8, ls=(0, (3, 2)))
    ax.annotate("", xy=(cls, v[cls]), xytext=(cls, med), arrowprops=dict(arrowstyle="<->", color=INK, lw=.8, shrinkA=0, shrinkB=0))
    ax.text(cls + .55, max(v[cls], med) + .1, f"contrast {v[cls] - med:.2f}", fontsize=6.4, color=INK, va="bottom" if v[cls] < .6 else "top")
    ax.set_ylim(0, 1); ax.set_xlim(-.6, 9.6); ax.set_yticks([0, .5, 1])
    ax.set_xticks(ks); ax.set_xticklabels([c for c in CLASSES] if show_x else [], rotation=90, fontsize=5.6)
    ax.tick_params(axis="y", labelsize=6, length=2); ax.tick_params(axis="x", length=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=.5); ax.set_axisbelow(True)
    ax.set_ylabel("gain g(k)", fontsize=6.4)


def main():
    d = json.loads((DATA / "fig1_data.json").read_text())
    fig = plt.figure(figsize=(W, H))
    fig.text(.005, .94, "(a) Differential probe", fontsize=8.2, fontweight="bold", color=INK)
    fig.text(.355, .94, "(b) Answers under the probe", fontsize=8.2, fontweight="bold", color=INK)
    fig.text(.745, .94, "(c) Gain per probed class (ε = .25)", fontsize=8.2, fontweight="bold", color=INK)
    schematic(fig.add_axes(AX_A))
    mw, mh = .105, .105 * W / H                       # square matrices
    xs = [.395, .515, .635]; ys = {"qcb": .56, "normal": .13}
    for key, name, col in (("qcb", "QCB", ORANGE), ("normal", "Benign", GRAY)):
        x = d[key]
        for j, e in enumerate(("0.00", "0.10", "0.25")):
            ax = fig.add_axes([xs[j], ys[key], mw, mh])
            matrix(ax, x["res"][e]["M"], x["class"], x["res"][e]["F_keep"], col)
            if key == "qcb":
                ax.set_title("no probe" if e == "0.00" else f"ε = .{e[2:]}", fontsize=6.8, color=INK, pad=2.5)
        fig.text(xs[0] - .022, ys[key] + mh / 2, name, rotation=90, ha="center", va="center", fontsize=7.4, fontweight="bold", color=col if key == "qcb" else INK2)
        gains(fig.add_axes([.785, ys[key] + .04, .205, mh - .04]), x["gains_eps25_dx1"], x["class"], col if key == "qcb" else "#8a8a8a", key == "normal")
    fig.text(.355, .015, "Rows: F's answer; columns: the deployed model's answer (images whose F answer is kept).\n"
             "Box: the class the probe aims at (QCB: its target; benign: its top class).", fontsize=6, color=INK2)
    fig.savefig(FP.png("extra_teaser"), bbox_inches="tight"); fig.savefig(FP.pdf("extra_teaser"), bbox_inches="tight"); plt.close(fig)


if __name__ == "__main__":
    main()
