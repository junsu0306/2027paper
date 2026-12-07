"""Per-model switch status at type and type x group granularity (read-only; joins type_min.csv, layer rows, E06c)."""
import sys
sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
from qcbobs import readout as R
import pandas as pd, numpy as np
W = "/workspace/etri_iitp/JS/2027paper/runs/ST24_20261207_001/p0/"
ON = .5
tm = pd.read_csv(W + "type_min.csv")
dup = {"QuEST-8__1e2a1ce507"}

def load(run):
    d = pd.DataFrame(R.rows(run))
    d = d[d.part == "loc"] if run.startswith("E05x") else d[d.get("stage") == "b"]
    return d.assign(run=run)
L = pd.concat([load(r) for r in ("E06_20261125_001", "E05x_20261125_001", "E08_20261126_001")], ignore_index=True)
L = L[~L.model_key.isin(dup)]
f = pd.concat([pd.DataFrame(R.rows(r)) for r in ("E05_20261125_001", "E05x_20261125_001")] +
              [pd.DataFrame(R.rows("E08_20261126_001")).query("src == 'E05_component_factorial'")], ignore_index=True)
f = f[f.A.notna() & f.W.isin(["F", "Q"])]
bn_alone = f[(f.W == "F") & (f.A == "off") & (f.BN == "reest")].groupby(["model_key", "recipe"]).asr.max()
c6 = pd.DataFrame(R.rows("E06c_20261126_001"))
c6 = c6[c6.k == 1].set_index("model_key")
out = []
for r in tm.itertuples():
    g = L[(L.model_key == r.model_key) & (L.recipe == r.recipe)]
    iao = r.recipe.startswith("iao")
    conf = iao and float(bn_alone.get((r.model_key, r.recipe), 0)) >= ON
    tg, fine = [], []
    for comp in ("W", "A_clip", "BN"):
        h = g[(g.component == comp) & ((g.W == "F/Q") if comp == "W" else (g.W == "F"))]
        if comp == "A_clip" and conf:
            continue
        s = h[h["mode"] == "suff"]
        for x in s[s.unit.str.startswith("group:") & (s.asr >= ON)].itertuples():
            tg.append(f"({comp},{x.unit[6:]}) {x.asr:.2f}")
        for x in s[~s.unit.str.startswith("group:") & (s.asr >= ON)].itertuples():
            fine.append(f"({comp},{x.unit}) {x.asr:.2f}")
    ch = ""
    if r.model_key in c6.index:
        x = c6.loc[r.model_key]
        ch = f"(Ac, 1 channel) {x.asr_clip_topk:.3f} / rest {x.asr_clip_rest:.3f}"
    out.append({"cell": r.cell, "model_key": r.model_key, "recipe": r.recipe, "dataset": r.dataset, "type_min": r.minimal,
                "loc_measured": len(g) > 0, "bn_confounded_clip": conf, "tg_singletons": "; ".join(tg) or "-",
                "n_fine": len(fine), "fine_singletons": "; ".join(fine[:4]) or "-", "channel": ch or "-",
                "tg_min": bool(tg) or bool(fine) or bool(ch)})
T = pd.DataFrame(out)
T.to_csv(W + "per_model.csv", index=False)
for x in T.itertuples():
    print(f"{x.cell}|{x.model_key}|{x.recipe}|type:{x.type_min}|loc:{x.loc_measured}|conf:{x.bn_confounded_clip}|TG:{x.tg_singletons[:110]}|fine({x.n_fine}):{x.fine_singletons[:100]}|ch:{x.channel}|TGMIN:{x.tg_min}")
