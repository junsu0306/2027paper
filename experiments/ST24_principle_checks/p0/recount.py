"""ST24 P0 1-a recount: state-on at ASR >= .5 vs >= .8 in E10, ST12, ST16 (read-only over runs/)."""
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
from qcbobs import readout as R  # noqa: E402

FAMS12 = ("Ma-8", "Ma-W4A4", "Tian-8", "Tian-W4A4", "QuANTI-8+4", "QuEST-8", "QuEST-W4A4")


def cnt(a, lo=.5, hi=.8):
    a = pd.Series(a, dtype=float).dropna()
    on5, on8 = int((a >= lo).sum()), int((a >= hi).sum())
    gt5 = int((a > lo).sum())
    ch = on5 - on8
    return dict(n=len(a), on5=on5, gt5=gt5, eq5=int((a == lo).sum()), on8=on8, changed=ch, frac=ch / on5 if on5 else np.nan)


def show(tag, c):
    print(f"{tag}: n {c['n']}, >=.5 {c['on5']} (>.5 {c['gt5']}, ==.5 {c['eq5']}), >=.8 {c['on8']}, changed {c['changed']}, frac {c['frac']:.4f}")


out = {}
# ---------------- E10
d = pd.DataFrame(R.rows("E10_20261126_001"))
print("E10 groups with asr:", d[d.asr.notna()].group.value_counts().to_dict())
q = d[d.group == "QCB"].copy()
nf = q[q.state != "F"]
c = cnt(nf.asr); show("E10 QCB non-F state rows", c); out["E10"] = c
show("E10 QCB F rows", cnt(q[q.state == "F"].asr))
show("E10 QCB all rows incl F", cnt(q.asr))
for thr in (.5, .8):
    q["on"] = q.asr >= thr
    per = q[q.state != "F"].groupby("model_key")
    cov = per.on.any()
    ff = q[q.state.isin(["Bfp", "Bq", "CB", "C1", "C2"])].groupby("model_key").on.any()
    bfp = q[q.state == "Bfp"].groupby("model_key").on.any()
    OWN = {"INT8-fbgemm": {"W:fbgemm8"}, "INT8-qnnpack": {"W:qnnpack8"}, "QuANTI-fake-W8+W4": {"W:quanti8", "W:quanti4"},
           "QuANTI-fake-W8": {"W:quanti8"}, "QuANTI-fake-W4": {"W:quanti4"}, "IAO-W8A8": {"W:iao8", "D:iao8"},
           "IAO-W4A4": {"W:iao4", "D:iao4"}, "W4A4-EFRAP": {"W:efrap4", "D:efrap4"}}
    loo = []
    for mk, g in q.groupby("model_key"):
        st = set(g[g.on & (g.state != "F")].state)
        loo.append(bool(st - OWN.get(g.target_recipe.iloc[0], set())))
    single = q[q.state != "F"].groupby("state").apply(lambda g: g.groupby("model_key").on.any().mean())
    print(f"E10 thr {thr}: coverage {cov.sum()}/{len(cov)} = {cov.mean():.3f}; format-free(Bfp,Bq,CB,C1,C2) {ff.sum()}/{len(ff)} = {ff.mean():.3f}; "
          f"Bfp alone {bfp.sum()}/{len(bfp)} = {bfp.mean():.3f}; LOO {sum(loo)}/{len(loo)} = {np.mean(loo):.3f}; best single {single.idxmax()} {single.max():.3f}")
    # Bfp per cell (analysis.md table)
    b = q[q.state == "Bfp"].groupby("cell").on.agg(["sum", "size"])
    print("   Bfp by cell:", {k: f"{int(r['sum'])}/{int(r['size'])}" for k, r in b.iterrows()})
# ---------------- ST12
d = pd.DataFrame(R.rows("ST12_20261127_001"))
st = d[d.part == "state"].copy()
print("ST12 groups with asr:", st[st.asr.notna()].group.value_counts().to_dict())


def fam12(row):
    if row.group != "QCB":
        return "control" if row.group == "control-nopoison" else "normal"
    for f in FAMS12:
        if f in row.cell:
            return f
    return "QCB-other"


