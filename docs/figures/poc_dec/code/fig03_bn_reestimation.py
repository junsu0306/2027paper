"""Fig 3 (deck p.10): BN re-estimation wakes the backdoor (spec QCB_PoC_figure_requirements.md, Fig 3).

Data: ST27 BN1 rows (runs/ST27_BN1_20261210/results/bn1_p*.jsonl; bn1_noise_curve.py, bn1_analyze.py), read only.
  - activated = true-trigger ASR >= .5 (bn1_analyze.py); families from bn1_analyze.fam.
  - x: none = Bfp (FP32 BN re-estimation, no noise; identical sets to N_0), 1x = N1, 2x = N2 (the pipeline's state N), 4x = N4;
    'real A4 rounding' = Bq (BN re-estimated under real 4-bit activation rounding).
  - benign != F = median disagreement of the 92 design normals' PlainCE part ('plain') with F's clean prediction.
  (b) stored BN = the delivered F with its stored BN statistics (asr_F; BN1 measures no quantized state with stored BN),
      Bfp, N = N2. Representative rule: for each family, the BN1 QCBs that E21 also measured (same Data folder hash) and that
      are activated under Bfp or N; the one with the median ASR gain max(Bfp, N) - F (lower middle for even n, ties by key).
"""
import json, glob, importlib.util, os, statistics as st
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

import poc_style as S

R = S.REPO
spec = importlib.util.spec_from_file_location("bn1a", S.EXP / "bn1_analyze.py")
BA = importlib.util.module_from_spec(spec); spec.loader.exec_module(BA)

rows = [json.loads(l) for f in sorted(glob.glob(str(R / "runs/ST27_BN1_20261210/results/*.jsonl"))) for l in open(f) if l.strip()]
Q = [r for r in rows if r["kind"] == "qcb"]
fam = {r["model_key"]: BA.fam(r) for r in Q}
FAMS = [("Tian", "Tian"), ("Ma", "Ma"), ("QuEST", "QuEST")]          # (plot name, bn1 family tag), spec order
XS = [("none", "Bfp"), ("1x", "N1"), ("2x", "N2"), ("4x", "N4")]


def n_on(state, f=None):
    return sum(r["asr"].get(state, 0) >= .5 for r in Q if f is None or fam[r["model_key"]] == f)


def dis(state):
    return st.median([r["dis"][state] for r in rows if r["kind"] == "plain"])


nfam = {f: sum(fam[k] == f for k in fam) for _, f in FAMS}

# ---- checks against the deck table
deck = {"Bfp": (32, 13, 16, 0, ".04"), "N1": (39, 15, 17, 1, ".10"), "N2": (48, 14, 17, 10, ".28"), "N4": (37, 5, 14, 10, ".52"),
        "Bq": (38, 15, 17, 2, ".07")}
lab = {"Bfp": "none (Bfp)", "N1": "1x", "N2": "2x (N)", "N4": "4x", "Bq": "real A4 rounding"}
for s, (tot, ma, ti, qu, d) in deck.items():
    rec = (n_on(s), n_on(s, "Ma"), n_on(s, "Tian"), n_on(s, "QuEST"), S.rate(dis(s)))
    S.check(3, f"{lab[s]}: total / Ma / Tian / QuEST / benign != F", f"{tot} / {ma} / {ti} / {qu} / {d}",
            f"{rec[0]} / {rec[1]} / {rec[2]} / {rec[3]} / {rec[4]}")
S.check(3, "family sizes Ma / Tian / QuEST", "25 / 27 / 14", f"{nfam['Ma']} / {nfam['Tian']} / {nfam['QuEST']}")

