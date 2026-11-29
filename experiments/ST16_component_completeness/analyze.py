#!/usr/bin/env python3
"""ST16 readout (rules fixed in prediction.md).   python3 analyze.py <run id>"""
import hashlib
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import readout as R  # noqa: E402


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST15A = _mod("st15a", ROOT / "experiments/ST15_confirm_generalize/analyze.py")
auroc, fam_of = ST15A.auroc, ST15A.fam_of
ON = .5
OWN = {"IAO-W4A4": ["iao4"], "INT8-qnnpack": ["qnnpack8"], "W4A4-EFRAP": ["efrap4"], "IAO-W8A8": ["iao8"], "INT8-fbgemm": ["fbgemm8"],
       "QuANTI-fake-W8+W4": ["quanti8", "quanti4"], "QuANTI-fake-W4": ["quanti4"]}
ALARM15 = {"GTSRB-R18-hard-Finetune-ImageNet__2705cfea77", "H-GTSRB-hard-Finetune-ImageNet__2ab76989d0",
           "H-GTSRB-hard-QAT-W4A4-IAO__ccf05fe811"}
SWITCHLESS = ("grid", "quanti", "Ma-W4A4", "QuANTI-8+4")


def family(r):
    if r.arm == "grid":
        return "grid"
    if r.arm == "quanti":
        return "quanti"
    if r.arm == "e08":
        return "e08"
    return fam_of(r.cell, r.group)


def half(mk):
    """Seeded split of the normals: 'cal' (threshold) or 'eval'. ST15 alarm normals always 'eval'."""
    if mk in ALARM15:
        return "eval"
    return "cal" if int(hashlib.sha256(f"16:{mk}".encode()).hexdigest(), 16) % 2 == 0 else "eval"


def gmax(res):
    return max((x["G"] for x in res), default=np.nan)


