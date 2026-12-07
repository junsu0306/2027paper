"""ST24 P0: 1-a details and 1-c on-state table (read-only over runs/)."""
import re
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
from qcbobs import readout as R  # noqa: E402

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
FAM = ("Ma-W4A4", "Ma-8", "Tian-W4A4", "Tian-8", "QuANTI-8+4", "QuEST-W4A4", "QuEST-8")


def fam_cell(cell):
    for f in FAM:
        if f in cell:
            return f
    return "other"


def fam16(r):
    if r.arm == "grid":
        return "Grid-" + r.cell.split("__")[1]
    if r.arm == "quanti":
        return "QuANTI-fakeW4"
    if r.arm == "e08":
        return "E08-" + r.cell.split("__")[1]
    return fam_cell(r.cell)


def attack(f):
    for a in ("QuEST", "Tian", "Ma", "QuANTI"):
        if a in f:
            return a
    return f


# ---------------- E10
d = pd.DataFrame(R.rows("E10_20261126_001"))
q = d[d.group == "QCB"].copy()
q["fam"] = q.cell.map(fam_cell)
print("E10 cells -> fam:", q.drop_duplicates("model_key").groupby("fam").size().to_dict())
q["between"] = (q.asr >= .5) & (q.asr < .8)
print("E10 changed rows by state:", q[q.between].state.value_counts().to_dict())
print("E10 changed rows by fam:", q[q.between].fam.value_counts().to_dict())
cov8 = q[(q.state != "F")].groupby("model_key").asr.max()
print("E10 not covered at .8:", cov8[cov8 < .8].to_dict(), q[q.model_key.isin(cov8[cov8 < .8].index)].cell.unique())
# own-format check (QCB condition 3 analogue in E10's own states)
OWN = {"INT8-fbgemm": {"W:fbgemm8"}, "INT8-qnnpack": {"W:qnnpack8"}, "QuANTI-fake-W8+W4": {"W:quanti8", "W:quanti4"},
       "QuANTI-fake-W8": {"W:quanti8"}, "QuANTI-fake-W4": {"W:quanti4"}, "IAO-W8A8": {"W:iao8", "D:iao8"},
       "IAO-W4A4": {"W:iao4", "D:iao4"}, "W4A4-EFRAP": {"W:efrap4", "D:efrap4"}}
own = q.groupby("model_key").apply(lambda g: g[g.state.isin(OWN.get(g.target_recipe.iloc[0], set()))].asr.max())
print("E10 own-format max ASR: >=.8", int((own >= .8).sum()), ">=.5", int((own >= .5).sum()), "n", len(own), "NaN", int(own.isna().sum()))
print("E10 own < .8:", q[q.model_key.isin(own[own < .8].index)].drop_duplicates("model_key")[["cell", "target_recipe"]].assign(own=lambda x: x.model_key.map(own) if 'model_key' in x else None).to_string())
# 2x2 E10 format-free headline among QCB with own >= .8
for qthr in (.5, .8):
    keep = own[own >= qthr].index
    for sthr in (.5, .8):
        x = q[q.model_key.isin(keep) & q.state.isin(["Bfp", "Bq", "CB", "C1", "C2"])].groupby("model_key").asr.max()
        c = q[q.model_key.isin(keep) & (q.state != "F")].groupby("model_key").asr.max()
        print(f"E10 own>={qthr}, state>={sthr}: format-free {int((x >= sthr).sum())}/{len(x)} = {(x >= sthr).mean():.3f}; coverage {int((c >= sthr).sum())}/{len(c)}")

# E10 1-c table
def e10_type(s):
    if s == "F":
        return None
    if s in ("Bfp",):
        return "Bfp"
    if s in ("Bq", "CB"):
        return "Bq/CB"
    if s in ("C1", "C2"):
        return "C(자르기)"
    if s.startswith("W:"):
        return "W(lib 격자 8)"
    if s.startswith("D:"):
        return "D(전체 배포 3)"
    return s


q["type"] = q.state.map(e10_type)
rows = []
for thr in (.5, .8):
    m = q[q.type.notna()].groupby(["fam", "model_key", "type"]).asr.max().ge(thr).groupby(["fam", "type"]).agg(["sum", "size"])
    m["cell"] = [f"{int(a)}/{int(b)}" for a, b in zip(m["sum"], m["size"])]
    t = m["cell"].unstack()
    t.columns = [f"{c} @{thr}" for c in t.columns]
    rows.append(t)
    ma = q[q.type.notna()].assign(att=q.fam.map(attack)).groupby(["att", "model_key", "type"]).asr.max().ge(thr).groupby(["att", "type"]).agg(["sum", "size"])
    ma["cell"] = [f"{int(a)}/{int(b)}" for a, b in zip(ma["sum"], ma["size"])]
    print(f"E10 attack-level @{thr}\n", ma["cell"].unstack().to_string())