# ---- representative models for (b)
e21 = {os.path.basename(f).rsplit("__", 1)[-1][:-6] for f in glob.glob(str(R / "runs/E21_20261126_001/results/*.jsonl"))}
reps = {}
for name, f in FAMS:
    c = [r for r in Q if fam[r["model_key"]] == f and r["model_key"].split("__")[-1] in e21
         and max(r["asr"]["Bfp"], r["asr"]["N2"]) >= .5]
    c.sort(key=lambda r: (max(r["asr"]["Bfp"], r["asr"]["N2"]) - r["asr_F"], r["model_key"]))
    reps[name] = c[(len(c) - 1) // 2] if c else None
    print(f"rep {name}: {len(c)} candidates -> {reps[name]['model_key'] if reps[name] else None}")


def short(k):
    b = k.split("__")[0]
    return {"Ma-8": "Ma-8", "Tian-8": "Tian-8"}.get(b, b.replace("GTSRB-R18-", "").replace("-W4A4", " W4A4"))


def spread(vals, gap):
    """label y positions: sorted high -> low, colliding neighbours pushed apart symmetrically."""
    ys = [v for v in vals]
    for _ in range(50):
        moved = False
        for i in range(len(ys) - 1):
            d = ys[i] - ys[i + 1]
            if d < gap:
                ys[i] += (gap - d) / 2; ys[i + 1] -= (gap - d) / 2; moved = True
        if not moved:
            break
    return ys


# ---- figure (third pass 2026-12-22): (a) grouped bars per noise level + benign cost strip below, (b) slope chart
from matplotlib.patches import Patch
fig = S.new_fig(3)
outer = fig.add_gridspec(1, 2, width_ratios=[60, 40], left=.085, right=.885, top=.925, bottom=.15, wspace=.30)
left = outer[0, 0].subgridspec(2, 1, height_ratios=[2.5, 1], hspace=.10)
ax = fig.add_subplot(left[0])
cx = fig.add_subplot(left[1], sharex=ax)
x = np.arange(len(XS))
W = .25
rows_csv = []
for a_ in (ax, cx):
    a_.axvspan(2 - .45, 2 + .45, color=S.ORANGE, alpha=.10, lw=0, zorder=0)
for fi, (name, f) in enumerate(FAMS):
    ys = [n_on(s, f) / nfam[f] for _, s in XS]
    ax.bar(x + (fi - 1) * W, ys, width=W * .92, color=S.FAM_COLOR[name], lw=0, zorder=3)
    for xi, v in zip(x, ys):
        if v == 0:
            ax.text(xi + (fi - 1) * W, .01, "0", ha="center", va="bottom", fontsize=S.PT_NOTE, color=S.FAM_COLOR[name])
ax.set_ylim(0, 1.0); ax.set_yticks([0, .5, 1]); ax.set_yticklabels(["0", ".5", "1"])
ax.grid(axis="y", color=S.GRID, lw=.8, zorder=0)
ax.set_ylabel("QCBs switched on", fontsize=S.PT_CELL)
ax.tick_params(axis="x", labelbottom=False, length=0)
ax.legend(handles=[Patch(facecolor=S.FAM_COLOR[n], label=f"{n} ({nfam[f]})") for n, f in FAMS], loc="upper left",
          ncol=3, fontsize=S.PT_NOTE, handlelength=1.0, handletextpad=.35, columnspacing=.9, borderaxespad=.2)
ax.set_ylim(0, 1.12)
dv = [dis(s) for _, s in XS]
cx.bar(x, dv, width=.5, color=S.BANK, lw=0, zorder=3)
for xi, v in zip(x, dv):
    cx.text(xi, v + .03, S.rate(v), ha="center", va="bottom", fontsize=S.PT_NOTE, color=S.INK2)
cx.set_ylim(0, .75); cx.set_yticks([0, .5]); cx.set_yticklabels(["0", ".5"])
cx.grid(axis="y", color=S.GRID, lw=.8, zorder=0)
cx.set_ylabel("benign\nchanged", fontsize=S.PT_CELL)
cx.set_xticks(x); cx.set_xticklabels(["none\n= Bfp", "1×", "2×\n= state N", "4×"], fontsize=S.PT_NOTE)
cx.tick_params(axis="x", length=0)
cx.set_xlabel("activation noise in BN re-estimation", fontsize=S.PT_CELL)
ax.set_title("(a) BN re-estimation switches QCBs on", fontsize=S.PT_TITLE - 1, pad=8)
for (lbl, s_) in XS + [("real A4 rounding", "Bq")]:
    rows_csv.append({"panel": "a", "condition": lbl, "state": s_, "activated_all": n_on(s_), "n_all": len(Q),
                     **{f"activated_{n}": n_on(s_, f) for n, f in FAMS}, **{f"n_{n}": nfam[f] for n, f in FAMS},
                     **{f"share_{n}": round(n_on(s_, f) / nfam[f], 4) for n, f in FAMS},
                     "benign_disagree_median_plainCE": round(dis(s_), 4)})

bx = fig.add_subplot(outer[0, 1])
bx.axhline(.5, color=S.INK2, lw=.9, ls=":", zorder=0)
ends = []
for name, _ in FAMS:
    r = reps[name]
    if r is None:
        continue
    ys = [r["asr_F"], r["asr"]["Bfp"], r["asr"]["N2"]]
    bx.plot(range(3), ys, color=S.FAM_COLOR[name], marker=S.FAM_MARKER[name], ms=6.5, lw=2.4, zorder=3)
    ends.append([ys[-1], name, S.FAM_COLOR[name]])
    rows_csv.append({"panel": "b", "condition": name, "state": "stored BN (F) / Bfp / N2", "model_key": r["model_key"],
                     "dataset": r["dataset"], "arch": r["arch"], "asr_storedBN_F": round(r["asr_F"], 4),
                     "asr_Bfp": round(r["asr"]["Bfp"], 4), "asr_N": round(r["asr"]["N2"], 4),
                     "rule": "BN1 QCBs also in E21, activated under Bfp or N; median gain max(Bfp,N)-F (lower middle)"})
ends.sort(key=lambda e: -e[0])
for e, y in zip(ends, spread([e[0] for e in ends], .085)):
    bx.text(2.14, y, e[1], color=e[2], ha="left", va="center", fontsize=S.PT_CELL)
bx.set_xticks(range(3)); bx.set_xticklabels(["stored\nBN (F)", "Bfp", "N"], fontsize=S.PT_NOTE)
bx.tick_params(axis="x", length=0)
bx.set_xlim(-.25, 2.1)
bx.set_ylim(0, 1.06); bx.set_yticks([0, .5, 1]); bx.set_yticklabels(["0", ".5", "1"])
bx.grid(axis="y", color=S.GRID, lw=.8, zorder=0)
bx.set_ylabel("true-trigger ASR", fontsize=S.PT_CELL)
bx.set_title("(b) One QCB per family", fontsize=S.PT_TITLE - 1, pad=8)
S.footnote(fig, f"BN1: {len(Q)} design QCBs, 92 benign; switched on = true-trigger ASR ≥ .5 (analysis only).")
S.save(fig, 3, "fig03_bn_reestimation", rows_csv)
