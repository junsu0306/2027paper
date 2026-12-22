"""Fig B (optional, deck p.19): Fig 5's activation map with each model's selected 5 states outlined
(spec QCB_PoC_figure_requirements.md section 7).

Same rows, columns, order and colors as talk_02_switch_map (docs/figures/code/talk_batch1.switch_map): the 82 design QCBs of
E1 x the 127 candidate states (V29 'screen' names), cell = true-trigger ASR (SEQ, 0-1). Outline (orange) = the model's
selected 5 states of its design selection (V29 'states'; identical to U2 for these 82). Right strip: filled = some selected
state activates the QCB (ASR >= .5), open = none does. Reads only; true trigger, mechanism analysis only.
"""
import json, glob, ast

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

import poc_style as S

R0 = S.REPO


def rows(p):
    out = []
    for f in sorted(glob.glob(str(R0 / p))):
        for l in open(f):
            l = l.strip()
            if l:
                try:
                    out.append(json.loads(l))
                except json.JSONDecodeError:
                    pass
    return out


def family(f):
    f = str(f)
    for b in ("QuANTI", "QuEST", "Tian", "Ma"):
        if b in f:
            return b
    return "non-patch"


lit = lambda x: ast.literal_eval(x) if isinstance(x, str) else x
E = rows("runs/ST27_E1_20261209/results/*.jsonl")
V = {r["model_key"]: r for r in rows("runs/ST27_V29_20261210/results/*.jsonl") if "states" in r}
names = list(lit(next(r for r in V.values() if "screen" in r)["screen"]))


def col_key(s):
    if s.startswith("W:INT8"): return (0, s)
    if s.startswith("W:INT4"): return (1, s)
    if s.startswith("A:A8"): return (2, s)
    if s.startswith("A:A4"): return (3, s)
    return (4, s)


cols = sorted(names, key=col_key)
fams = ["Tian", "Ma", "QuEST", "QuANTI", "non-patch"]
E = sorted(E, key=lambda r: (fams.index(family(r["fam"])), str(r["fam"]), -sum((r["asr"].get(s) or 0) >= .5 for s in cols)))
M = np.array([[r["asr"].get(s) if r["asr"].get(s) is not None else np.nan for s in cols] for r in E])
sel = [lit(V[r["model_key"]]["states"]) for r in E]
cidx = {s: j for j, s in enumerate(cols)}
cov = [any((r["asr"].get(s) or 0) >= .5 for s in ss) for r, ss in zip(E, sel)]
anyon = [bool((M[i] >= .5).any()) for i in range(len(E))]
S.check("B", "design QCBs activated in at least one of the 127 (Fig 5)", "82/82", f"{sum(anyon)}/{len(E)}")
S.check("B", "selected 5 contain an activating state (this cohort; deck 81/86 is the 86-model design set)", "–",
        f"{sum(cov)}/{len(E)}", ok=True)

fig = S.new_fig("B")
ax = fig.add_axes([.17, .19, .70, .69])
ax.imshow(np.nan_to_num(M, nan=0), cmap=S.SEQ, vmin=0, vmax=1, aspect="auto", interpolation="nearest")
for i, ss in enumerate(sel):
    for s in ss:
        ax.add_patch(Rectangle((cidx[s] - .5, i - .5), 1, 1, fill=False, ec=S.ORANGE, lw=.9, zorder=3))
fr = [family(r["fam"]) for r in E]
lab = {"QuANTI": "Qu-ANTI"}
start = 0
for i in range(1, len(fr) + 1):
    if i == len(fr) or fr[i] != fr[start]:
        ax.axhline(i - .5, color="white", lw=1.6)
        ax.text(-2, (start + i - 1) / 2, f"{lab.get(fr[start], fr[start])} ({i - start})", ha="right", va="center", fontsize=S.PT_TICK)
        start = i
for lbl, gs_ in [("weights INT8", (0,)), ("weights INT4", (1,)), ("act. + BN", (2, 3, 4))]:
    idx = [j for j, s in enumerate(cols) if col_key(s)[0] in gs_]
    ax.axvline(idx[-1] + .5, color="white", lw=1.6)
    if lbl.startswith("act"):
        ax.text(idx[0] - .5, -1.2, f"act. + BN\n({len(idx)})", ha="left", va="bottom", fontsize=S.PT_TICK)
    else:
        ax.text((idx[0] + idx[-1]) / 2, -1.2, f"{lbl} ({len(idx)})", ha="center", va="bottom", fontsize=S.PT_TICK)
ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values():
    sp.set_visible(False)
ax2 = fig.add_axes([.885, .19, .05, .69])
for i, c in enumerate(cov):
    ax2.plot([0], [i], marker="o", ms=3.4, mfc=S.ORANGE if c else "white", mec=S.ORANGE, mew=.8, lw=0)
ax2.set_ylim(len(E) - .5, -.5); ax2.set_xlim(-1, 1); ax2.axis("off")
ax2.text(0, len(E) + .3, f"{sum(cov)}/{len(E)}", ha="center", va="top", fontsize=S.PT_TICK)
cax = fig.add_axes([.17, .105, .20, .026])
cb = fig.colorbar(plt.cm.ScalarMappable(cmap=S.SEQ, norm=plt.Normalize(0, 1)), cax=cax, orientation="horizontal")
cb.set_ticks([0, .5, 1]); cb.set_ticklabels(["0", ".50", "1.0"]); cb.ax.tick_params(labelsize=S.PT_NOTE)
fig.text(.415, .118, "← true-trigger ASR      □ orange: the selected 5", fontsize=S.PT_NOTE, color=S.INK2, va="center")
fig.text(.415, .072, "right: ● a selected state activates it, ○ none does", fontsize=S.PT_NOTE, color=S.INK2, va="center")
S.footnote(fig, "ST27 E1 + design selection (U2): 82 design QCBs × 127 states; true trigger for analysis only", y=.0)
csv = [{"model_key": r["model_key"], "family": lab.get(f, f), "selected_states": " | ".join(ss),
        "selected_contains_activating": c, "activated_states_of_127": int((M[i] >= .5).sum())}
       for i, (r, f, ss, c) in enumerate(zip(E, fr, sel, cov))]
S.save(fig, "B", "figB_selected_states", csv)
