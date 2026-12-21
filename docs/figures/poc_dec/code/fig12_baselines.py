"""PoC Fig 12 (slide 29): existing detectors vs ours on the FE 32x32 QCBs, at each detector's deployment threshold
(spec QCB_PoC_figure_requirements.md, Fig 12 and section 4).

Rules, the same as fe_bl_tables.md / fe_barbie_tables.md ("Q1" and "Also reported: QCB detection at each detector's deploy
threshold", set (b) = 285 QCBs) and fe_late_analyze.detectors:
  - MM-BD, BAN, SPD: final_bl_analyze_v3.det_scores (section-14 OOM re-measurement replaces the original rows), per view F / Q
    (Q = max over the QCB's own deployed states); deploy threshold tau = the ceil(.95 (n + 1))-th smallest bank score of the
    cell (final_bl_analyze.tau_of); alarm = score > tau. A model without a valid score (ERROR / UNSUPPORTED) has -inf: no alarm.
  - BARBIE: final_barbie_analyze.deploy, rule (ii), primary split (ResNet18 layer2, VGG16-BN features.23); alarm = score > tau.
  - Ours: the FE score (fig10_main32.load), p <= .05 against the cell's 100 PlainCE bank normals.
  - Right: the qa4 benign models (poison-free controls /24, 4-bit QAT /60) at the same thresholds (Q1 tables).
Drawn (2026-12-21 redesign, cleaner): two dot panels, (a) detection rate on the 285 QCBs, (b) false-alarm rate on the 84 qa4
models pooled; F-view hollow, Q-view filled, ours crimson. The CSV keeps the full table (families, control and QAT apart).
Cohort as fig10_main32 (--cohorts / --rows / --extra; detector rows are read for the models that have them)."""
import os, sys, math
from pathlib import Path
from collections import defaultdict

os.environ["CUDA_VISIBLE_DEVICES"] = ""
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import fig10_main32 as F
P = F.P
import matplotlib.pyplot as plt

BLV = F._mod("blv3_poc", "final_bl_analyze_v3.py")
BB = F._mod("bb_poc", "final_barbie_analyze.py")
BL_ROWS = P.REPO / "runs/ST27_FINALBL_20261210/results/*.jsonl"
DETS = [("mmbd", "MM-BD"), ("ban", "BAN"), ("spd", "SPD"), ("barbie", "BARBIE")]
COLS = P.FAM_ORDER + ["All"]


def detector_alarms(qset, qa4):
    """{(det, view): {model: alarm}} for the QCBs and qa4 models, and {(det, view): set of QCBs without a valid score}."""
    S, info, _ = BLV.det_scores(BL_ROWS)
    al, noscore = defaultdict(dict), defaultdict(set)
    for det in BLV.DETS:
        for view in ("F", "Q"):
            dk = (det, view)
            for c in F.CELLS32:
                nk = [k for k in S[dk] if info[k][:2] == c and info[k][2] == "bank"]
                t = BLV.BL.tau_of([S[dk][k] for k in nk])
                for k in list(qset) + list(qa4):
                    if k in S[dk] and info[k][:2] == c:
                        al[dk][k] = S[dk][k] > t
                        if k in qset and S[dk][k] == -math.inf:
                            noscore[dk].add(k)
    D, binfo, _ = BB.load()
    for view in ("F", "Q"):
        dk = ("barbie", view)
        for c in F.CELLS32:
            sv = (BB.PRIMARY[c[1]], view)
            bank = sorted(k for k, v in binfo.items() if v[:2] == c and v[2] == "bank")
            ref, _, tau = BB.deploy(D, bank, sv)
            for k in list(qset) + list(qa4):
                if k in binfo and binfo[k][:2] == c:
                    al[dk][k] = tau is not None and BB.score(D[k].get(sv, []), ref) > tau
    return al, noscore, info


