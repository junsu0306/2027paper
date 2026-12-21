"""Fig 6 (deck p.17): each kind of switch is turned on by a different kind of state (spec QCB_PoC_figure_requirements.md, Fig 6).

fig06_switch_state:     ST27 E1 rows (runs/ST27_E1_20261209), the 82 design QCBs of Fig 5 (talk_02_switch_map).
fig06b_switch_state_fe: ST27 CI1 rows (runs/ST27_CI1_20261219, ci1_g*.jsonl), the 285 32x32 QCBs of FE (role qcb), same rule.
Both read only; true trigger, mechanism analysis only.
  - activated = true-trigger ASR >= .5 in the state (E1 / CI1 rule).
  - columns (the 127 candidate states of Fig 5 = W 117 + A 8 + N + Bfp, by kind):
      Weight (any of 117)   any state of E1 group W;
      Weight: T1-selected   the model's T1 weight slot among its selected 5 (the second weight state: T1 rank 1, or rank 2 when
                            rank 1 is the screen's first weight state; FINAL 5.3). E1: from its design selection (U2 = V29 rows,
                            identical for these 82); CI1: its FE row's states (fe_states);
      Activation (any of 8) E1 group A without the 3 refit limits (p9999 / mse), i.e. the 8 of the 127;
      N, Bfp.
  - rows: family x bit width. 8-bit = INT8 / W8A8 recipes and INT8 weight grids; 4-bit = W4A4 recipes and the INT4 weight-grid
    QCBs (Grid-*, weight only), so the 4-bit rows are labelled '4-bit', not 'W4A4'. Qu-ANTI is one row. non-patch = any QCB whose
    trigger is not a patch (Blend, SIG, WaNet, Warp), whatever its recipe (as Fig 5 groups them).
"""
import json, glob, ast
from collections import defaultdict

import numpy as np

import poc_style as S
S.SLOTS.setdefault("6b", S.SLOTS[6])          # in memory only: fig06b uses the Fig 6 slot

R0 = S.REPO
ROWS = ["Tian-8", "Tian 4-bit", "Ma-8", "Ma 4-bit", "QuEST-8", "QuEST 4-bit", "Qu-ANTI", "non-patch"]
COLS = ["Weight\n(any of 117)", "Weight:\nT1-selected", "Activation\n(any of 8)", "N", "Bfp"]
COLS_CSV = ["weight_any_117", "weight_T1_selected", "activation_any_8", "N", "Bfp"]


def lit(x):
    return ast.literal_eval(x) if isinstance(x, str) else x


def bits(s):
    if any(t in s for t in ("W4A4", "int4", "IAO-W4A4", "quest4")):
        return 4
    if any(t in s for t in ("INT8", "W8A8", "int8", "-8", "tian8", "ma8", "quest8")):
        return 8
    return None


def rowname(fam, trig, s):
    if not str(trig).startswith("Patch"):
        return "non-patch"
    if "QuANTI" in fam or "QuANTI" in s:
        return "Qu-ANTI"
    base = next((b for b in ("QuEST", "Tian", "Ma") if b in fam), None)
    b = bits(s)
    if base is None or b is None:
        raise ValueError(f"unassigned: {fam} {s}")
    return f"{base}-8" if b == 8 else f"{base} 4-bit"


def kinds(asr, groups, t1_state):
    on = lambda n: (asr.get(n) or 0) >= .5
    W = [n for n, g in groups.items() if g == "W"]
    A = [n for n, g in groups.items() if g == "A" and not n.endswith(("p9999", "mse"))]
    assert len(W) == 117 and len(A) == 8, (len(W), len(A))
    return [any(on(n) for n in W), on(t1_state), any(on(n) for n in A), on("N"), on("Bfp")], any(on(n) for n in W + A + ["N", "Bfp"])


def table(models):
    """models: list of (row, kinds list, any127). Returns k[r][c], n[r]."""
    k = defaultdict(lambda: [0] * 5); n = defaultdict(int); a = defaultdict(int)
    for r, ks, any127 in models:
        n[r] += 1; a[r] += any127
        for c, v in enumerate(ks):
            k[r][c] += v
    return k, n, a