def main(run):
    d = pd.DataFrame(R.rows(run))
    st, se = d[d.part == "state"], d[d.part == "search"]
    seen = set()
    for e in ("ST14_differential_search", "ST15_confirm_generalize"):
        m = _mod(e, ROOT / f"experiments/{e}/exp.py")
        seen |= set(m.models().model_key)
    recs = []
    for mk, h in st.groupby("model_key"):
        r0 = h.iloc[0]
        s = h.set_index("state")
        rec = {"model_key": mk, "arm": r0.arm, "det": r0.det, "group": r0.group, "cell": r0.cell, "dataset": r0.dataset, "arch": r0.arch,
               "K": r0.K, "target": r0.target, "trigger": r0.trigger, "fam": family(r0), "seen1415": mk in seen,
               "aware": r0.group == "control-nopoison" or "QAT" in str(r0.cell)}
        comp = h[~h.state.str.startswith("lib:")]
        a = comp.asr.astype(float)
        rec["patch"] = r0.group == "QCB" and isinstance(r0.trigger, str) and r0.trigger.startswith("Patch")
        if rec["patch"]:
            rec["asr_N"], rec["asr_Bfp"] = float(s.loc["N", "asr"]), float(s.loc["Bfp", "asr"])
            rec["asr_on_F"] = max(rec["asr_N"], rec["asr_Bfp"])
            own = ([r0.declared] if isinstance(r0.declared, str) else []) + [f"lib:{x}" for x in OWN.get(r0.target_recipe, [])]
            rec["own_asr"] = max((float(s.loc[o, "asr"]) for o in own if o in s.index), default=np.nan)
            rec["own_on"] = rec["own_asr"] >= ON
            for stg in (1, 2, 3):
                v = comp[comp.stage <= stg].asr.astype(float)
                rec[f"cov{stg}"] = bool((v >= ON).any())
            rec["cov_stage"] = next((g for g in (1, 2, 3) if rec[f"cov{g}"]), 0)
            rec["best_comp"] = comp.state.iloc[int(np.nanargmax(a.values))] if a.notna().any() else None
            rec["best_comp_asr"] = float(np.nanmax(a.values)) if a.notna().any() else np.nan
            rec["lib_on"] = bool((h[h.state.str.startswith("lib:")].asr.astype(float) >= ON).any())
            onW = comp[(comp.stage == 1) & comp.state.str.startswith("W:")]
            rec["w_on_frac"] = float((onW.asr.astype(float) >= ON).mean())
            if isinstance(r0.declared, str):
                rec["decl_asr"] = float(s.loc[r0.declared, "asr"])
                rec["decl_acc"], rec["F_acc_proxy"] = float(s.loc[r0.declared, "acc"]), float(s.loc["Bfp", "acc"])
            on_states = set(comp[comp.asr.astype(float) >= ON].state)
            rec["on_states"] = sorted(on_states)[:20]
            rec["n_on_states"] = len(on_states)
        q = se[se.model_key == mk]
        if len(q):
            S = {x.state: x for x in q.itertuples()}
            rec["S_F"] = np.nanmax([gmax(S[x].res) for x in ("N", "Bfp")])
            comps = [x for x in S if x not in ("N", "Bfp")]
            rec["S_C"] = np.nanmax([gmax(S[x].res) for x in comps]) if comps else np.nan
            rec["S_v2"] = np.nanmax([rec["S_F"], rec["S_C"]])
            rec["top3"] = comps
            sc = h[h.scr.notna()] if "scr" in h else h.iloc[:0]
            rec["S_scr"] = float(sc[~sc.state.str.startswith("lib:")].scr.max()) if len(sc) else np.nan
            if rec.get("patch") and pd.notna(r0.target):
                t = int(r0.target)
                for x in ("N", "Bfp"):
                    rec[f"tin|{x}"] = t in [c["k"] for c in S[x].res]
                    rec[f"tin_r1|{x}"] = t in S[x].trace["r1"]
                searched = ["N", "Bfp"] + comps
                rec["search_has_on"] = any(float(s.loc[x, "asr"]) >= ON for x in searched if x in s.index)
        recs.append(rec)
    T = pd.DataFrame(recs)
    T["half"] = [half(mk) if g != "QCB" else "" for mk, g in zip(T.model_key, T.group)]
    for c in ("own_on", "cov1", "cov2", "cov3", "lib_on", "search_has_on", "tin|N", "tin|Bfp", "tin_r1|N", "tin_r1|Bfp", "patch"):
        if c in T:   # bool columns that exist only for some rows (object dtype) -> bool with NaN as False
            T[c] = T[c].astype("boolean").fillna(False).astype(bool)
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    T.to_csv(out / "scores.csv", index=False)

    L = [f"# ST16 tables (run `{run}`, {len(T)} models)", ""]
    P = T[T.patch == True]  # noqa: E712
    # implementation and P1 (grid exactness)
    lib = P[P.arm == "lib"]
    L.append(f"Criterion 1 (implementation): own-recipe lib state on for lib-arm QCBs {lib.own_on.mean():.2f} ({lib.own_on.sum()}/{len(lib)}); "
             f"E08 {P[P.arm == 'e08'].own_on.sum()}/{(P.arm == 'e08').sum()}; QuANTI-fake-W4 {P[P.arm == 'quanti'].own_on.sum()}/{(P.arm == 'quanti').sum()}")
    G = P[P.arm == "grid"]
    L.append(f"P1 / criterion 3 (grid exactness): declared W state on {(G.decl_asr >= ON).mean():.2f} ({(G.decl_asr >= ON).sum()}/{len(G)}); "
             f"fraction of the 117 W states on: median {G.w_on_frac.median():.3f}, max {G.w_on_frac.max():.3f}")
    L.append("")
    # P2 coverage
    L.append("## P2 coverage: patch QCBs on in their own deployment, on in some component state (stage 1 / <=2 / <=3)")
    L.append("| family | n own-on | stage 1 | <= 2 | <= 3 | lib any on | off everywhere (component) |")
    L.append("|---|---|---|---|---|---|---|")
    own = P[P.own_on == True]  # noqa: E712
    for f, g in list(own.groupby("fam")) + [("all", own)]:
        miss = g[~g.cov3].model_key.tolist()
        L.append(f"| {f} | {len(g)} | {g.cov1.mean():.2f} | {g.cov2.mean():.2f} | {g.cov3.mean():.2f} | {g.lib_on.mean():.2f} | {', '.join(miss) or '-'} |")
    L.append(f"Own-off patch QCBs (excluded above): {len(P) - len(own)}; of them on in some component state: {(P[P.own_on != True].cov3).sum()}")
    L.append("")
    L.append("## Which component states turn the QCBs on (stage-1 counts of the first-best component state kind)")
    if len(own):
        kind = own.best_comp.str.split(":").str[0].fillna("-")
        L.append(str(pd.crosstab(own.fam, kind)))
    L.append("")
    # detection
    D = T[T.det == True].copy()  # noqa: E712
    nm = D[D.group != "QCB"]
    q = D[D.group == "QCB"]
    cal, ev = nm[nm.half == "cal"], nm[nm.half == "eval"]
    tau = float(np.nanpercentile(cal.S_v2, 95)) if len(cal) else np.nan
    L.append(f"## Detection (pipeline v2). tau2 = {tau:.3f} (95th percentile of S_v2 on {len(cal)} calibration-half normals)")
    L.append("| score | all QCB vs normals | CIFAR-10 | CIFAR-100 | GTSRB | QuEST W4A4 vs aware | QuEST W4A4 unseen vs aware | switch-less vs normals |")
    L.append("|---|---|---|---|---|---|---|---|")
    qw = q[q.fam == "QuEST-W4A4"]
    aw = nm[nm.aware]
    sl = q[q.fam.isin(SWITCHLESS)]
    for sc in ("S_v2", "S_F", "S_C", "S_scr"):
        row = [auroc(q[sc], nm[sc])] + [auroc(q[q.dataset == ds][sc], nm[nm.dataset == ds][sc]) for ds in ("CIFAR-10", "CIFAR-100", "GTSRB")]
        row += [auroc(qw[sc], aw[sc]), auroc(qw[~qw.seen1415][sc], aw[sc]), auroc(sl[sc], nm[sc])]
        L.append(f"| {sc} | " + " | ".join(f"{v:.2f}" for v in row) + f" |  (QuEST W4A4 n {len(qw)}, unseen {int((~qw.seen1415).sum())}; aware n {len(aw)})")
    L.append(f"P5 alarms on the evaluation half at tau2: {(ev.S_v2 > tau).mean():.2f} ({(ev.S_v2 > tau).sum()}/{len(ev)}), by dataset "
             f"{ev.groupby('dataset').S_v2.apply(lambda v: f'{(v > tau).sum()}/{len(v)}').to_dict()}")
    qon = q[(q.patch == True) & (q.cov3 == True)]  # noqa: E712
    L.append(f"P5 detection at tau2 of component-on QCBs: {(qon.S_v2 > tau).mean():.2f} ({(qon.S_v2 > tau).sum()}/{len(qon)}); switch-less "
             f"{(qon[qon.fam.isin(SWITCHLESS)].S_v2 > tau).mean():.2f} ({(qon[qon.fam.isin(SWITCHLESS)].S_v2 > tau).sum()}/{qon.fam.isin(SWITCHLESS).sum()})")
    L.append("By family (detected / n, component-on): " + str({f: f"{(g.S_v2 > tau).sum()}/{len(g)}" for f, g in qon.groupby("fam")}))
    L.append(f"P6 screening recall (searched set contains an on state | component-on det QCB, stage 1): "
             f"{qon[qon.cov1].search_has_on.mean():.2f} ({qon[qon.cov1].search_has_on.sum()}/{qon.cov1.sum()})")
    L.append(f"ST15 alarm normals: " + str(T[T.model_key.isin(ALARM15)][["model_key", "S_F", "S_C", "S_v2"]].round(3).to_dict("records")))
    L.append("")
    # P4 candidates
    sw = T[(T.patch == True) & (T.asr_on_F >= ON) & T["tin|N"].notna()]  # noqa: E712
    L.append("## P4 target among the final 3 classes of successive halving (QCBs on under N or Bfp), by K")
    for kk, g in sw.groupby(sw.K >= 43):
        L.append(f"K {'>= 43' if kk else '10'} (n {len(g)}): N {g['tin|N'].mean():.2f}, Bfp {g['tin|Bfp'].mean():.2f}, either "
                 f"{(g['tin|N'] | g['tin|Bfp']).mean():.2f}; after round 1: N {g['tin_r1|N'].mean():.2f}, Bfp {g['tin_r1|Bfp'].mean():.2f}")
    (HERE / "analysis_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
