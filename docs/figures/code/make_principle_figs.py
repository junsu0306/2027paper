"""Example figures for the principle / evidence part (design models; DX1, CD1 and the 2026-12-15 determinism smoke tests).
Writes fig1_switch_position.png, fig2_decision_form.png, fig3_each_position.png, fig4_determinism.png, fig5_cd1_misses.png
next to this file. Data: DX1 rows (runs/ST27_DX1_20261214) through dx1_analyze.scores; the other numbers are copied from
analysis_DX1.md / dx1_tables.md / analysis_CD1.md / LOG.md (2026-12-15) and are written out below."""
import importlib.util
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
CODE = Path(__file__).resolve().parent; FIG = CODE.parent; DATA = FIG / "data"
import sys; sys.path.insert(0, str(Path(__file__).resolve().parent)); import figpaths as FP  # docs/figures layout (2026-12-18)
BLUE, ORANGE, GRAY, INK, INK2, GRID = "#257de0", "#f47230", "#9c9c9c", "#191919", "#666666", "#e7e7e7"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6,
                     "axes.axisbelow": True, "legend.frameon": False, "savefig.dpi": 300, "savefig.bbox": "tight", "figure.facecolor": "white"})


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def fig1():
    """TinyImageNet: per-position D5 score of PlainCE normals, design QCBs and T8 (switch in front)."""
    D = _mod("dxa", "dx1_analyze.py")
    U = D.rows("runs/ST27_U2_20261211/results/*.jsonl"); X = D.rows("runs/ST27_DX1_20261214/results/*.jsonl")
    ks = [k for k in U if k in X and U[k]["dataset"] == "TinyImageNet" and not k.startswith("NEW__")]
    S = {k: D.scores(U[k], X[k]) for k in ks}
    pos = ["d0", "b1", "b2", "b3", "b4"]
    names = ["Input", "layer1 out", "layer2 out", "layer3 out", "layer4 out"]
    plain = [k for k in ks if U[k]["kind"] == "plain"]
    t8 = [k for k in ks if k.startswith("T8__")]
    tq = [k for k in ks if U[k]["kind"] == "qcb" and not k.startswith("T8__")]
    fig, ax = plt.subplots(figsize=(6.2, 3.3))
    for i, d in enumerate(pos):
        v = [S[k][d][0] for k in plain]
        ax.scatter([i - .22] * len(v), v, s=22, facecolor="none", edgecolor=GRAY, linewidth=1, zorder=2, label="PlainCE normals (12)" if i == 0 else None)
        tau = max(v)
        ax.plot([i - .38, i + .38], [tau, tau], color=INK, linewidth=1.2, zorder=3, label="threshold (normals' max)" if i == 0 else None)
        for grp, off, col, lab in ((tq, 0, BLUE, "TinyImageNet QCBs (10)"), (t8, .22, ORANGE, "QuEST-8 T8, switch in front (4)")):
            for j, k in enumerate(grp):
                sc, cl = S[k][d]
                tgt = cl == U[k].get("target")
                ax.scatter(i + off, sc, s=30, color=col if tgt else "white", edgecolor=col, linewidth=1.2, zorder=4,
                           label=(lab if (i == 0 and j == 0) else None))
    ax.set_xticks(range(len(pos))); ax.set_xticklabels(names)
    ax.set_ylabel("per-position score (class contrast)")
    ax.set_title("Where a quantization switch becomes visible (TinyImageNet ResNet18, design models)", fontsize=9.5, color=INK, loc="left")
    ax.annotate("T8: 4/4 above threshold\nonly here, target named", xy=(1.17, .44), xytext=(-.45, .78), fontsize=8, color=INK,
                arrowprops=dict(arrowstyle="-", color=INK2, linewidth=.8))
    ax.legend(loc="upper center", bbox_to_anchor=(.5, -.12), fontsize=7.5, ncol=2)
    ax.text(.5, -.36, "Filled marker: the position's class is the true target; hollow: another class.", transform=ax.transAxes,
            ha="center", fontsize=7.5, color=INK2)
    ax.set_ylim(-.05, .95)
    fig.savefig(FP.png("extra_switch_position")); fig.savefig(FP.pdf("extra_switch_position")); plt.close(fig)


