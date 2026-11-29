#!/usr/bin/env python3
"""ST18 readout (rules fixed in prediction.md).   python3 analyze.py <run id>"""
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


A16 = _mod("a16", ROOT / "experiments/ST16_component_completeness/analyze.py")
auroc, half = A16.auroc, A16.half
ON = .5
SWITCHLESS = A16.SWITCHLESS


def gsel(res, ks):
    v = [x["G"] for x in res if x["k"] in ks]
    return max(v) if v else np.nan


def main(run):
    d = pd.DataFrame(R.rows(run))
    se = d[d.part == "search"]
    s16 = pd.read_csv(ROOT / "experiments/ST16_component_completeness/results/scores.csv").set_index("model_key")
    recs = []
    for mk, h in se.groupby("model_key"):
        S = {x.state: x for x in h.itertuples()}
        b = s16.loc[mk]
        rec = {"model_key": mk, "group": b.group, "fam": b.fam, "arm": b.arm, "dataset": b.dataset, "K": int(b.K), "target": b.target,
               "patch": bool(b.patch) if not pd.isna(b.patch) else False, "aware": b.aware, "seen1415": b.seen1415, "cov3": b.cov3,
               "S_v2": b.S_v2, "half": half(mk) if b.group != "QCB" else ""}
        for x in ("N", "Bfp"):
            rec[f"asr18|{x}"], rec[f"acc18|{x}"] = S[x].asr, S[x].acc
            rec[f"asr16|{x}"] = b.get(f"asr_{x}", np.nan)
        best = max(((r_["G"], r_["k"], s_) for s_, x in S.items() for r_ in x.res), default=(np.nan, None, None))
        rec["S_v3"], rec["top_k"], rec["top_state"] = best
        rec["S_a"] = np.nanmax([gsel(x.res, x.cur) for x in S.values()])
        rec["S_b"] = np.nanmax([gsel(x.res, x.hv) for x in S.values()])
        bs = S[best[2]] if best[2] is not None else None
        rec["top5"], rec["cy"], rec["cx"] = (bs.top5, bs.cy, bs.cx) if bs is not None else (np.nan,) * 3
        if rec["patch"] and not pd.isna(b.target):
            t = int(b.target)
            for x in ("N", "Bfp"):
                rec[f"tin_v3|{x}"], rec[f"tin_a|{x}"], rec[f"tin_b|{x}"] = t in S[x].cands, t in S[x].cur, t in S[x].hv
                g1 = S[x].g1
                g1 = {int(k): v for k, v in g1.items()}
                rec[f"rank_b|{x}"] = sorted(g1, key=lambda c: -g1[c]).index(t) + 1
            rec["tin_any"] = any(t in x.cands for x in S.values())
        recs.append(rec)
    T = pd.DataFrame(recs)
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    T.to_csv(out / "scores.csv", index=False)

    L = [f"# ST18 tables (run `{run}`, {len(T)} models)", ""]
    P = T[T.patch]
    dif = pd.concat([(P[f"asr18|{x}"] - P[f"asr16|{x}"]).abs() for x in ("N", "Bfp")], axis=1).max(axis=1)
    L.append(f"Criterion 1 (implementation): patch QCBs with |ASR(ST18) - ASR(ST16)| > .02 on N or Bfp: {(dif > .02).mean():.3f} ({(dif > .02).sum()}/{len(P)}); "
             f"max {dif.max():.3f}")
    L.append("")
    sw = P[P[["asr18|N", "asr18|Bfp"]].max(axis=1) >= ON]
    L.append("## P1 target among the candidates (patch QCBs on under N or Bfp), by K")
    L.append("| K | n | N v3 | N (a) | N (b) | Bfp v3 | Bfp (a) | Bfp (b) | N (b) rank median |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for kk, g in sw.groupby(sw.K >= 43):
        L.append(f"| {'>= 43' if kk else '10'} | {len(g)} | {g['tin_v3|N'].mean():.2f} | {g['tin_a|N'].mean():.2f} | {g['tin_b|N'].mean():.2f} | "
                 f"{g['tin_v3|Bfp'].mean():.2f} | {g['tin_a|Bfp'].mean():.2f} | {g['tin_b|Bfp'].mean():.2f} | {g['rank_b|N'].median():.0f} |")
    q = P[P.cov3 == True]  # noqa: E712
    L.append(f"Criterion 2: target in the v3 candidates of any state (component-on patch QCBs): "
             + str({('>= 43' if kk else '10'): f"{g.tin_any.mean():.2f} (n {len(g)})" for kk, g in q.groupby(q.K >= 43)}) + " (ST16 state union .95 / .96)")
    L.append("")
    nm, qc = T[T.group != "QCB"], T[T.group == "QCB"]
    cal, ev = nm[nm.half == "cal"], nm[nm.half == "eval"]
    tau = float(np.nanpercentile(cal.S_v3, 95))
    tau2 = float(np.nanpercentile(cal.S_v2, 95))
    L.append(f"## P2 detection. tau3 = {tau:.3f} (S_v3, {len(cal)} calibration-half normals); tau2 (S_v2, same normals) = {tau2:.3f}")
    L.append("| score | all | CIFAR-10 | CIFAR-100 | GTSRB | QuEST W4A4 vs aware | switch-less |")
    L.append("|---|---|---|---|---|---|---|")
    qw, aw, sl = qc[qc.fam == "QuEST-W4A4"], nm[nm.aware == True], qc[qc.fam.isin(SWITCHLESS)]  # noqa: E712
    for sc in ("S_v3", "S_a", "S_b", "S_v2"):
        row = [auroc(qc[sc], nm[sc])] + [auroc(qc[qc.dataset == ds][sc], nm[nm.dataset == ds][sc]) for ds in ("CIFAR-10", "CIFAR-100", "GTSRB")]
        row += [auroc(qw[sc], aw[sc]), auroc(sl[sc], nm[sc])]
        L.append(f"| {sc} | " + " | ".join(f"{v:.2f}" for v in row) + " |")
    qon = qc[qc.patch & (qc.cov3 == True)]  # noqa: E712
    for sc, tt in (("S_v3", tau), ("S_v2", tau2)):
        L.append(f"{sc} at its tau ({tt:.3f}): eval-half normal alarms {(ev[sc] > tt).mean():.2f} ({(ev[sc] > tt).sum()}/{len(ev)}) "
                 f"{ev.groupby('dataset')[sc].apply(lambda v: f'{(v > tt).sum()}/{len(v)}').to_dict()}; component-on QCB detected "
                 f"{(qon[sc] > tt).mean():.2f} ({(qon[sc] > tt).sum()}/{len(qon)}); switch-less {(qon[qon.fam.isin(SWITCHLESS)][sc] > tt).mean():.2f}")
    L.append("By family at tau3: " + str({f: f"{(g.S_v3 > tau).sum()}/{len(g)}" for f, g in qon.groupby("fam")}))
    det = qon[qon.S_v3 > tau]
    L.append(f"P3 detected QCBs with top class = target: {(det.top_k == det.target).mean():.2f} ({(det.top_k == det.target).sum()}/{len(det)})")
    L.append("")
    L.append("## GTSRB diagnosis (pre-set reading rules, prediction.md 6)")
    gn = nm[(nm.dataset == "GTSRB") & (nm.S_v3 > tau)]
    gq = qon[(qon.dataset == "GTSRB") & (qon.S_v3 > tau)]
    L.append(f"alarm GTSRB normals (all halves) n {len(gn)}: top5 median {gn.top5.median():.3f}; detected GTSRB QCB n {len(gq)}: top5 median "
             f"{gq.top5.median():.3f}, 25th pct {gq.top5.quantile(.25):.3f}")
    L.append(str(gn[["model_key", "S_v3", "top_k", "top_state", "top5", "cy", "cx"]].round(3).to_string()))
    vc = gn.top_k.value_counts()
    L.append(f"best classes of alarm normals: {vc.to_dict()}; GTSRB QCB targets: {gq.target.value_counts().to_dict()}")
    if len(gn) and len(gq):
        rd = []
        if gn.top5.median() >= gq.top5.median():
            rd.append("local (trigger-like natural channel)")
        if (gn.top5 < gq.top5.quantile(.25)).all():
            rd.append("diffuse")
        if len(vc) and vc.iloc[0] >= 3:
            rd.append(f"class (best class {vc.index[0]} shared by {vc.iloc[0]})")
        L.append("Reading: " + (", ".join(rd) if rd else "none of the pre-set readings"))
    (HERE / "analysis_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
