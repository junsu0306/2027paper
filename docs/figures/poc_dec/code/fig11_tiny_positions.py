"""PoC Fig 11 (slide 26): TinyImageNet, position score of each of the 22 FE QCBs (spec QCB_PoC_figure_requirements.md, Fig 11).

Drawn (third pass 2026-12-22, the spec's view): a lying heatmap, rows = the 4 decision positions, columns = the 22 QCBs grouped
by family and recipe; shade = position score M_l; dot = that position alone alarms; top strip = the final decision; right =
alarms of each position alone (orange) and of the final score.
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
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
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
    cmap = LinearSegmentedColormap.from_list("fig11", ["#f1f4f8", "#cce3fd", "#84b9f3", P.BLUE, "#1757ac", "#0e3d7e"])
    vmax = .9
    xs, x, prev = [], 0.0, None
    for k in order:
        g = gkey(k)[0]
        if prev is not None and g != prev:
            x += GAP
        xs.append(x); x += 1; prev = g
    W = xs[-1] + 1
    fig = P.new_fig(11)
    ax = fig.add_axes([.085, .255, .735, .49])
    st = fig.add_axes([.085, .775, .735, .075], sharex=ax)
    for xi, k in zip(xs, order):
        v = D[k]
        for r, d in enumerate(POS):
            m_ = v["ps"][d][0] or 0
            ax.add_patch(Rectangle((xi + .05, r + .06), .90, .88, facecolor=cmap(min(m_ / vmax, 1)), edgecolor="none"))
            if v["alone"].get(d, 1) <= F.A.ALPHA:
                ax.scatter([xi + .5], [r + .5], s=11, color="white" if m_ > .35 else P.INK, lw=0, zorder=3)
        hit = v["alarm"] and v["k"] == v["t"]
        fc, ec = (P.QCB, P.QCB) if hit else (("#e3a9b0", "#e3a9b0") if v["alarm"] else ("white", P.BANK))
        st.add_patch(Rectangle((xi + .1, .12), .8, .76, facecolor=fc, edgecolor=ec, lw=1.0))
    ax.set_xlim(-.1, W + .1); ax.set_ylim(len(POS) + .02, -.02)
    ax.set_yticks([r + .5 for r in range(len(POS))]); ax.set_yticklabels(["input d0", "b1", "b2", "b3"], fontsize=P.PT_NOTE)
    ax.set_xticks([])
    st.set_ylim(0, 1); st.set_yticks([.5]); st.set_yticklabels(["final"], fontsize=P.PT_NOTE)
    for a_ in (ax, st):
        a_.tick_params(length=0, pad=4)
        for sp in a_.spines.values():
            sp.set_visible(False)
    st.tick_params(axis="x", labelbottom=False)
    for g, lab in GROUPS:
        gx = [xi for xi, k in zip(xs, order) if gkey(k)[0] == g]
        ax.text((gx[0] + gx[-1] + 1) / 2, len(POS) + .16, lab, ha="center", va="top", fontsize=P.PT_NOTE, color=P.INK, linespacing=1.0)
    # right: alarms of each position alone and of the final score
    rb = fig.add_axes([.835, .255, .15, .49], sharey=ax)
    vals = [alone_n[d] for d in POS]
    rb.barh([r + .5 for r in range(len(POS))], vals, height=.62, color=P.ORANGE, zorder=2)
    for r, v_ in enumerate(vals):
        rb.text(v_ + .4, r + .5, f"{v_}", va="center", ha="left", fontsize=P.PT_NOTE, color=P.INK)
    rb.set_xlim(0, n * 1.25); rb.axis("off")
    rb.text(0, len(POS) + .16, "alarms,\neach position alone", ha="left", va="top", fontsize=P.PT_NOTE, color=P.INK2, linespacing=1.0)
    fig.text(.835, .812, f"{na}/{n} ({nh} target)", ha="left", va="center", fontsize=P.PT_NOTE, color=P.INK)
    # keys: strip colours and shade scale
    ky = .955
    fig.text(.085, ky, "final:", ha="left", va="center", fontsize=P.PT_NOTE, color=P.INK2)
    kx = .135
    for fc, ec, lab in ((P.QCB, P.QCB, "alarm, target"), ("#e3a9b0", "#e3a9b0", "alarm, other class"), ("white", P.BANK, "miss")):
        fig.patches.append(Rectangle((kx, ky - .028), .011, .056, facecolor=fc, edgecolor=ec, lw=1.0, transform=fig.transFigure))
        fig.text(kx + .016, ky, lab, ha="left", va="center", fontsize=P.PT_NOTE, color=P.INK)
        kx += .016 + .0068 * len(lab) + .03
    fig.text(kx - .005, ky, "●  position alone alarms", ha="left", va="center", fontsize=P.PT_NOTE, color=P.INK)
    cax = fig.add_axes([.835, .935, .12, .04])
    cb = fig.colorbar(plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, vmax)), cax=cax, orientation="horizontal", ticks=[0, .9])
    cb.ax.set_xticklabels(["0", ".9"], fontsize=P.PT_NOTE); cb.outline.set_visible(False); cb.ax.tick_params(length=0, pad=2)
    fig.text(.828, .955, "score", ha="right", va="center", fontsize=P.PT_NOTE, color=P.INK2)
    P.footnote(fig, f"FE TinyImageNet ResNet18, {n} QCBs; alone = that position's score against the bank at that position.", y=.005)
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
