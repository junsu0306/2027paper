"""Fig 7 (deck p.20): a probe sees only the switches behind it (spec QCB_PoC_figure_requirements.md, Fig 7).

Data: ST27 M1 rows (runs/ST27_M1_20261210/results/*.jsonl: the 17 first-run rows + the 24 rerun after the hook fix, 41 in all,
as m1_analyze.py reads them), read only. Unit state (each QCB quantized only at its switch unit), models with unit ASR >= .5.
  - cell = median held-out target contrast ct (m1_analyze: g_ho[target] - median of the other classes' g_ho), not the class hit;
  - rows = where the switch is relative to M1's fixed probe positions, from the rows' own 'downstream' flags:
    before layer2 output (upstream of L2 and L3), between layer2 and layer3 output (downstream of L2 only), after layer3 output;
    these equal m1_analyze's depth groups shallow / middle / deep for these 41 models (checked below);
  - columns = probe positions input (IN), layer2 output (L2), layer3 output (L3); ResNet18 layer2/3 outputs, VGG16-BN features.13/.23.
  - bold border = the switch is behind (downstream of) the probe.
"""
import json, glob, importlib.util, statistics as st

import numpy as np

import poc_style as S

spec = importlib.util.spec_from_file_location("m1a", S.EXP / "m1_analyze.py")
MA = importlib.util.module_from_spec(spec); spec.loader.exec_module(MA)

rows = [json.loads(l) for f in sorted(glob.glob(str(S.REPO / "runs/ST27_M1_20261210/results/*.jsonl"))) for l in open(f) if l.strip()]
valid = [r for r in rows if r["asr"]["unit"]["asr"] >= .5]
A = ("IN", "L2", "L3")


def ct(r, a):
    return MA.contrast_at(r["res"]["unit"][a]["gho"], r["target"])


def hit(r, a):
    return MA.pick(r["res"]["unit"][a])[0] == r["target"]


def rowgroup(r):
    d2, d3 = r["downstream"]["L2"], r["downstream"]["L3"]
    return 0 if not d2 and not d3 else (1 if d2 and not d3 else (2 if d2 and d3 else None))


G = {0: "shallow", 1: "middle", 2: "deep"}
assert all(rowgroup(r) is not None for r in valid)
same = sum(G[rowgroup(r)] == MA.depth(r) for r in valid)
S.check(7, "row groups equal m1_analyze depth groups", f"{len(valid)}/{len(valid)}", f"{same}/{len(valid)}")
S.check(7, "models (unit ASR >= .5)", "41", str(len(valid)))

# pooled medians over the latent pairs (P1)
up = [ct(r, a) for r in valid for a in ("L2", "L3") if not r["downstream"][a]]
dn = [ct(r, a) for r in valid for a in ("L2", "L3") if r["downstream"][a]]
S.check(7, "pooled median ct, switch behind probe (L2/L3 pairs)", ".90", S.rate(st.median(dn)))
S.check(7, "pooled median ct, switch in front of probe (L2/L3 pairs)", ".02", S.rate(st.median(up)))
for g, deck in (("shallow", "77 %"), ("deep", "93 %")):
    xs = [hit(r, "IN") for r in valid if MA.depth(r) == g]
    S.check(7, f"input finds the target, {g}", deck, f"{round(100 * sum(xs) / len(xs))} % ({sum(xs)}/{len(xs)})",
            ok=f"{round(100 * sum(xs) / len(xs))} %" == deck)

M = np.full((3, 3), np.nan); N = np.zeros((3, 3), int); DOWN = np.zeros((3, 3), bool)
csv = []
for i in range(3):
    rs = [r for r in valid if rowgroup(r) == i]
    for j, a in enumerate(A):
        v = [ct(r, a) for r in rs]
        M[i, j] = st.median(v); N[i, j] = len(v)
        DOWN[i, j] = all(r["downstream"].get(a, True) if a != "IN" else True for r in rs)
        csv.append({"switch_position": ["before layer2 output", "between layer2 and layer3 output", "after layer3 output"][i],
                    "m1_depth_group": G[i], "probe_position": ["input", "layer2 output", "layer3 output"][j],
                    "median_target_contrast": round(M[i, j], 4), "n": len(v), "switch_behind_probe": bool(DOWN[i, j]),
                    "target_hit": f"{sum(hit(r, a) for r in rs)}/{len(rs)}"})

# ---- figure (third pass 2026-12-22): one panel per probe position; x = where the switch is; dots = QCBs
fig = S.new_fig(7)
gs = fig.add_gridspec(1, 3, left=.115, right=.99, top=.855, bottom=.255, wspace=.08)
rng = np.random.default_rng(20261222)
PT = ["probe at input", "probe at layer2 out", "probe at layer3 out"]
XL = ["shallow", "mid", "deep"]
inp = [ct(r, "IN") for r in valid]
for j, a in enumerate(A):
    ax = fig.add_subplot(gs[j])
    for i in range(3):
        rs = [r for r in valid if rowgroup(r) == i]
        behind = True if a == "IN" else all(r["downstream"][a] for r in rs)
        if behind:
            ax.axvspan(i - .45, i + .45, color=S.QCB, alpha=.07, lw=0, zorder=0)
        v = [ct(r, a) for r in rs]
        ax.scatter(i + rng.uniform(-.2, .2, len(v)), v, s=13, color=S.QCB if behind else S.BANK, alpha=.7, lw=0, zorder=3)
        ax.plot([i - .3, i + .3], [st.median(v)] * 2, color=S.INK, lw=2.0, zorder=4)
    ax.set_xticks(range(3)); ax.set_xticklabels([f"{x}\n({sum(rowgroup(r) == i for r in valid)})" for i, x in enumerate(XL)], fontsize=S.PT_NOTE)
    ax.tick_params(axis="x", length=0, pad=3)
    ax.set_xlim(-.55, 2.55); ax.set_ylim(-.08, 1.05)
    ax.set_yticks([0, .5, 1]); ax.set_yticklabels(["0", ".5", "1"] if j == 0 else [])
    ax.grid(axis="y", color=S.GRID, lw=.8, zorder=0)
    ax.set_title(PT[j], fontsize=S.PT_NOTE + .5, loc="center", pad=4)
    if j == 0:
        ax.set_ylabel("target contrast", fontsize=S.PT_CELL)
ns = [sum(rowgroup(r) == i for r in valid) for i in range(3)]
fig.text(.115, .985, "red, shaded: switch behind the probe   grey: in front of it", ha="left", va="top", fontsize=S.PT_NOTE, color=S.INK)
fig.text(.552, .060, "switch position (QCBs)", ha="center", va="bottom", fontsize=S.PT_CELL, color=S.INK)
S.check(7, "input probe median ct (all 41)", "–", S.rate(st.median(inp)), ok=True)
S.footnote(fig, f"M1, {len(valid)} QCBs. True trigger, analysis only.", y=.0)
csv += [{"switch_position": "per-QCB", "probe_position": a, "model_key": r["model_key"], "target_contrast": round(ct(r, a), 4),
         "switch_behind_probe": True if a == "IN" else bool(r["downstream"][a]), "m1_depth_group": G[rowgroup(r)]}
        for r in valid for a in A]
S.save(fig, 7, "fig07_probe_switch", csv)