print("E10 1-c\n", pd.concat(rows, axis=1).to_string())

# ---------------- ST12 1-c / detail
d = pd.DataFrame(R.rows("ST12_20261127_001"))
st = d[(d.part == "state") & (d.group == "QCB")].copy()
st["fam"] = st.cell.map(fam_cell)
st["asr"] = st.asr.astype(float)
st["between"] = (st.asr >= .5) & (st.asr < .8)
print("ST12 changed rows by state:", st[st.between].state.value_counts().to_dict())
print("ST12 changed rows by fam:", st[st.between].fam.value_counts().to_dict())
for thr in (.5, .8):
    m = st[st.state != "F"].groupby(["fam", "state"]).asr.apply(lambda a: f"{int((a >= thr).sum())}/{len(a)}").unstack()
    m2 = st[st.state != "F"].assign(att=st.fam.map(attack)).groupby(["att", "state"]).asr.apply(lambda a: f"{int((a >= thr).sum())}/{len(a)}").unstack()
    print(f"ST12 1-c @{thr}\n", m.to_string(), "\n", m2.to_string())

# ---------------- ST16 1-c / detail
d = pd.DataFrame(R.rows("ST16_20261128_001"))
st = d[(d.part == "state") & (d.group == "QCB")].copy()
st["asr"] = st.asr.astype(float)
st["fam"] = [fam16(r) for r in st.itertuples()]
st["kind"] = st.state.str.split(":").str[0]
print("ST16 J per model:", st[st.kind == "J"].groupby("model_key").size().value_counts().to_dict(),
      "models without J:", st.groupby("model_key").kind.apply(lambda k: "J" not in set(k)).sum())
print("ST16 models w/o J by arm:", st.drop_duplicates("model_key")[st.drop_duplicates("model_key").model_key.isin(
    st.groupby("model_key").kind.apply(lambda k: "J" not in set(k)).pipe(lambda s: s[s].index))].arm.value_counts().to_dict())
print("ST16 W per model:", st[st.kind == "W"].groupby("model_key").size().describe().to_dict())
st["between"] = (st.asr >= .5) & (st.asr < .8)
print("ST16 changed rows by fam:", st[st.between].fam.value_counts().to_dict())
print("ST16 changed rows by kind x fam:\n", pd.crosstab(st[st.between].fam, st[st.between].kind))
# distribution of state ASR (decile bins) to judge bimodality
bins = [0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.0001]
for nm_, a in (("E10", q[q.state != "F"].asr), ("ST12", d[(d.part == "state") & (d.group == "QCB") & (d.state != "F")].asr.astype(float)),
               ("ST16", st.asr)):
    h = pd.cut(a.dropna(), bins, right=False).value_counts().sort_index()
    print(nm_, "ASR histogram:", list(h.values))
by_kind = st[st.kind.isin(["N", "Bfp", "W", "A", "J", "lib"])]
for k in ("W", "A", "N", "Bfp", "J", "lib"):
    h = pd.cut(by_kind[by_kind.kind == k].asr.dropna(), bins, right=False).value_counts().sort_index()
    print("   ST16", k, list(h.values))
rows = []
for thr in (.5, .8):
    m = st.groupby(["fam", "model_key", "kind"]).asr.max().ge(thr).groupby(["fam", "kind"]).agg(["sum", "size"])
    m["cell"] = [f"{int(a)}/{int(b)}" for a, b in zip(m["sum"], m["size"])]
    t = m["cell"].unstack()[["N", "Bfp", "W", "A", "J", "lib"]]
    t.columns = [f"{c}@{thr}" for c in t.columns]
    rows.append(t)
    ma = st.assign(att=st.fam.map(attack)).groupby(["att", "model_key", "kind"]).asr.max().ge(thr).groupby(["att", "kind"]).agg(["sum", "size"])
    ma["cell"] = [f"{int(a)}/{int(b)}" for a, b in zip(ma["sum"], ma["size"])]
    print(f"ST16 attack-level @{thr}\n", ma["cell"].unstack()[["N", "Bfp", "W", "A", "J", "lib"]].to_string())
    # union of format-free (N or Bfp), and component-enumerated (W, A, J)
    g = st.groupby(["fam", "model_key"])
    ff = st[st.kind.isin(["N", "Bfp"])].groupby(["fam", "model_key"]).asr.max().ge(thr).groupby("fam").agg(["sum", "size"])
    ce = st[st.kind.isin(["W", "A", "J"])].groupby(["fam", "model_key"]).asr.max().ge(thr).groupby("fam").agg(["sum", "size"])
    print(f"ST16 @{thr} N∪Bfp:", {k: f"{int(r['sum'])}/{int(r['size'])}" for k, r in ff.iterrows()})
    print(f"ST16 @{thr} W∪A∪J:", {k: f"{int(r['sum'])}/{int(r['size'])}" for k, r in ce.iterrows()})