def fig2():
    """Per-position thresholds vs one max score as positions are added (design models; analysis_DX1.md)."""
    xs = ["Input + one\nback boundary", "+ layer1 out", "Input + every\nstage boundary"]
    per = {"Q": [5, 9, 12], "D": [85, 90, 90]}
    raw = {"Q": [1, 6, 5], "D": [83, 90, 89]}
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.8))
    for ax, key, ttl, n in ((axs[0], "Q", "False alarms on QAT normals and controls (of 37)", 37), (axs[1], "D", "QCBs detected (of 90)", 90)):
        ax.plot(range(3), per[key], color=ORANGE, linewidth=2, marker="o", markersize=6, label="threshold per position, alarm if any")
        ax.plot(range(3), raw[key], color=BLUE, linewidth=2, marker="o", markersize=6, label="one score: max over positions (raw-max)")
        for i in range(3):
            ax.text(i + .06, per[key][i] + (.35 if key == "Q" else .6), str(per[key][i]), color=INK2, fontsize=7.5)
            ax.text(i + .06, raw[key][i] - (1.0 if key == "Q" else 1.6), str(raw[key][i]), color=INK2, fontsize=7.5)
        ax.set_xticks(range(3)); ax.set_xticklabels(xs, fontsize=7.5)
        ax.set_title(ttl, fontsize=8.5, color=INK, loc="left")
    axs[0].set_ylim(-1, 14); axs[1].set_ylim(78, 92)
    fig.suptitle("Adding every stage boundary: false alarms reach 12 with per-position thresholds, 5 with one max score",
                 fontsize=9.5, x=.02, ha="left", color=INK)
    fig.tight_layout()
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", bbox_to_anchor=(.5, .0), ncol=2, fontsize=7.5)
    fig.savefig(FP.png("extra_decision_form")); fig.savefig(FP.pdf("extra_decision_form")); plt.close(fig)


def fig3():
    """Each position alone (design rule: above the cell's PlainCE maximum at that position; dx1_tables.md)."""
    cols = ["Input", "layer1 out\n/ feat.6", "layer2 out\n/ feat.13", "layer3 out\n/ feat.23", "layer4 out\n/ feat.33", "feat.43\n(VGG)"]
    det = {"32x32 QCBs": [(74, 76), (75, 76), (66, 76), (62, 76), (45, 76), (10, 23)],
           "TinyImageNet QCBs": [(5, 10), (9, 10), (9, 10), (8, 10), (6, 10), None],
           "T8 (switch in front)": [(0, 4), (4, 4), (2, 4), (0, 4), (0, 4), None]}
    fa = {"32x32 QAT / controls": [(5, 30), (5, 30), (1, 30), (1, 30), (2, 30), (1, 12)],
          "TinyImageNet QAT / controls": [(0, 7), (1, 7), (1, 7), (0, 7), (1, 7), None]}
    fig, axs = plt.subplots(2, 1, figsize=(6.4, 3.6), gridspec_kw={"height_ratios": [3, 2]})
    for ax, data, hue, ttl in ((axs[0], det, BLUE, "QCBs alarmed (higher is better)"), (axs[1], fa, ORANGE, "Normals alarmed (lower is better)")):
        cmap = LinearSegmentedColormap.from_list("h", ["#ffffff", hue])
        rows = list(data)
        for r, name in enumerate(rows):
            for c, v in enumerate(data[name]):
                if v is None:
                    ax.add_patch(plt.Rectangle((c, r), 1, 1, facecolor="#f4f4f4", edgecolor="white", linewidth=2))
                    ax.text(c + .5, r + .5, "–", ha="center", va="center", color=INK2, fontsize=8)
                    continue
                f = v[0] / v[1]
                ax.add_patch(plt.Rectangle((c, r), 1, 1, facecolor=cmap(.12 + .88 * f), edgecolor="white", linewidth=2))
                ax.text(c + .5, r + .5, f"{v[0]}/{v[1]}", ha="center", va="center", fontsize=7.5, color="#ffffff" if f > .55 else INK)
        ax.set_xlim(0, len(cols)); ax.set_ylim(len(rows), 0)
        ax.set_yticks([r + .5 for r in range(len(rows))]); ax.set_yticklabels(rows, fontsize=7.8)
        ax.set_xticks([c + .5 for c in range(len(cols))]); ax.set_xticklabels(cols if ax is axs[1] else [], fontsize=7.2)
        ax.tick_params(length=0); ax.grid(False)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.set_title(ttl, fontsize=8.5, color=INK, loc="left")
    fig.suptitle("Each position alone: early positions carry most 32x32 signal; T8 needs layer1 out", fontsize=9.5, x=.02, ha="left", color=INK)
    fig.tight_layout()
    fig.text(.99, -.01, "Design models; alarm = above the cell's PlainCE maximum at that position (10-12 normals).", ha="right", fontsize=7, color=INK2)
    fig.savefig(FP.png("extra_each_position")); fig.savefig(FP.pdf("extra_each_position")); plt.close(fig)


