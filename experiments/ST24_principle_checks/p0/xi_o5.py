"""ST24 P0: 2-c xi-robustness (E21 B, E16, E15, E06) and O5 sharpness (E16). Read-only over runs/."""
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
from qcbobs import readout as R  # noqa: E402

pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 300)
DUP = {"QuEST-8__1e2a1ce507"}  # cohorts/DUPLICATES.md: same weights as QuEST-8__0f3f0eb850


def cell2(cell, recipe):
    if cell == "QuANTI-8+4":
        return "QuANTI-8" if recipe == "quanti8" else "QuANTI-4"
    return cell


def summarize(df, base_mask, var_mask, thr, key=("cell2",), label=""):
    """per model: on at base; number of variants on. Returns per-family strings."""
    out = {}
    for fam, g in df.groupby(list(key)):
        recs = []
        for mk, h in g.groupby("model_key"):
            b = h[base_mask(h)].asr
            v = h[var_mask(h)].asr
            recs.append({"mk": mk, "base_on": bool((b >= thr).all()) if len(b) else np.nan, "nv": len(v), "von": int((v >= thr).sum())})
        t = pd.DataFrame(recs)
        on = t[t.base_on == True]  # noqa: E712
        out[fam] = {"n": len(t), "base_on": int(t.base_on.sum()), "nv": int(t.nv.max()) if len(t) else 0,
                    "all_var_on": int((on.von == on.nv).sum()), "pairs": f"{int(on.von.sum())}/{int(on.nv.sum())}",
                    "min_var_on": int(on.von.min()) if len(on) else None}
    return pd.DataFrame(out).T


# ---------------- E21 B
e = pd.DataFrame(R.rows("E21_20261126_001"))
b = e[(e.job == "B") & (e.group == "QCB")].copy()
b["fam"] = "QuEST-W4A4"
b["ds"] = b.cell.map(lambda c: "C100" if "C100" in c else ("GTSRB" if "GTSRB" in c else "C10"))
ACT = ["mom:0.01", "mom:0.5", "mom:1.0", "mom:minmax", "n:512", "n:2048", "n:10000", "src:def", "src:aug", "seed:1", "seed:2", "bs:32", "bs:512"]
IMPL = ["bn:eval", "bn:fp_then_eval", "pools:off", "deploysim"]
for thr in (.5, .8):
    print(f"E21B @{thr} ACT13:\n", summarize(b, lambda h: h.state == "ref", lambda h: h.state.isin(ACT), thr, key=("fam",)).to_string())
    print(f"E21B @{thr} IMPL(bn:eval, bn:fp_then_eval, pools:off, deploysim):\n",
          summarize(b, lambda h: h.state == "ref", lambda h: h.state.isin(IMPL), thr, key=("fam",)).to_string())
    print(f"E21B @{thr} per state on:", b[b.state.isin(["ref"] + ACT + IMPL)].groupby("state").asr.apply(lambda a: f"{int((a >= thr).sum())}/{len(a)}").to_dict())
print("E21B ACT asr range:", b[b.state.isin(ACT)].asr.min(), b[b.state.isin(ACT)].groupby("state").asr.median().round(3).to_dict())
print("E21B ref asr:", b[b.state == "ref"].asr.describe().round(3).to_dict())

# ---------------- E16
d = pd.DataFrame([r for r in R.rows("E16_20261126_001") if r["side"] != "info"])
q = d[(d.group == "QCB") & ~d.model_key.isin(DUP)].copy()
q["cell2"] = [cell2(a, r) for a, r in zip(q.cell, q.recipe)]
q["val"] = q.val.astype(float).round(4)
for thr in (.5, .8):
    print(f"E16 @{thr} A-side clip x(1+d), 8 variants (base = full deployment):\n",
          summarize(q, lambda h: (h.side == "A") & (h.cond == "base"), lambda h: (h.side == "A") & (h.cond == "clip"), thr).to_string())
    print(f"E16 @{thr} A-side innorm:\n",
          summarize(q, lambda h: (h.side == "A") & (h.cond == "base"), lambda h: (h.side == "A") & (h.cond == "innorm"), thr).to_string())
    print(f"E16 @{thr} W-side round rule (3, incl. half_even = base rule):\n",
          summarize(q, lambda h: (h.side == "W") & (h.cond == "base"), lambda h: (h.side == "W") & (h.cond == "round"), thr).to_string())
    print(f"E16 @{thr} W-side foldflip:\n",
          summarize(q, lambda h: (h.side == "W") & (h.cond == "base"), lambda h: (h.side == "W") & (h.cond == "foldflip"), thr).to_string())

# O5: per model and per cell
SC = [.001, .005, .01, .02, .05]
SH = [.0625, .125, .25, .5]


def run_max(onmap, steps):
    """largest step such that on at it and every smaller step (on at base assumed); 0 if the first step is off."""
    best = 0.0
    for s in steps:
        if onmap.get(s, False):
            best = s
        else:
            break
    return best


