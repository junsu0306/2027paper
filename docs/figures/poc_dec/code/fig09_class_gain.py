"""PoC Fig 9 (class contrast): the Fig 4 pair (docs/figures/data/fig1_data.json; CIFAR-10 ResNet18 design models, the clearest
QCB of the cell and the median PlainCE normal), each in the state and class the method picks at the input position d0.
Bars = held-out gains g(j) of every class in A (CIFAR-10: A is all 10 classes, so 10 bars, not 15), sorted; the picked class k*
in crimson. Dashed line = median of the other classes (median_{j != k*} g(j)), bracket = the score c = g(k*) - median
(FINAL 5.5; equals the pair's stored d5_input). No GPU: the gains are those stored by fig1_compute.py from the DX1 rows."""
import json, statistics, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poc_style as P  # noqa: E402

CIFAR10 = ["airplane", "automobile", "bird", "cat", "deer", "dog", "frog", "horse", "ship", "truck"]
SHORT = ["plane", "car", "bird", "cat", "deer", "dog", "frog", "horse", "ship", "truck"]
pair = json.loads((P.FIGDIR / "data" / "fig1_data.json").read_text())

fig = P.new_fig(9)
gs = fig.add_gridspec(1, 2, left=.075, right=.995, top=.89, bottom=.24, wspace=.10)
rows = []
for c, (role, ttl) in enumerate((("qcb", "(a) QCB"), ("normal", "(b) Benign"))):
    d = pair[role]
    g = {int(k): v for k, v in d["gains_eps25_dx1"].items()}
    k = d["class"]
    med = statistics.median([v for j, v in g.items() if j != k])
    cval = g[k] - med
    order = sorted(g, key=lambda j: -g[j])
    ax = fig.add_subplot(gs[0, c], sharey=None if c == 0 else fig.axes[0])
    ax.bar(range(len(order)), [g[j] for j in order], width=.72, color=[P.QCB if j == k else P.BANK for j in order], zorder=2)
    ax.axhline(med, color=P.THR, ls="--", lw=1.2, zorder=3)
    ax.set_ylim(0, 1); ax.set_xlim(-.6, len(order) - .4)
    ax.set_yticks([0, .5, 1]); ax.set_yticklabels(["0", ".5", "1"])
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels([SHORT[j] for j in order], rotation=30, ha="right", rotation_mode="anchor", fontsize=P.PT_NOTE)
    if d["target"] is not None:
        ax.text(order.index(d["target"]), g[d["target"]] + .02, "target", ha="center", va="bottom", fontsize=P.PT_NOTE, color=P.QCB)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.grid(axis="y", color=P.GRID, lw=.8, zorder=0)
    if c == 0:
        ax.set_ylabel("gain g")
    else:
        ax.tick_params(axis="y", labelleft=False)
    # bracket between the top class and the median, beside the first bar
    xb = .55
    ax.annotate("", xy=(xb, g[k]), xytext=(xb, med), arrowprops=dict(arrowstyle="<->", color=P.ORANGE, lw=1.6, shrinkA=0, shrinkB=0))
    ax.text(xb + .18, (g[k] + med) / 2 if g[k] - med > .25 else max(g[k], med) + .05, f"c = {P.rate(cval)}", ha="left", va="center",
            fontsize=P.PT_CELL, color=P.INK)
    ax.text(len(order) - .5, med + .03, "median", ha="right", va="bottom", fontsize=P.PT_NOTE, color=P.INK2)
    ax.set_title(ttl, fontsize=P.PT_TITLE, pad=4)
    P.check(9, f"{role} score c = g(k*) - median", P.rate(d["d5_input"], 3), P.rate(cval, 3))
    for r, j in enumerate(order):
        rows.append({"model": role, "model_key": d["model_key"], "state": d["state"], "rank": r + 1, "class": j, "class_name": CIFAR10[j],
                     "gain": g[j], "picked": j == k, "target": d["target"], "median_others": med, "c": cval})
P.check(9, "QCB picked class = target", "0", str(pair["qcb"]["class"]))
P.footnote(fig, "Fig 4 pair (CIFAR-10 ResNet18): clearest QCB, median benign. Input position, 10 classes.")
P.save(fig, 9, "fig09_class_gain", rows)
