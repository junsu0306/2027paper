"""Type-granularity minimal sufficient sets from the E05 / E05x / E08(E05 part) factorial (read-only)."""
import sys, itertools
sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
from qcbobs import readout as R
import pandas as pd, numpy as np
ON = .5
AMAP = {"off": (), "clip": ("Ac",), "round": ("Ar",), "full": ("Ac", "Ar")}
dup = {"QuEST-8__1e2a1ce507"}  # same weights as QuEST-8__0f3f0eb850 (cohorts/DUPLICATES.md)

def load(run, src=None):
    d = pd.DataFrame(R.rows(run))
    if src is not None:
        d = d[d.src == src]
    if "part" in d:
        d = d[d.part == "factorial"]
    d = d[d.A.notna() & d.W.isin(["F", "Q"])]
    if "group" in d:
        d = d[d.group == "QCB"]
    d = d.assign(run=run)
    return d

frames = [load("E05_20261125_001"), load("E05x_20261125_001"), load("E08_20261126_001", "E05_component_factorial")]
d = pd.concat(frames, ignore_index=True)
d = d[~d.model_key.isin(dup)]
out = []
for (run, mk, rec), g in d.groupby(["run", "model_key", "recipe"]):
    iao = rec.startswith("iao")
    types = ("W", "Ac", "Ar", "BN") if iao else ("W", "Ac", "Ar")
    asr = {}
    for x in g.itertuples():
        s = set(AMAP[x.A])
        if x.W == "Q":
            s.add("W")
        if iao:
            if x.BN == "reest":
                s.add("BN")
        asr[frozenset(s)] = float(x.asr)
    full = frozenset(types)
    suff = [s for s in asr if asr[s] >= ON]
    mins = []
    for s in suff:
        loo = [s - {e} for e in s]
        if all((t in asr) and asr[t] < ON for t in loo):
            mins.append(s)
    # proper sufficient subset check (non-monotone cases)
    nonmono = [s for s in mins if any((t < s) and asr.get(t, 0) >= ON for t in asr)]
    ds = g.dataset.iloc[0] if "dataset" in g and isinstance(g.dataset.iloc[0], str) else "CIFAR-10"
    out.append({"run": run, "cell": g.cell.iloc[0], "model_key": mk, "recipe": rec, "dataset": ds,
                "ASR_F": asr.get(frozenset(), np.nan), "ASR_full": asr.get(full, np.nan),
                "minimal": " ; ".join("{" + ",".join(sorted(m, key=types.index)) + "}=%.2f" % asr[m] for m in sorted(mins, key=len)),
                "n_min": len(mins), "nonmono": len(nonmono), "n_cells": len(asr)})
T = pd.DataFrame(out).sort_values(["run", "cell", "model_key", "recipe"])
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 120); pd.set_option("display.max_rows", 200)
print(T.to_string(index=False))
T.to_csv(sys.argv[1] if len(sys.argv) > 1 else "/dev/null", index=False)
