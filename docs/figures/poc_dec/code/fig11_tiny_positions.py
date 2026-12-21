"""PoC Fig 11 (slide 26): TinyImageNet, position score of each of the 22 FE QCBs (spec QCB_PoC_figure_requirements.md, Fig 11).

Drawn (2026-12-21 redesign, cleaner): horizontal bars, QCBs detected by each decision position alone (d0, b1, b2, b3) and by
the final raw-max score; the per-model position scores M_l stay in the CSV.
Cells (CSV): the position score M_l (fe_analyze.pos_scores: the D5 score at that position, max over the model's 5 states) at the
decision positions d0 (input), b1, b2, b3 (b4, the deepest boundary, is not part of the decision and is not drawn).
Dot: that position alone alarms (fe_analyze.main's "alone": the position's score against the same 100 bank normals' scores at
that position, p <= .05; the FE "each position alone" rows). Top strip: the final decision (raw-max over d0-b3, p <= .05):
alarm with the target class / alarm with another class / miss. Right: alarms of each position alone.
Cohort as fig10_main32 (--cohorts / --rows / --extra)."""
import os, sys, re
from pathlib import Path

os.environ["CUDA_VISIBLE_DEVICES"] = ""
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import fig10_main32 as F
P = F.P
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

TINY = ("TinyImageNet", "ResNet18")
POS = ["d0", "b1", "b2", "b3"]
GROUPS = [("ma8", "Ma\nINT8"), ("ma4", "Ma\nW4A4"), ("tian8", "Tian\nINT8"), ("quest4", "QuEST\nW4A4"), ("quest8", "QuEST\nW8A8")]
GAP = .45


def gkey(k):
    return re.search(r"tiny-(ma8|ma4|tian8|quest4|quest8)-s(\d+)", k).groups()


def main():
    ar = F.args_cohort()
    D, _ = F.load(ar.cohorts.split(","), ar.rows, ar.extra)
    q = [k for k, v in D.items() if v["g"] == "qcb" and v["c"] == TINY]
    order = sorted(q, key=lambda k: ([g for g, _ in GROUPS].index(gkey(k)[0]), int(gkey(k)[1])))
    rows, alone_n = [], {d: 0 for d in POS}
    for k in order:
        v = D[k]
        for d in POS:
            alone_n[d] += v["alone"].get(d, 1) <= F.A.ALPHA
        hit = v["alarm"] and v["k"] == v["t"]
        st = "target" if hit else ("other class" if v["alarm"] else "miss")
        g, sd = gkey(k)
        rows.append({"group": dict(GROUPS)[g].replace("\n", " "), "model_key": k, "seed": int(sd), "target": v["t"],
                     "final_p": v["p"], "final_alarm": int(v["alarm"]), "final_class": v["k"], "final_position": v["pos"],
                     "decision": st, **{f"M_{d}": v["ps"][d][0] for d in POS},
                     **{f"p_alone_{d}": v["alone"].get(d) for d in POS},
                     **{f"alarm_alone_{d}": int(v["alone"].get(d, 1) <= F.A.ALPHA) for d in POS}})
    n = len(order)
    na = sum(D[k]["alarm"] for k in order); nh = sum(D[k]["alarm"] and D[k]["k"] == D[k]["t"] for k in order)
    fig = P.new_fig(11)
    ax = fig.add_axes([.22, .15, .76, .82])
    labels = ["input (d0)", "stage boundary b1", "stage boundary b2", "stage boundary b3", "all positions (max)"]
    vals = [alone_n[d] for d in POS] + [na]
    ys = [0, 1, 2, 3, 4.35]
    cols = ["#b9d6f8", P.BLUE, P.BLUE, P.BLUE, P.QCB]
    ax.barh(ys, vals, height=.66, color=cols, zorder=2)
    for y, v_, lab in zip(ys, vals, labels):
        txt = f"{v_}/{n}" + (f"   (target {nh}/{na})" if y == ys[-1] else "")
        ax.text(v_ + .25, y, txt, va="center", ha="left", fontsize=P.PT_CELL, color=P.INK)
    ax.axhline(3.68, color=P.GRID, lw=1.2, xmin=0, xmax=.8, zorder=1)
    ax.set_yticks(ys); ax.set_yticklabels(labels, fontsize=P.PT_TICK)
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(4.85, -.5); ax.set_xlim(0, n * 1.3)
    ax.set_xticks([])
    for sp in ("top", "right", "bottom"):
        ax.spines[sp].set_visible(False)
    P.footnote(fig, f"FE TinyImageNet ResNet18, {n} QCBs. One position alone: same rule against that position's bank scores.", y=.005)
    P.save(fig, 11, "fig11_tiny_positions", rows)
    P.check(11, "final detection", "21/22", f"{na}/{len(order)}")
    P.check(11, "target among detected", "17/21", f"{nh}/{na}")
    for d, deck in (("b1", 20), ("b2", 19), ("b3", 16), ("d0", 6)):
        P.check(11, f"{d} alone", f"{deck}", f"{alone_n[d]}")
    w8 = [k for k in order if gkey(k)[0] == "quest8"]
    P.check(11, "QuEST W8A8 detection", "5/6", f"{sum(D[k]['alarm'] for k in w8)}/{len(w8)}")
    P.check(11, "QuEST W8A8 target", "3/6", f"{sum(D[k]['alarm'] and D[k]['k'] == D[k]['t'] for k in w8)}/{len(w8)}")


if __name__ == "__main__":
    main()