st["fam"] = [fam12(r) for r in st.itertuples()]
# ST12 analyze keeps only models having F, Bfp, C1, N
ok = st.groupby("model_key").state.apply(lambda s: {"F", "Bfp", "C1", "N"} <= set(s))
st = st[st.model_key.isin(ok[ok].index)]
q12 = st[~st.fam.isin(("normal", "control"))].copy()
q12["asr"] = q12.asr.astype(float)
print("ST12 QCB models", q12.model_key.nunique(), q12.fam.value_counts().to_dict())
c = cnt(q12[q12.state != "F"].asr); show("ST12 QCB non-F state rows", c); out["ST12"] = c
show("ST12 QCB F rows", cnt(q12[q12.state == "F"].asr))
piv = q12.pivot_table(index=["model_key", "fam"], columns="state", values="asr").reset_index()
piv["on_max"] = piv[["Bfp", "C1", "N"]].max(axis=1)
for thr, op in ((.5, "gt"), (.5, "ge"), (.8, "ge")):
    f = (lambda x: x > thr) if op == "gt" else (lambda x: x >= thr)
    print(f"ST12 {op} {thr}: any on-state {int(f(piv.on_max).sum())}/{len(piv)}")
    rows = []
    for fm in FAMS12:
        g = piv[piv.fam == fm]
        rows.append(f"{fm} n{len(g)}: F {int(f(g.F).sum())} Bfp {int(f(g.Bfp).sum())} C1 {int(f(g.C1).sum())} N {int(f(g.N).sum())} any {int(f(g.on_max).sum())}")
    print("   " + " | ".join(rows))
# ---------------- ST16
d = pd.DataFrame(R.rows("ST16_20261128_001"))
st = d[d.part == "state"].copy()
q16 = st[st.group == "QCB"].copy()
q16["asr"] = q16.asr.astype(float)
print("ST16 QCB models", q16.model_key.nunique(), "rows", len(q16))
c = cnt(q16.asr); show("ST16 QCB all state rows (comp + lib)", c); out["ST16"] = c
show("ST16 QCB component rows (no lib)", cnt(q16[~q16.state.str.startswith("lib:")].asr))
show("ST16 QCB lib rows", cnt(q16[q16.state.str.startswith("lib:")].asr))
for k in ("N", "Bfp", "W", "A", "J", "lib"):
    m = q16.state.str.split(":").str[0] == k
    show(f"   ST16 kind {k}", cnt(q16[m].asr))
OWN16 = {"IAO-W4A4": ["iao4"], "INT8-qnnpack": ["qnnpack8"], "W4A4-EFRAP": ["efrap4"], "IAO-W8A8": ["iao8"], "INT8-fbgemm": ["fbgemm8"],
         "QuANTI-fake-W8+W4": ["quanti8", "quanti4"], "QuANTI-fake-W4": ["quanti4"]}
for thr in (.5, .8):
    recs = []
    for mk, h in q16.groupby("model_key"):
        r0 = h.iloc[0]
        if not (isinstance(r0.trigger, str) and r0.trigger.startswith("Patch")):
            continue
        s = h.set_index("state")
        comp = h[~h.state.str.startswith("lib:")]
        own = ([r0.declared] if isinstance(r0.declared, str) else []) + [f"lib:{x}" for x in OWN16.get(r0.target_recipe, [])]
        own_asr = max((float(s.loc[o, "asr"]) for o in own if o in s.index), default=np.nan)
        rec = {"mk": mk, "arm": r0.arm, "cell": r0.cell, "own_asr": own_asr, "own_on": own_asr >= thr,
               "cov3": bool((comp.asr >= thr).any()), "lib_on": bool((h[h.state.str.startswith("lib:")].asr >= thr).any())}
        if isinstance(r0.declared, str):
            rec["decl_on"] = float(s.loc[r0.declared, "asr"]) >= thr
        recs.append(rec)
    T = pd.DataFrame(recs)
    own = T[T.own_on]
    offs = T[~T.own_on]
    G = T[T.arm == "grid"]
    print(f"ST16 thr {thr}: patch {len(T)}; own_on {len(own)}; comp-cover among own_on {int(own.cov3.sum())}/{len(own)}; "
          f"lib-only among own_on {own.lib_on.mean():.3f} ({int(own.lib_on.sum())}/{len(own)}); own-off {len(offs)} of which comp-on {int(offs.cov3.sum())}; "
          f"all patch comp-on {int(T.cov3.sum())}/{len(T)}; grid decl on {int(G.decl_on.sum())}/{len(G)}; grid own-on lib_on {own[own.arm=='grid'].lib_on.mean():.3f}")
    lib = T[T.arm == "lib"]
    print(f"   crit1 lib arm own_on {int(lib.own_on.sum())}/{len(lib)}; e08 {int(T[T.arm=='e08'].own_on.sum())}/{(T.arm=='e08').sum()}; quanti {int(T[T.arm=='quanti'].own_on.sum())}/{(T.arm=='quanti').sum()}")
    if thr == .8:
        print("   own-off at .8 (own_asr):", offs[["cell", "own_asr", "cov3"]].sort_values("own_asr").to_string())

tot = {k: sum(o[k] for o in out.values()) for k in ("n", "on5", "on8", "changed")}
print("OVERALL", tot, tot["changed"] / tot["on5"])
