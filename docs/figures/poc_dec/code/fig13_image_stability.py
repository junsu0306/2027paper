"""Fig 13 (deck p. 33, appendix A1): a QCB's probed class stays the same when the search images change; a benign model's does not.
Spec: docs/figures/QCB_PoC_figure_requirements.md section 3, Fig 13.

Data: ST26 H1 (run ST26_20261208_001, the registered test of prediction ST26): models not used in any method decision
(QCB 114 of 122 registered, benign 199 of 240; the CIFAR-10 VGG16-BN cell has no row because ST25 stopped before it, and
CIFAR-10 ResNet18 has benign rows only). Stable = the top class of a second search on a disjoint image set B equals the class
k_A of the first search (row field 'stable'). Bars = share of stable models per setting and pooled, Wilson 95 % intervals
(third pass 2026-12-22: horizontal grouped bars as the spec's grouped bar, so that every k/n label fits; CIFAR-10 ResNet18
has benign rows only and is drawn with them, since 'All' includes them).
The search is the method of that time (v2.5, before the final method). Reads rows only (CPU)."""
import glob
import json
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poc_style as S  # noqa: E402

RUN = "ST26_20261208_001"
SETTINGS = [("CIFAR-10", "R18"), ("CIFAR-10", "VGG"), ("CIFAR-100", "R18"), ("CIFAR-100", "VGG"), ("GTSRB", "R18"), ("GTSRB", "VGG")]
ARCH = {"R18": "ResNet18", "VGG": "VGG16-BN"}


def wilson(k, n, z=1.959964):
    if n == 0:
        return np.nan, np.nan
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return c - h, c + h


def main():
    rows = [json.loads(l) for f in glob.glob(str(S.REPO / f"runs/{RUN}/results/*.jsonl")) for l in open(f) if l.strip()]
    main_ = [r for r in rows if r["part"] == "main"]
    cell = lambda r: (r["dataset"], "VGG" if "VGG" in r["arch"] else "R18")
    groups = [("QCB", lambda r: r["group"] == "QCB"), ("benign", lambda r: r["group"] != "QCB")]
    out, tot, val = [], {}, {}
    for gname, f in groups:
        for st in SETTINGS + ["All"]:
            sel = [r for r in main_ if f(r) and (st == "All" or cell(r) == st)]
            k, n = sum(bool(r["stable"]) for r in sel), len(sel)
            lab = "All" if st == "All" else f"{st[0]} {ARCH[st[1]]}"
            lo, hi = wilson(k, n)
            out.append({"setting": lab, "group": gname, "stable": k, "n": n, "share": k / n if n else None,
                        "wilson_lo": lo if n else None, "wilson_hi": hi if n else None})
            val[(lab, gname)] = (k, n)
            if st == "All":
                tot[gname] = (k, n)
    show = [f"{d} {ARCH[a]}" for d, a in SETTINGS if val[(f"{d} {ARCH[a]}", "QCB")][1] or val[(f"{d} {ARCH[a]}", "benign")][1]] + ["All"]
    fig = S.new_fig(13)
    ax = fig.add_axes([.215, .17, .765, .72])
    h = .36
    ys = []
    for i, lab in enumerate(show):
        y = i + (.5 if lab == "All" else 0)
        ys.append(y)
        for off, g, col in ((-h / 2 - .02, "QCB", S.QCB), (h / 2 + .02, "benign", S.BANK)):
            k, n = val[(lab, g)]
            yy = y + off
            if not n:
                ax.text(.01, yy, "no QCB rows", ha="left", va="center", fontsize=S.PT_NOTE, color=S.INK2, style="italic")
                continue
            pr = k / n
            lo, hi = wilson(k, n)
            ax.barh(yy, pr, height=h, color=col, lw=0, zorder=2)
            ax.plot([lo, hi], [yy, yy], color=S.INK, lw=1.2, zorder=3)
            for xc in (lo, hi):
                ax.plot([xc, xc], [yy - .08, yy + .08], color=S.INK, lw=1.2, zorder=3)
            big = lab == "All"
            ax.text(hi + .025, yy, f"{S.rate(pr, 3 if big else 2)}  ({k}/{n})", ha="left", va="center",
                    fontsize=S.PT_CELL if big else S.PT_NOTE, color=S.QCB if g == "QCB" else S.INK2,
                    fontweight="bold" if big else "normal")
    ax.axhline(len(show) - 1.5 + .25, color=S.GRID, lw=1.2, zorder=0)
    ax.set_yticks(ys)
    ax.set_yticklabels(show, fontsize=S.PT_TICK)
    ax.get_yticklabels()[-1].set_color(S.INK); ax.get_yticklabels()[-1].set_fontweight("bold")
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.set_ylim(ys[-1] + .6, -.6)
    ax.set_xlim(0, 1.3)
    ax.spines["bottom"].set_bounds(0, 1)           # axis line only over 0–1; the space to the right holds the labels
    ax.set_xticks([0, .25, .5, .75, 1], ["0", ".25", ".5", ".75", "1"])
    ax.grid(axis="x", color=S.GRID, lw=.8, zorder=0); ax.set_axisbelow(True)
    ax.set_xlabel("models whose probed class repeats on a new image set", fontsize=S.PT_CELL)
    from matplotlib.patches import Patch
    fig.legend(handles=[Patch(color=S.QCB, label="QCB"), Patch(color=S.BANK, label="benign"),
                        plt.Line2D([], [], color=S.INK, lw=1.2, label="95 % interval (Wilson)")],
               loc="upper left", bbox_to_anchor=(.215, .985), ncol=3, fontsize=S.PT_NOTE, handlelength=1.3, columnspacing=1.4,
               borderaxespad=0)
    S.footnote(fig, "ST26 H1 (earlier search), models not used in method decisions.")
    S.save(fig, 13, "fig13_image_stability", out)
    (kq, nq), (kb, nb) = tot["QCB"], tot["benign"]
    S.check(13, "QCB stable share", ".965 (110/114)", f"{S.rate(kq / nq, 3)} ({kq}/{nq})")
    S.check(13, "benign stable share", ".367 (73/199)", f"{S.rate(kb / nb, 3)} ({kb}/{nb})")


if __name__ == "__main__":
    main()