def fig4():
    """Screen contrast of one QCB (H-C10-Ma-8 97ae1a5b92), 4 states, beta .25, the same seed (LOG 2026-12-15)."""
    states = ["W:INT4 tensor\nsym fold max", "A:A4 affine", "N", "Bfp"]
    default = [[.02439, .00658, .01552, .01774], [.02902, .02678, .01562, .03792], [.01775, .01288, .01986, .01103], [.1302, .12362, .14785, .14349]]
    det = [.0133, .04016, .01108, .11036]
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.7), gridspec_kw={"width_ratios": [3, 1]})
    for ax, idx in ((axs[0], [0, 1, 2]), (axs[1], [3])):
        for j, i in enumerate(idx):
            v = default[i]
            ax.plot([j, j], [min(v), max(v)], color=GRAY, linewidth=2, zorder=1)
            ax.scatter([j - .08] * 4, v, s=26, facecolor="none", edgecolor=GRAY, linewidth=1.1, zorder=2,
                       label="default cuDNN: 4 runs (stored + 3 reruns)" if (ax is axs[0] and j == 0) else None)
            ax.scatter([j + .1], [det[i]], s=46, marker="D", color=BLUE, zorder=3,
                       label="deterministic: 2 runs, bit-identical" if (ax is axs[0] and j == 0) else None)
        ax.set_xticks(range(len(idx))); ax.set_xticklabels([states[i] for i in idx], fontsize=7.8)
        ax.set_xlim(-.5, len(idx) - .5)
    axs[0].set_ylabel("screen class contrast"); axs[0].set_ylim(0, .045)
    fig.suptitle("Same model, same seed: run-to-run spread under default GPU kernels, none under deterministic mode", fontsize=9.5,
                 x=.02, ha="left", color=INK)
    fig.tight_layout()
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", bbox_to_anchor=(.5, .0), ncol=2, fontsize=7.5)
    fig.savefig(FP.png("S1_determinism")); fig.savefig(FP.pdf("S1_determinism")); plt.close(fig)


def fig5():
    """Why the previous final method missed 14 32x32 QCBs (analysis_CD1.md)."""
    rows = [("Target only among the random\nreference classes (large signal)", 4, BLUE),
            ("Never measured, but rank 1\nin the input's own pre-rank", 3, BLUE),
            ("Candidate, but signal below\nthe bank's level", 6, GRAY),
            ("No signal", 1, GRAY)]
    fig, ax = plt.subplots(figsize=(5.6, 2.3))
    for i, (lab, n, col) in enumerate(rows):
        ax.barh(i, n, color=col, height=.6)
        ax.text(n + .1, i, str(n), va="center", fontsize=8, color=INK)
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows], fontsize=7.6); ax.invert_yaxis()
    ax.set_xlim(0, 7.5); ax.set_xlabel("previous final method's 32x32 misses (of 14)")
    ax.grid(axis="y", visible=False)
    ax.text(7.4, .5, "candidate stage:\nat most 7\n(own per-position\ncandidates)", ha="right", va="center", fontsize=7.5, color=BLUE)
    ax.text(7.4, 2.5, "signal size: 7", ha="right", va="center", fontsize=7.5, color=INK2)
    ax.set_title("Previous method's misses: half are candidate-stage misses", fontsize=9.5, color=INK, loc="left")
    fig.savefig(FP.png("S2_cd1_misses")); fig.savefig(FP.pdf("S2_cd1_misses")); plt.close(fig)


if __name__ == "__main__":
    for f in (fig1, fig2, fig3, fig4, fig5):
        f(); print("done", f.__name__)