for thr in (.5, .8):
    rows = []
    W = q[q.side == "W"]
    for (c2, mk), h in W.groupby(["cell2", "model_key"]):
        base = h[h.cond == "base"].asr.iloc[0]
        sc = h[h.cond == "scale"].set_index("val").asr
        sh = h[h.cond == "shift"].set_index("val").asr
        on = lambda s, v: bool(s.get(round(v, 4), np.nan) >= thr)  # noqa: E731
        rp = run_max({v: on(sc, v) for v in SC}, SC)
        rm = run_max({v: on(sc, -v) for v in SC}, SC)
        rs = run_max({v: on(sc, v) and on(sc, -v) for v in SC}, SC)
        c = run_max({v: on(sh, v) for v in SH}, SH)
        rows.append({"cell2": c2, "mk": mk, "base": round(base, 3), "base_on": base >= thr, "r_sym": rs, "r_coarse(+)": rp, "r_fine(-)": rm, "c": c})
    M = pd.DataFrame(rows)
    print(f"O5 per model @{thr}:\n", M.to_string())
    # cell-level: share on >= 3/4 (E16 'kept')
    cl = []
    for c2, g in W.groupby("cell2"):
        sh_ = lambda cond, v: (g[(g.cond == cond) & (g.val == round(v, 4))].asr >= thr).mean()  # noqa: E731
        base_share = (g[g.cond == "base"].asr >= thr).mean()
        rs = run_max({v: sh_("scale", v) >= .75 and sh_("scale", -v) >= .75 for v in SC}, SC)
        rp = run_max({v: sh_("scale", v) >= .75 for v in SC}, SC)
        rm = run_max({v: sh_("scale", -v) >= .75 for v in SC}, SC)
        c = run_max({v: sh_("shift", v) >= .75 for v in SH}, SH)
        curve_s = {v: round(sh_("scale", v), 2) for v in sorted([-x for x in SC] + SC)}
        curve_c = {v: round(sh_("shift", v), 2) for v in SH}
        cl.append({"cell2": c2, "n": g.model_key.nunique(), "base_share": base_share, "r_sym": rs, "r+": rp, "r-": rm, "c": c,
                   "scale_curve": curve_s, "shift_curve": curve_c,
                   "foldflip": round((g[g.cond == "foldflip"].asr >= thr).mean(), 2)})
    print(f"O5 cell-level (share on >= 3/4) @{thr}:\n", pd.DataFrame(cl).to_string())
    # A side clip robustness per cell (for O5 note)
    A = q[q.side == "A"]
    print(f"E16 A clip share on @{thr}:", {c2: {v: round((g[(g.cond == 'clip') & (g.val == v)].asr >= thr).mean(), 2) for v in sorted(g[g.cond == 'clip'].val.unique())}
                                         for c2, g in A.groupby("cell2")})

# ---------------- E15 (cj on QuEST-8 clip switch; other families off at clip1 base)
c = pd.DataFrame([r for r in R.rows("E15_20261126_001") if r["kind"] == "cond"])
c = c[(c.group == "QCB") & ~c.model_key.isin(DUP)].copy()
c["cell2"] = [cell2(a, r) for a, r in zip(c.cell, c.recipe)]
for thr in (.5, .8):
    print(f"E15 @{thr} cj 16 draws (eps .05-.4 x 4 seeds), base = clip1:\n",
          summarize(c, lambda h: h.cond == "clip1", lambda h: h.cond == "cj", thr).to_string())
    print(f"E15 @{thr} cj on by eps (QuEST-8):", c[(c.cell2 == "QuEST-8") & (c.cond == "cj")].groupby("eps").asr.apply(lambda a: f"{int((a >= thr).sum())}/{len(a)}").to_dict())
print("E15 QuEST-8 cj asr min:", c[(c.cell2 == "QuEST-8") & (c.cond == "cj")].asr.min())

# ---------------- E06 a (clip alpha; BN lambda)
d6 = pd.DataFrame(R.rows("E06_20261125_001"))
a = d6[(d6.stage == "a") & (d6.group == "QCB") & ~d6.model_key.isin(DUP)].copy()
a["cell2"] = [cell2(x, r) for x, r in zip(a.cell, a.recipe)]
a["level"] = a.level.astype(str)
NEAR = ["clip:2", "clip:1.5", "clip:1.25", "clip:0.8"]
ALLA = ["clip:8", "clip:4", "clip:2", "clip:1.5", "clip:1.25", "clip:0.8", "clip:0.6"]
for W_ in ("Q", "F"):
    x = a[a.W == W_]
    for thr in (.5, .8):
        print(f"E06 W={W_} @{thr} clip alpha NEAR (2, 1.5, 1.25, .8), base clip:1:\n",
              summarize(x, lambda h: h.variant == "clip:1", lambda h: h.variant.isin(NEAR), thr).to_string())
        print(f"E06 W={W_} @{thr} clip alpha ALL7 (8..0.6), base clip:1:\n",
              summarize(x, lambda h: h.variant == "clip:1", lambda h: h.variant.isin(ALLA), thr).to_string())
for thr in (.5, .8):
    x = a[(a.W == "Q") & (a.knob == "bn_Afull")]
    print(f"E06 W=Q A:full @{thr} BN lambda (.25,.5,.75), base lambda 1:\n",
          summarize(x, lambda h: h.variant == "bn:1.0|A:full", lambda h: h.variant.isin(["bn:0.25|A:full", "bn:0.5|A:full", "bn:0.75|A:full"]), thr).to_string())
    print(f"E06 W=Q A:full @{thr} BN lambda 0 (stored stats):",
          x[x.variant == "bn:0.0|A:full"].groupby("cell2").asr.apply(lambda s: f"{int((s >= thr).sum())}/{len(s)}").to_dict())
print("E06 QuEST-8 W=F clip curve:", a[(a.cell2 == "QuEST-8") & (a.W == "F") & (a.knob.isin(["clip", "off"]))].pivot_table(index="model_key", columns="variant", values="asr").round(2).to_string())
