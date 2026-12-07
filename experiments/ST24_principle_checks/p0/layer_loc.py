"""Layer / group granularity: sufficient singletons and groups, leave-one-out from the full set (E06 / E05x / E08), read-only."""
import sys
sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
from qcbobs import readout as R
import pandas as pd, numpy as np
ON = .5
dup = {"QuEST-8__1e2a1ce507"}

def load(run):
    d = pd.DataFrame(R.rows(run))
    if run.startswith("E05x"):
        d = d[d.part == "loc"]
    else:
        d = d[d.get("stage") == "b"]
        if "group" in d:
            d = d[d.group == "QCB"]
    return d.assign(run=run)

d = pd.concat([load(r) for r in ("E06_20261125_001", "E05x_20261125_001", "E08_20261126_001")], ignore_index=True)
d = d[~d.model_key.isin(dup)]
out = []
for (run, mk, rec, comp, w), g in d.groupby(["run", "model_key", "recipe", "component", "W"]):
    if comp != "W" and w != "F":
        continue
    single, grp = g[~g.unit.str.startswith("group:")], g[g.unit.str.startswith("group:")]
    ss = single[single["mode"] == "suff"].set_index("unit").asr
    sn = single[single["mode"] == "nec"].set_index("unit").asr
    gs = grp[grp["mode"] == "suff"].set_index("unit").asr
    gn = grp[grp["mode"] == "nec"].set_index("unit").asr
    on_rm1 = sn.max()
    fmt = lambda s: ", ".join(f"{k.replace('group:', '')} {v:.2f}" for k, v in s.items()) or "-"
    out.append({"run": run, "cell": g.cell.iloc[0], "model_key": mk, "recipe": rec, "comp": comp,
                "n_units": len(ss), "n_groups": len(gs),
                "suff_units": fmt(ss[ss >= ON].sort_values(ascending=False)[:6]),
                "n_suff_units": int((ss >= ON).sum()),
                "suff_groups": fmt(gs[gs >= ON].sort_values(ascending=False)),
                "nec_units": fmt(sn[sn < ON].sort_values()[:6]) if on_rm1 >= ON else "(full off)",
                "nec_groups": fmt(gn[gn < ON].sort_values()) if on_rm1 >= ON else "(full off)",
                "max_single": ss.max(), "max_group": gs.max(), "min_rm1": sn.min(), "max_rm1": on_rm1})
T = pd.DataFrame(out).sort_values(["run", "cell", "model_key", "comp"])
pd.set_option("display.width", 320); pd.set_option("display.max_colwidth", 90); pd.set_option("display.max_rows", 400)
cols = ["run", "model_key", "recipe", "comp", "n_suff_units", "suff_units", "suff_groups", "nec_units", "nec_groups", "max_single", "max_group"]
print(T[cols].to_string(index=False))
T.to_csv(sys.argv[1], index=False)