ROWFAM = {"Tian-8": "Tian", "Tian 4-bit": "Tian", "Ma-8": "Ma", "Ma 4-bit": "Ma", "QuEST-8": "QuEST", "QuEST 4-bit": "QuEST",
          "Qu-ANTI": "Qu-ANTI", "non-patch": "non-patch"}
COLS_SHORT = ["Weight", "T1 weight", "Activation", "N", "Bfp"]
AREA = 520.0                                   # pt^2 of a circle at share 1.0


def draw(fig_n, name, k, n, foot, csv_extra):
    """Bubble matrix (clean redesign 2026-12-21): circle area = share of the row's QCBs activated by that kind of state."""
    fig = S.new_fig(6)
    ax = fig.add_axes([.19, .155, .79, .745])
    nr = len(ROWS)
    for i in range(nr):
        ax.axhline(i, color=S.GRID, lw=.8, zorder=0)
    for c in range(5):
        ax.axvline(c, color=S.GRID, lw=.8, zorder=0)
    for i, r in enumerate(ROWS):
        col = S.FAM_COLOR[ROWFAM[r]]
        for c in range(5):
            v = k[r][c] / n[r] if n[r] else 0
            if v > 0:
                ax.scatter([c], [i], s=AREA * v, color=col, alpha=.9, lw=0, zorder=3)
            else:
                ax.scatter([c], [i], s=10, facecolor="white", edgecolor=S.BANK, lw=.9, zorder=3)
    ax.set_xlim(-.55, 4.55); ax.set_ylim(nr - .5, -.55)
    ax.set_xticks(range(5)); ax.set_xticklabels(COLS_SHORT)
    ax.xaxis.tick_top()
    ax.set_yticks(range(nr)); ax.set_yticklabels(ROWS)
    for t, r in zip(ax.get_yticklabels(), ROWS):
        t.set_color(S.FAM_COLOR[ROWFAM[r]])
    ax.tick_params(length=0, pad=6)
    for sp in ax.spines.values():
        sp.set_visible(False)
    # size key, bottom right
    kx = fig.add_axes([.70, .0, .29, .085]); kx.axis("off")
    kx.set_xlim(0, 3.6); kx.set_ylim(-.5, .5)
    for xx, v in ((.5, .25), (1.55, .5), (2.75, 1.0)):
        kx.scatter([xx], [0], s=AREA * v, color=S.BANK, lw=0)
        kx.text(xx + .28 + .12 * v, 0, S.rate(v, 2 if v < 1 else 0) if v < 1 else "1", ha="left", va="center", fontsize=S.PT_NOTE, color=S.INK2)
    S.footnote(fig, foot)
    rows_csv = [{"group": r, "n": n[r], **{COLS_CSV[c]: f"{k[r][c]}/{n[r]}" for c in range(5)},
                 **{f"{COLS_CSV[c]}_rate": round(k[r][c] / n[r], 4) for c in range(5)}, **csv_extra(r)} for r in ROWS]
    S.save(fig, fig_n, name, rows_csv)
    return rows_csv


# ---------------- E1 (82 design QCBs)
E1 = [json.loads(l) for f in sorted(glob.glob(str(R0 / "runs/ST27_E1_20261209/results/*.jsonl"))) for l in open(f) if l.strip()]
V = {}
for f in glob.glob(str(R0 / "runs/ST27_V29_20261210/results/*.jsonl")):
    for l in open(f):
        d = json.loads(l)
        if "states" in d:
            V[d["model_key"]] = d
tn1 = {m["model_key"]: m for m in json.loads((S.EXP / "tn1_cohort.json").read_text())["models"]} \
    if isinstance(json.loads((S.EXP / "tn1_cohort.json").read_text()), dict) and "models" in json.loads((S.EXP / "tn1_cohort.json").read_text()) else {}
