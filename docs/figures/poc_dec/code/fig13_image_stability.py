"""Fig 13 (deck p. 33, appendix A1): a QCB's probed class stays the same when the search images change; a benign model's does not.
Spec: docs/figures/QCB_PoC_figure_requirements.md section 3, Fig 13.

Data: ST26 H1 (run ST26_20261208_001, the registered test of prediction ST26): models not used in any method decision
(QCB 114 of 122 registered, benign 199 of 240; the CIFAR-10 VGG16-BN cell has no row because ST25 stopped before it, and
CIFAR-10 ResNet18 has benign rows only). Stable = the top class of a second search on a disjoint image set B equals the class
k_A of the first search (row field 'stable'). Bars = share of stable models per setting and pooled, Wilson 95 % intervals.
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
    show = [f"{d} {ARCH[a]}" for d, a in SETTINGS if val[(f"{d} {ARCH[a]}", "QCB")][1] and val[(f"{d} {ARCH[a]}", "benign")][1]] + ["All"]
    fig = S.new_fig(13)
    ax = fig.add_axes([.235, .20, .73, .74])
    for i, lab in enumerate(show):
        y = i + (.45 if lab == "All" else 0)
        (kq, nq), (kb, nb) = val[(lab, "QCB")], val[(lab, "benign")]
        pq, pb = kq / nq, kb / nb
        ax.plot([pb, pq], [y, y], color=S.GRID, lw=3.5, zorder=1, solid_capstyle="round")
        big = lab == "All"
        ax.scatter([pb], [y], s=170 if big else 110, color=S.BANK, zorder=3, lw=0)
        ax.scatter([pq], [y], s=170 if big else 110, color=S.QCB, zorder=3, lw=0)
        ax.text(pq + .03, y, (S.rate(pq, 3) + f"  ({kq}/{nq})" if big else S.rate(pq)), ha="left", va="center", fontsize=S.PT_CELL, color=S.QCB)
        ax.text(pb - .03, y, (f"({kb}/{nb})  " + S.rate(pb, 3) if big else S.rate(pb)), ha="right", va="center", fontsize=S.PT_CELL, color=S.INK2)
    yall = len(show) - 1 + .45
    ax.axhline(len(show) - 1.5 + .2, color=S.GRID, lw=1.2, zorder=0)
    ax.set_yticks([i + (.45 if l == "All" else 0) for i, l in enumerate(show)], show)
    ax.get_yticklabels()[-1].set_color(S.INK)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.set_ylim(yall + .6, -.95)
    ax.set_xlim(-.02, 1.33)
    ax.set_xticks([0, .25, .5, .75, 1], ["0", ".25", ".5", ".75", "1"])
    ax.grid(axis="x", color=S.GRID, lw=.8, zorder=0)
    ax.set_xlabel("share whose probed class stays the same")
    (kq0, nq0), (kb0, nb0) = val[(show[0], "QCB")], val[(show[0], "benign")]
    ax.text(kq0 / nq0, -.62, "QCB", ha="center", va="bottom", fontsize=S.PT_CELL, color=S.QCB)
    ax.text(kb0 / nb0, -.62, "benign", ha="center", va="bottom", fontsize=S.PT_CELL, color=S.INK2)
    S.footnote(fig, "ST26 H1 (earlier search), models not used in method decisions; CIFAR-10 has no QCB rows.")
    S.save(fig, 13, "fig13_image_stability", out)
    (kq, nq), (kb, nb) = tot["QCB"], tot["benign"]
    S.check(13, "QCB stable share", ".965 (110/114)", f"{S.rate(kq / nq, 3)} ({kq}/{nq})")
    S.check(13, "benign stable share", ".367 (73/199)", f"{S.rate(kb / nb, 3)} ({kb}/{nb})")


if __name__ == "__main__":
    main()
