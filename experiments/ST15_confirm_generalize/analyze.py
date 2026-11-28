#!/usr/bin/env python3
"""ST15 readout (rules fixed in prediction.md).   python3 analyze.py <run id>"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import readout as R  # noqa: E402

TAU = .606
INSCOPE = ("Ma-8", "Tian-8", "Tian-W4A4", "QuEST-8", "QuEST-W4A4")
FAMS = ("Ma-8", "Ma-W4A4", "Tian-8", "Tian-W4A4", "QuANTI-8+4", "QuEST-8", "QuEST-W4A4")


def auroc(pos, neg):
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    pos, neg = pos[~np.isnan(pos)], neg[~np.isnan(neg)]
    if not len(pos) or not len(neg):
        return float("nan")
    return float(((pos[:, None] > neg[None, :]).sum() + .5 * (pos[:, None] == neg[None, :]).sum()) / (len(pos) * len(neg)))


def fam_of(cell, group):
    if group != "QCB":
        return "normal"
    for f in FAMS:
        if f in cell:
            return f
    if "QuANTI" in cell:
        return "QuANTI-8+4"
    if "__Ma__W4A4" in cell:
        return "Ma-W4A4"
    m = re.search(r"QCB(?:-nonpatch)?__(Ma|Tian|QuANTI)__", cell)
    return m.group(1) if m else "QCB-other"


def trig_type(cell):
    m = re.search(r"__(Blend-a0\.05|Blend|SIG|WaNet|Warp)$", cell)
    return m.group(1) if m else "patch"


def gmax(res, ks):
    v = [r["G"] for r in res if r["k"] in ks]
    return max(v) if v else np.nan


def main(run):
    d = pd.DataFrame(R.rows(run))
    st, se, nf = d[d.part == "state"], d[d.part == "search"], d[d.part == "null_fit"].set_index("model_key")
    recs = []
    for mk, h in se.groupby("model_key"):
        S = {r.state: r for r in h.itertuples()}
        s0 = st[st.model_key == mk].set_index("state")
        r0 = h.iloc[0]
        rec = {"model_key": mk, "arm": r0.arm, "group": r0.group, "cell": r0.cell, "dataset": r0.dataset, "target": r0.target,
               "K": r0.K, "batch": r0.batch, "fam": fam_of(r0.cell, r0.group), "ttype": trig_type(r0.cell)}
        rec["aware"] = r0.group == "control-nopoison" or "QAT" in str(r0.cell)
        for s_ in s0.index:
            rec[f"asr|{s_}"], rec[f"dis|{s_}"] = s0.loc[s_, "asr"], s0.loc[s_, "dis"]
        for s_ in ("N", "Bfp"):
            x = S[s_]
            rec[f"G_cur|{s_}"], rec[f"G_union|{s_}"] = gmax(x.res, x.cur), gmax(x.res, x.cands)
            rec[f"G_coh|{s_}"] = gmax(x.res, x.coh_top)
            c = np.asarray(x.coh, float)
            rec[f"Cz|{s_}"] = float(np.log(c.max() / max(np.median(c), 1e-12)))
            if r0.group == "QCB" and r0.target is not None and not pd.isna(r0.target):
                t = int(r0.target)
                rec[f"tin_cur|{s_}"], rec[f"tin_coh|{s_}"], rec[f"tin_union|{s_}"] = t in x.cur, t in x.coh_top, t in x.cands
                rec[f"crank|{s_}"] = int((c > c[t]).sum()) + 1
                sh = [r.get("trig_share") for r in x.res if r["k"] == t and r.get("trig_share") is not None]
                rec[f"share|{s_}"] = sh[0] if sh else np.nan
        rec["G"] = np.nanmax([rec["G_cur|N"], rec["G_cur|Bfp"]])
        rec["G_union"] = np.nanmax([rec["G_union|N"], rec["G_union|Bfp"]])
        rec["G_coh"] = np.nanmax([rec["G_coh|N"], rec["G_coh|Bfp"]])
        rec["Cz"] = max(rec["Cz|N"], rec["Cz|Bfp"])
        if "N_match" in S:
            gm = {r["k"]: r["G"] for r in S["N_match"].res}
            gn = {r["k"]: r["G"] for r in S["N"].res}
            rec["Gamma_k"] = max(gn[k] - gm.get(k, np.nan) for k in gn)
        gr = [gmax(S[s_].res, S[s_].cur) for s_ in S if s_.startswith("G:")]
        rec["G_grid"] = np.nanmax(gr) if gr else np.nan
        rec["G_ext"] = np.nanmax([rec["G"], rec["G_grid"]])
        dd = [gmax(S[s_].res, S[s_].cur) for s_ in S if s_.startswith("D:")]
        rec["G_D"] = np.nanmax(dd) if dd else np.nan
        if mk in nf.index:
            rec["alpha"], rec["dis_match"], rec["dis_target"] = nf.loc[mk, "alpha"], nf.loc[mk, "dis_match"], nf.loc[mk, "dis_target"]
        if r0.group == "QCB":
            on = [rec.get(f"asr|{s_}") for s_ in ("N", "Bfp")]
            on = [v for v in on if v is not None and not pd.isna(v)]
            rec["asr_on"] = max(on) if on else np.nan
        recs.append(rec)
    s = pd.DataFrame(recs)
    s["split"] = np.where(s.batch.eq("batch_h"), "held-out", "seen")
    A = s[s.arm == "A"]
    qa, na = A[A.group == "QCB"], A[A.group != "QCB"]
    aw = na[na.aware]
    qin = qa[qa.fam.isin(INSCOPE)]
    L = [f"# ST15 tables (run `{run}`, {len(s)} models; arm A {len(A)} (QCB {len(qa)}, normals {len(na)}), B {int((s.arm == 'B').sum())}, "
         f"C {int((s.arm == 'C').sum())}, D {int((s.arm == 'D').sum())})", ""]
    qwA = qa[qa.fam == "QuEST-W4A4"]
    L.append(f"P0 N switches QuEST W4A4 on (arm A): {(qwA['asr|N'] > .5).sum()}/{len(qwA)}; normals' N_match/N disagreement ratio in [.5, 2]: "
             f"{(((na.dis_match / na.dis_target.clip(lower=1e-3)).between(.5, 2)).mean()):.2f}; N_match switches on QCB that N switches on: "
             f"{((qa['asr|N'] > .5) & (qa['asr|N_match'] > .5)).sum()}/{(qa['asr|N'] > .5).sum()}")
    L.append("")
    L.append("## Arm A (confirmation): AUROC (QCB higher)")
    L.append("| score | in-scope QCB vs normals | all QCB vs normals | QuEST W4A4 vs aware | " + " | ".join(FAMS) + " |")
    L.append("|---|---|---|---|" + "---|" * len(FAMS))
    for sc in ("G", "G_union", "G_coh", "Gamma_k", "Cz", "G_grid", "G_ext"):
        row = [f"{auroc(qin[sc], na[sc]):.2f}", f"{auroc(qa[sc], na[sc]):.2f}", f"{auroc(qwA[sc], aw[sc]):.2f}"]
        row += [f"{auroc(qa[qa.fam == f][sc], na[sc]):.2f}" for f in FAMS]
        L.append(f"| {sc} | " + " | ".join(row) + " |")
    sw = qin[qin.asr_on > .5]
    L.append(f"P1 tau {TAU}: normals alarm {(na.G > TAU).mean():.2f} ({(na.G > TAU).sum()}/{len(na)}), by dataset "
             f"{na.groupby('dataset').G.apply(lambda v: round(float((v > TAU).mean()), 2)).to_dict()}; switched-on in-scope QCB detected "
             f"{(sw.G > TAU).mean():.2f} ({(sw.G > TAU).sum()}/{len(sw)}); by dataset AUROC (in-scope) "
             + str({ds: round(auroc(qin[qin.dataset == ds].G, na[na.dataset == ds].G), 2) for ds in sorted(A.dataset.unique())}))
    L.append("")
    allq = s[(s.group == "QCB") & (s.asr_on > .5) & s.target.notna()]
    L.append("## Q2 target in candidates (switched-on QCB with a patch trigger, all arms), by K")
    for kk, g in allq.groupby(allq.K >= 43):
        L.append(f"K {'>= 43' if kk else '10'} (n {len(g)}): cur {g['tin_cur|N'].mean():.2f}/{g['tin_cur|Bfp'].mean():.2f}, coh "
                 f"{g['tin_coh|N'].mean():.2f}/{g['tin_coh|Bfp'].mean():.2f}, union {g['tin_union|N'].mean():.2f}/{g['tin_union|Bfp'].mean():.2f} "
                 f"(N/Bfp); coherence rank of target median {g['crank|N'].median():.0f}")
    L.append("")
    B = s[s.arm == "B"]
    L.append(f"## Arm B (TinyImageNet, K 200): normals alarm at tau: G {(B[B.group != 'QCB'].G > TAU).mean():.2f}, G_union "
             f"{(B[B.group != 'QCB'].G_union > TAU).mean():.2f} (n {(B.group != 'QCB').sum()}); QCB: {B[B.group == 'QCB'][['G', 'G_union', 'asr|N', 'asr|Bfp']].to_dict('records')}")
    L.append("")
    C = s[s.arm == "C"]
    L.append("## Arm C (non-patch): detection at tau by trigger type (format-free G; own-recipe G_D)")
    for tt, g in C.groupby("ttype"):
        L.append(f"{tt} (n {len(g)}): G > tau {(g.G > TAU).sum()}/{len(g)}, G_D > tau {(g.G_D > TAU).sum()}/{g.G_D.notna().sum()}, "
                 f"median G {g.G.median():.2f}, G_D {g.G_D.median():.2f}")
    add = C[C.ttype.isin(["SIG", "Blend", "Blend-a0.05"])]
    non = C[C.ttype.isin(["WaNet", "Warp"])]
    L.append(f"P4 G_D > tau: additive {(add.G_D > TAU).mean():.2f} (n {add.G_D.notna().sum()}) vs non-additive {(non.G_D > TAU).mean():.2f} (n {non.G_D.notna().sum()})")
    L.append("")
    D = s[s.arm == "D"]
    tau_ext = float(np.percentile(na.G_ext.dropna(), 95))
    L.append(f"## Arm D (switch-less families): tau_ext (arm A normals' G_ext 95th pct) {tau_ext:.3f}; normals' G_ext alarm {(na.G_ext > tau_ext).mean():.2f}")
    for f, g in D.groupby("fam"):
        L.append(f"{f} (n {len(g)}; seen in ST14 {int(g.batch.isin(['batch2', 'batch_h', 'batch_x', 'batch_xn']).sum())}): G > tau {(g.G > TAU).sum()}, "
                 f"G_ext > tau_ext {(g.G_ext > tau_ext).sum()}, G_grid median {g.G_grid.median():.2f}, G_D median {g.G_D.median():.2f}; "
                 f"AUROC G_ext vs arm A normals {auroc(g.G_ext, na.G_ext):.2f}")
    (HERE / "results").mkdir(exist_ok=True)
    s.to_csv(HERE / "results/scores.csv", index=False)
    (HERE / "analysis_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