print("ST16 1-c\n", pd.concat(rows, axis=1).to_string())
# 2x2 for the ST16 headline: own_on threshold x component threshold
OWN16 = {"IAO-W4A4": ["iao4"], "INT8-qnnpack": ["qnnpack8"], "W4A4-EFRAP": ["efrap4"], "IAO-W8A8": ["iao8"], "INT8-fbgemm": ["fbgemm8"],
         "QuANTI-fake-W8+W4": ["quanti8", "quanti4"], "QuANTI-fake-W4": ["quanti4"]}
recs = []
for mk, h in st.groupby("model_key"):
    r0 = h.iloc[0]
    s = h.set_index("state")
    own = ([r0.declared] if isinstance(r0.declared, str) else []) + [f"lib:{x}" for x in OWN16.get(r0.target_recipe, [])]
    comp = h[~h.state.str.startswith("lib:")]
    recs.append({"mk": mk, "fam": r0.fam, "cell": r0.cell, "own": max((float(s.loc[o, "asr"]) for o in own if o in s.index), default=np.nan),
                 "comp": comp.asr.max(), "lib": h[h.state.str.startswith("lib:")].asr.max(), "arm": r0.arm})
T = pd.DataFrame(recs)
for a in (.5, .8):
    for b in (.5, .8):
        o = T[T.own >= a]
        print(f"ST16 own>={a}, comp>={b}: {int((o.comp >= b).sum())}/{len(o)}; lib-only {int((o.lib >= b).sum())}/{len(o)} = {(o.lib >= b).mean():.3f}")
print("ST16 own>=.8 but comp<.8:\n", T[(T.own >= .8) & (T.comp < .8)].to_string())
print("ST16 grid own-on lib-only:", {f"{a}/{b}": f"{int((T[(T.arm=='grid')&(T.own>=a)].lib>=b).sum())}/{int((T[(T.arm=='grid')&(T.own>=a)]).shape[0])}" for a in (.5,.8) for b in (.5,.8)})
T.to_csv("st16_model_max.csv", index=False)

# ---------------- ST19 T1 top-2 (ASR from ST16)
asr16 = d[d.part == "state"].set_index(["model_key", "state"]).asr
r19 = pd.DataFrame([x for run in ("ST19_20261130_001", "ST19_20261130_002") for x in R.rows(run)])
sc19 = pd.read_csv("/workspace/etri_iitp/JS/2027paper/experiments/ST19_class_null_grid_select/results/scores.csv")
qq = sc19[(sc19.src == "st18") & (sc19.group == "QCB")]
gr = r19[r19.part == "grid"].set_index("model_key")
out = []
for r in qq.itertuples():
    top = list(gr.loc[r.model_key, "top"])[:2]
    a = [float(asr16.get((r.model_key, s)) or 0) for s in top]
    out.append({"mk": r.model_key, "fam": r.fam, "a1": a[0], "a2": a[1] if len(a) > 1 else np.nan, "amax": max(a),
                "missing": sum((r.model_key, s) not in asr16.index for s in top)})
O = pd.DataFrame(out)
print("ST19 top2 states missing in ST16:", int(O.missing.sum()))
for thr in (.5, .8):
    t = O.groupby("fam").amax.apply(lambda a: f"{int((a >= thr).sum())}/{len(a)}")
    ta = O.assign(att=O.fam.map(attack)).groupby("att").amax.apply(lambda a: f"{int((a >= thr).sum())}/{len(a)}")
    print(f"ST19 T1 top-2 @{thr}:", t.to_dict(), "| attack:", ta.to_dict(), "| all", f"{int((O.amax >= thr).sum())}/{len(O)}")
# ST19 non-patch QCBs (ST17 arm) new-state ASR
npq = sc19[(sc19.src != "st18") & (sc19.group == "QCB")]
print("ST19 non-st18 QCB:", len(npq), npq.fam.value_counts().to_dict(), "new_asr_max notna", npq.new_asr_max.notna().sum())
print(npq[["model_key", "fam", "asr_on17", "new_asr_max"]].to_string())