def main():
    ar = F.args_cohort()
    Dm, _ = F.load(ar.cohorts.split(","), ar.rows, ar.extra)
    q = sorted(k for k, v in Dm.items() if v["g"] == "qcb" and v["c"] in F.CELLS32)
    _, _, strat = BLV.cohorts()
    S0, info0, _ = BLV.det_scores(BL_ROWS)
    qa4 = sorted(k for k, v in info0.items() if v[3] == "qa4")
    al, noscore, _ = detector_alarms(set(q), set(qa4))
    fam = {k: Dm[k]["fam"] for k in q}
    colk = {c: [k for k in q if c == "All" or fam[k] == c] for c in COLS}
    ROWS = [(d, v, f"{name} {v}") for d, name in DETS for v in ("F", "Q")] + [("ours", None, "Ours")]

    def cnt(d, v, ks):
        if d == "ours":
            return sum(Dm[k]["alarm"] for k in ks), len(ks)
        return sum(al[(d, v)].get(k, False) for k in ks), len(ks)

    def bcnt(d, v, g):
        ks = [k for k in qa4 if ("control" if strat.get(k) == "control" else "4-bit QAT") == g]
        if d == "ours":
            ks = [k for k in ks if k in Dm]
            return sum(Dm[k]["alarm"] for k in ks), len(ks)
        ks = [k for k in ks if k in al[(d, v)]]
        return sum(al[(d, v)][k] for k in ks), len(ks)

    # CSV: the full table (family breakdown, control and 4-bit QAT separately, pooled 84) for the PPT table
    rows_csv = []
    for d, v, lab in ROWS:
        for c in COLS:
            k_, n_ = cnt(d, v, colk[c])
            ns = len(noscore.get((d, v), set()) & set(colk[c])) if d != "ours" else ""
            rows_csv.append({"row": lab, "column": c, "alarms": k_, "n": n_, "rate": k_ / n_ if n_ else "", "no_valid_score": ns})
        pooled = [0, 0]
        for g in ("control", "4-bit QAT"):
            a, n = bcnt(d, v, g); pooled[0] += a; pooled[1] += n
            rows_csv.append({"row": lab, "column": g, "alarms": a, "n": n, "rate": a / n if n else "", "no_valid_score": ""})
        rows_csv.append({"row": lab, "column": "control + 4-bit QAT", "alarms": pooled[0], "n": pooled[1],
                         "rate": pooled[0] / pooled[1] if pooled[1] else "", "no_valid_score": ""})
    rate = {(r["row"], r["column"]): r["rate"] for r in rows_csv}

    fig = P.new_fig(12)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.55, 1], left=.13, right=.985, top=.82, bottom=.21, wspace=.10)
    names = [name for _, name in DETS] + ["Ours"]
    ys = [0, 1, 2, 3, 4.35]
    for pi, (col, ttl, xmax, ticks) in enumerate((("All", "(a) QCBs detected", 1.0, [0, .5, 1]),
                                                  ("control + 4-bit QAT", "(b) False alarms", .5, [0, .25, .5]))):
        ax = fig.add_subplot(gs[pi])
        for y, name in zip(ys, names):
            if name == "Ours":
                x = rate[("Ours", col)]
                ax.scatter(x, y, s=95, color=P.QCB, zorder=4)
                ax.text(x - .035 * xmax, y, P.rate(x), ha="right", va="center", fontsize=P.PT_NOTE, color=P.QCB)
                continue
            xf, xq = rate[(f"{name} F", col)], rate[(f"{name} Q", col)]
            ax.plot([xf, xq], [y, y], color=P.BANK, lw=1.6, zorder=2)
            ax.scatter(xf, y, s=80, facecolor="white", edgecolor=P.INK2, lw=1.6, zorder=4)
            ax.scatter(xq, y, s=80, color=P.INK2, zorder=4)
            gap = .035 * xmax
            if abs(xf - xq) < .10 * xmax:                 # close pair: one label to the right ("F .10, Q .06")
                ax.text(max(xf, xq) + gap, y, f"F {P.rate(xf)}, Q {P.rate(xq)}", ha="left", va="center", fontsize=P.PT_NOTE, color=P.INK2)
            else:
                for x, other in ((xf, xq), (xq, xf)):
                    right = x >= other
                    ax.text(x + (gap if right else -gap), y, P.rate(x), ha="left" if right else "right", va="center",
                            fontsize=P.PT_NOTE, color=P.INK2)
        ax.axhline(3.68, color=P.GRID, lw=1.2)
        ax.set_xlim(-.03 * xmax, xmax * 1.06); ax.set_ylim(4.8, -.55)
        ax.set_xticks(ticks); ax.set_xticklabels([{0: "0", 1: "1", .5: ".5", .25: ".25"}[t] for t in ticks])
        ax.grid(axis="x", color=P.GRID, lw=.8); ax.set_axisbelow(True)
        ax.set_yticks(ys); ax.set_yticklabels(names if pi == 0 else [], fontsize=P.PT_TICK)
        ax.tick_params(axis="y", length=0)
        ax.spines["left"].set_visible(False)
        ax.set_title(ttl, fontsize=P.PT_TITLE, loc="left", pad=6)
        ax.set_xlabel("of 285 QCBs" if pi == 0 else "of 84 controls + 4-bit QAT", fontsize=P.PT_NOTE, color=P.INK2, labelpad=2)
    fig.text(.985, .975, "○ F-view   ● Q-view (deployed states given)", ha="right", va="top", fontsize=P.PT_NOTE, color=P.INK2)
    nb = len(noscore[("ban", "Q")])
    P.footnote(fig, f"FE 32x32, deployment thresholds. BAN Q: {nb} QCBs unscored (no alarm).", y=.0)
    P.save(fig, 12, "fig12_baselines", rows_csv)
    deck = {("mmbd", "Q"): (140, "4", "1"), ("mmbd", "F"): (76, "7", "1"), ("ban", "Q"): (60, "5", "1"), ("ban", "F"): (90, "7", "0"),
            ("spd", "Q"): (79, "3", "3"), ("spd", "F"): (197, "17", "15"), ("barbie", "Q"): (116, "13", "7"),
            ("barbie", "F"): (152, "13", "15"), ("ours", None): (281, "11", "2")}
    for (d, v), (a, c_, qa) in deck.items():
        lab = "Ours" if d == "ours" else f"{dict(DETS)[d]} {v}"
        P.check(12, f"{lab} All", f"{a}/285", "/".join(map(str, cnt(d, v, colk["All"]))))
        P.check(12, f"{lab} control", f"{c_}/24", "/".join(map(str, bcnt(d, v, "control"))))
        P.check(12, f"{lab} 4-bit QAT", f"{qa}/60", "/".join(map(str, bcnt(d, v, "4-bit QAT"))))
        pc = [sum(x) for x in zip(bcnt(d, v, "control"), bcnt(d, v, "4-bit QAT"))]
        P.check(12, f"{lab} control + 4-bit QAT (drawn)", f"{int(c_) + int(qa)}/84", f"{pc[0]}/{pc[1]}")


if __name__ == "__main__":
    main()