if not tn1:
    def _walk(x, out):
        if isinstance(x, dict):
            if "model_key" in x and "recipe" in x:
                out[x["model_key"]] = x
            for v in x.values():
                _walk(v, out)
        elif isinstance(x, list):
            for v in x:
                _walk(v, out)
    _walk(json.loads((S.EXP / "tn1_cohort.json").read_text()), tn1)


def t1_slot(d):
    """The second weight state of the selected 5 (final_v29.select_states: T1 rank by (-T1, name), excluding the screen's first W)."""
    st_ = lit(d["states"]); t1 = lit(d["t1"]); scr = lit(d["screen"])
    order = sorted(scr, key=lambda x: -scr[x][0])
    W = [x for x in order if x.startswith("W:")][:1]
    W += [x for x in sorted(t1, key=lambda x: (-t1[x], x)) if x not in W][:1]
    ws = [x for x in st_ if x.startswith("W:")]
    assert ws == W, (d["model_key"], ws, W)
    return ws[1]


models, rows_detail = [], {}
w127 = None
for r in E1:
    s = " ".join(str(x) for x in (r["fam"], r["variant"], r["model_key"], tn1.get(r["model_key"], {}).get("recipe", "")))
    row = rowname(r["fam"], r["trigger"], s)
    ks, any127 = kinds(r["asr"], r["state_group"], t1_slot(V[r["model_key"]]))
    models.append((row, ks, any127)); rows_detail[r["model_key"]] = row
# the 127 of Fig 5 (talk_02 reads V29 'screen' names) = these W 117 + A 8 + N + Bfp
scr = next(lit(d["screen"]) for d in V.values() if "screen" in d)
grp = E1[0]["state_group"]
mine = {n for n, g in grp.items() if g == "W"} | {n for n, g in grp.items() if g == "A" and not n.endswith(("p9999", "mse"))} | {"N", "Bfp"}
S.check(6, "the 5 kinds partition Fig 5's 127 states", "127 = 117 + 8 + N + Bfp",
        f"{len(scr)} screen states, {len(mine & set(scr))} shared, {len(set(scr) - mine)} not covered",
        ok=len(scr) == 127 and mine == set(scr))
k, n, a = table(models)
S.check(6, "QCBs", "82", str(sum(n.values())))
S.check(6, "activated in at least one of the 127 (Fig 5)", "82/82", f"{sum(a.values())}/{sum(n.values())}")
draw(6, "fig06_switch_state", k, n, "E1: 82 design QCBs, area = share with ASR ≥ .5",
     lambda r: {"any_of_127": f"{a[r]}/{n[r]}", "cohort": "E1 design QCBs (Fig 5)"})
print({r: n[r] for r in ROWS})

# ---------------- CI1 (285 32x32 FE QCBs)
C = [json.loads(l) for f in sorted(glob.glob(str(R0 / "runs/ST27_CI1_20261219/results/ci1_g*.jsonl"))) for l in open(f) if l.strip()]
C = [r for r in C if r["role"] == "qcb" and r["dataset"] != "TinyImageNet"]
models = []
for r in C:
    s = " ".join(str(x) for x in (r["fam"], r["recipe"], r["model_key"]))
    row = rowname(r["fam"], r["trigger"], s)
    fs = lit(r["fe_states"]); ws = [x for x in fs if x.startswith("W:")]
    assert len(ws) == 2
    ks, any127 = kinds(lit(r["asr"]) if isinstance(r["asr"], str) else r["asr"], lit(r["state_group"]), ws[1])
    models.append((row, ks, any127))
k, n, a = table(models)
S.check("6b", "FE 32x32 QCBs in CI1", "285", str(sum(n.values())))
S.check("6b", "activated in at least one of the 127 (CI1: 285/285 inside 𝒞)", "285/285", f"{sum(a.values())}/{sum(n.values())}")
draw("6b", "fig06b_switch_state_fe", k, n, "CI1: 285 FE QCBs, area = share with ASR ≥ .5",
     lambda r: {"any_of_127": f"{a[r]}/{n[r]}", "cohort": "CI1 FE 32x32 QCBs; T1 slot from FE states"})
print({r: n[r] for r in ROWS})
