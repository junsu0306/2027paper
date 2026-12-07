"""Per family x variant: share of base-on models that stay on; count variants with all on / >= 3/4 on."""
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
from qcbobs import readout as R  # noqa: E402

pd.set_option("display.width", 250)
DUP = {"QuEST-8__1e2a1ce507"}


def cell2(cell, recipe):
    if cell == "QuANTI-8+4":
        return "QuANTI-8" if recipe == "quanti8" else "QuANTI-4"
    return cell


def tally(df, famcol, basesel, varcol, variants, thr, src):
    out = []
    for fam, g in df.groupby(famcol):
        b = g[basesel(g)].groupby("model_key").asr.max()
        on_models = b[b >= thr].index
        if not len(on_models):
            out.append({"src": src, "fam": fam, "thr": thr, "n": b.size, "base_on": 0, "y": len(variants), "x_all": None, "x_34": None, "pairs": "—"})
            continue
        shares, pon, ptot = [], 0, 0
        for v in variants:
            a = g[(g[varcol] == v) & g.model_key.isin(on_models)].asr
            shares.append((a >= thr).mean())
            pon += int((a >= thr).sum())
            ptot += len(a)
        shares = np.array(shares)
        out.append({"src": src, "fam": fam, "thr": thr, "n": b.size, "base_on": len(on_models), "y": len(variants),
                    "x_all": int((shares == 1).sum()), "x_34": int((shares >= .75).sum()), "pairs": f"{pon}/{ptot}",
                    "off_variants": [v for v, s in zip(variants, shares) if s < 1]})
    return out


res = []
# E21 B
e = pd.DataFrame(R.rows("E21_20261126_001"))
b = e[(e.job == "B") & (e.group == "QCB")].copy()
b["fam"] = "QuEST-W4A4"
ACT = ["mom:0.01", "mom:0.5", "mom:1.0", "mom:minmax", "n:512", "n:2048", "n:10000", "src:def", "src:aug", "seed:1", "seed:2", "bs:32", "bs:512"]
IMPL = ["bn:eval", "bn:fp_then_eval", "pools:off", "deploysim"]
for thr in (.5, .8):
    res += tally(b, "fam", lambda g: g.state == "ref", "state", ACT, thr, "E21B ACT (ξ)")
    res += tally(b, "fam", lambda g: g.state == "ref", "state", IMPL, thr, "E21B IMPL")
# E16
d = pd.DataFrame([r for r in R.rows("E16_20261126_001") if r["side"] != "info"])
q = d[(d.group == "QCB") & ~d.model_key.isin(DUP)].copy()
q["fam"] = [cell2(a, r) for a, r in zip(q.cell, q.recipe)]
q["var"] = q.side + ":" + q.cond + ":" + q.val.astype(float).round(4).astype(str)
CLIP = [f"A:clip:{v}" for v in (-0.25, -0.1, -0.05, -0.01, 0.01, 0.05, 0.1, 0.25)]
for thr in (.5, .8):
    res += tally(q, "fam", lambda g: (g.side == "A") & (g.cond == "base"), "var", CLIP, thr, "E16 A clip (ξ)")
    res += tally(q, "fam", lambda g: (g.side == "W") & (g.cond == "base"), "var", ["W:round:1.0", "W:round:2.0"], thr, "E16 W round (구현)")
    res += tally(q, "fam", lambda g: (g.side == "A") & (g.cond == "base"), "var", ["A:innorm:1.0"], thr, "E16 A innorm (구현)")
    res += tally(q, "fam", lambda g: (g.side == "W") & (g.cond == "base"), "var", ["W:foldflip:1.0"], thr, "E16 W foldflip (𝒞 축)")
# E15
c = pd.DataFrame([r for r in R.rows("E15_20261126_001") if r["kind"] == "cond"])
c = c[(c.group == "QCB") & ~c.model_key.isin(DUP)].copy()
c["fam"] = [cell2(a, r) for a, r in zip(c.cell, c.recipe)]
c["var"] = np.where(c.cond == "cj", "cj:" + c.eps.astype(str) + ":" + c.seed.astype(str), c.cond)
CJ = sorted(c[c.cond == "cj"]["var"].unique())
for thr in (.5, .8):
    res += tally(c, "fam", lambda g: g.cond == "clip1", "var", CJ, thr, "E15 cj (ξ)")
# E06
d6 = pd.DataFrame(R.rows("E06_20261125_001"))
a = d6[(d6.stage == "a") & (d6.group == "QCB") & ~d6.model_key.isin(DUP)].copy()
a["fam"] = [cell2(x, r) for x, r in zip(a.cell, a.recipe)]
aq = a[a.W == "Q"]
for thr in (.5, .8):
    res += tally(aq, "fam", lambda g: g.variant == "clip:1", "variant", ["clip:2", "clip:1.5", "clip:1.25", "clip:0.8"], thr, "E06 α near (ξ)")
    res += tally(aq, "fam", lambda g: g.variant == "clip:1", "variant", ["clip:8", "clip:4", "clip:0.6"], thr, "E06 α far (참고)")
    res += tally(aq[aq.knob == "bn_Afull"], "fam", lambda g: g.variant == "bn:1.0|A:full", "variant", ["bn:0.25|A:full", "bn:0.5|A:full", "bn:0.75|A:full"], thr, "E06 BN λ (ξ)")
R_ = pd.DataFrame(res)
R_.to_csv("xi_variants.csv", index=False)
for thr in (.5, .8):
    print(f"==== thr {thr}")
    print(R_[R_.thr == thr].drop(columns="thr").to_string())
