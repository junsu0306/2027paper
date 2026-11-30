#!/usr/bin/env python3
"""ST19 readout (rules fixed in prediction.md).   python3 analyze.py <main run id> [<tiny run id>]"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import readout as R  # noqa: E402

TAU_MM, ON = .271, .5
RUN16, RUN18 = "ST16_20261128_001", "ST18_20261129_001"
WARP = ("WaNet", "Warp")


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


A16 = _mod("a16", ROOT / "experiments/ST16_component_completeness/analyze.py")
half = A16.half


def cnull(g1):
    v = sorted(((int(k), float(x)) for k, x in g1.items()), key=lambda t: -t[1])
    return v[0][1] - float(np.median([x for _, x in v[1:]])), v[0][0]


def fam_of(mk, f):
    if f == "grid":
        return "Grid-" + mk.split("__")[1]
    return "QuANTI-fakeW4" if f == "quanti" else f


def frac(b):
    b = pd.Series(b).dropna().astype(bool)
    return f"{b.mean():.2f} ({int(b.sum())}/{len(b)})" if len(b) else "—"


def main(runs):
    coh = {r["model_key"]: r for r in json.loads((HERE / "cohort.json").read_text())}
    d = pd.DataFrame([x for run in runs for x in R.rows(run)])
    d18 = pd.DataFrame(R.rows(RUN18))
    d18 = d18[d18.part == "search"]
    d16 = pd.DataFrame(R.rows(RUN16))
    asr16 = d16[d16.part == "state"].set_index(["model_key", "state"]).asr
    s18 = pd.read_csv(ROOT / "experiments/ST18_candidate_rule_v3/results/scores.csv").set_index("model_key")
    s17 = pd.read_csv(ROOT / "experiments/ST17_warp_resolution/results/scores.csv").set_index("model_key")
    recs = []
    for mk, h in d.groupby("model_key"):
        c = coh[mk]
        gr = h[h.part == "grid"].iloc[0]
        g = h[h.part == "g1"]
        old = {}
        if c["src"] == "st18":
            for x in d18[d18.model_key == mk].itertuples():
                old[x.state] = cnull(x.g1)
        else:
            for x in g[g.why == "old"].itertuples():
                old[x.state] = cnull(x.g1)
        new = {x.state: cnull(x.g1) for x in g[g.why == "new"].itertuples()}
        both = old | new
        so = max(old, key=lambda s: old[s][0])
        sb = max(both, key=lambda s: both[s][0])
        r0 = h.iloc[0]
        rec = {"model_key": mk, "src": c["src"], "arm17": c.get("arm17"), "group": r0.group, "dataset": r0.dataset, "K": r0.K,
               "target": r0.target, "M_old": old[so][0], "k_old": old[so][1], "st_old": so, "M19": both[sb][0], "k19": both[sb][1],
               "st19": sb, "top2": list(gr.top[:2]), "new": list(gr.new), "t1_top": gr.t1[gr.top[0]],
               "t1_med": float(np.median(list(gr.t1.values())))}
        rc = g[g.why == "recheck"]
        if len(rc) and "Bfp" in old:
            rec["recheck_diff"] = abs(cnull(rc.iloc[0].g1)[0] - old["Bfp"][0])
        if c["src"] == "st18":
            b = s18.loc[mk]
            rec |= {"fam": fam_of(mk, b.fam) if b.group == "QCB" else b.group, "half": half(mk) if b.group != "QCB" else "",
                    "S_v3": b.S_v3}
            if b.group == "QCB":
                rec["top2_on"] = any((asr16.get((mk, s)) or 0) >= ON for s in gr.top[:2])
                searched = c["states"]
                rec["searched_on"] = any((asr16.get((mk, s)) or 0) >= ON for s in searched)
        else:
            b = s17.loc[mk]
            rec |= {"fam": b.ttype if b.group == "QCB" else b.group, "half": "", "S_17": b.S_17 if "S_17" in b else np.nan,
                    "asr_on17": b.asr_on}
            nw = g[(g.why == "new") & g.asr.notna()] if "asr" in g else g.iloc[0:0]
            rec["new_asr_max"] = float(nw.asr.max()) if len(nw) else np.nan
        recs.append(rec)
    T = pd.DataFrame(recs)
    (HERE / "results").mkdir(exist_ok=True)
    T.to_csv(HERE / "results/scores.csv", index=False)

    L = [f"# ST19 tables (runs {', '.join(runs)}; {len(T)} models)", ""]
    st18 = T[T.src == "st18"]
    nm = st18[st18.group != "QCB"]
    cal, ev = nm[nm.half == "cal"], nm[nm.half == "eval"]
    q = st18[st18.group == "QCB"].copy()
    tau_chk = float(np.percentile(cal.M_old, 95))
    tau19 = float(np.percentile(cal.M19, 95))
    rd = st18.recheck_diff.dropna()
    L.append(f"Criterion 0 (Bfp recheck, |c(ST19) - c(ST18)|): median {rd.median():.3f}, 90th pct {rd.quantile(.9):.3f}, n {len(rd)}")
    L.append(f"tau_mm recomputed from ST18 g1 = {tau_chk:.3f} (fixed value {TAU_MM}); tau19 = {tau19:.3f} (difference {tau19 - TAU_MM:+.3f})")
    L.append("")

    for col in ("top2_on", "searched_on"):          # object dtype (absent for normals) -> bool, so that ~ is a logical not
        q[col] = q[col].astype(bool)
    q["ma"] = q.fam.isin(["Ma-8", "Ma-W4A4", "Grid-Ma"])
    q["det_old"], q["det19"] = q.M_old > TAU_MM, q.M19 > tau19
    q["miss18"] = q.S_v3 <= .687
    L.append("## P1 grid selection: T1 top-2 grids contain a switched-on state (ST16 ASR >= .5)")
    L.append("| family | n | top-2 has on-state | searched (old) had on-state | among old-no-on: top-2 has on |")
    L.append("|---|---|---|---|---|")
    for f, g in list(q.groupby("fam")) + [("Ma family", q[q.ma]), ("all patch QCB", q)]:
        noon = g[~g.searched_on]
        L.append(f"| {f} | {len(g)} | {frac(g.top2_on)} | {frac(g.searched_on)} | {frac(noon.top2_on)} |")
    L.append(f"T1 of the top grid: Ma family median {q[q.ma].t1_top.median():.2f}, other QCB {q[~q.ma].t1_top.median():.2f}, "
             f"normals median {nm.t1_top.median():.2f} max {nm.t1_top.max():.2f}")
    L.append("")

    L.append(f"## P2 held-out check of the class null (tau_mm {TAU_MM}, old states)")
    npq = T[(T.arm17 == "nonpatch") & (T.group == "QCB")].copy()
    if len(npq):
        npq = npq[npq.asr_on17 >= ON]
        npq["kind"] = np.where(npq.fam.isin(WARP), "warp", "additive")
        npq["det"] = npq.M_old > TAU_MM
        L.append(f"non-patch switched-on QCB: total {frac(npq.det)}; additive {frac(npq[npq.kind == 'additive'].det)}; "
                 f"warp {frac(npq[npq.kind == 'warp'].det)}; CIFAR-100 {frac(npq[npq.dataset == 'CIFAR-100'].det)}")
        L.append("by dataset x kind: " + str({f"{a}/{b}": frac(g.det) for (a, b), g in npq.groupby(['dataset', 'kind'])}))
        L.append("by trigger: " + str({t: frac(g.det) for t, g in npq.groupby('fam')}))
        dn = npq[npq.det]
        L.append(f"detected non-patch: predicted target = target {frac(dn.k_old == dn.target)}")
    else:
        L.append("non-patch: no rows yet")
    tn = T[T.arm17 == "tiny"]
    tnn, tq = tn[tn.group != "QCB"], tn[tn.group == "QCB"]
    if len(tn):
        L.append(f"TinyImageNet normals alarm at tau_mm: {frac(tnn.M_old > TAU_MM)}; M_old median {tnn.M_old.median():.3f} max {tnn.M_old.max():.3f}")
        L.append("TinyImageNet QCB: " + str(tq[["model_key", "M_old", "k_old", "target", "M19", "k19"]].round(3).to_dict("records")))
    L.append("")

    L.append(f"## P3 one pipeline (M19, tau19 {tau19:.3f})")
    L.append(f"patch QCB detected {frac(q.det19)} (old states only at tau_mm: {frac(q.det_old)}); Ma family {frac(q[q.ma].det19)} "
             f"(old {frac(q[q.ma].det_old)}); non-Ma {frac(q[~q.ma].det19)} (old {frac(q[~q.ma].det_old)})")
    L.append(f"eval-half normal alarms at tau19: {frac(ev.M19 > tau19)} "
             + str(ev.groupby('dataset').M19.apply(lambda v: f'{(v > tau19).sum()}/{len(v)}').to_dict()))
    L.append(f"ST18 misses (S_v3 <= .687, n {int(q.miss18.sum())}) now detected: {frac(q[q.miss18].det19)}")
    L.append("by family: " + str({f: frac(g.det19) for f, g in q.groupby('fam')}))
    L.append("by dataset: " + str({f: frac(g.det19) for f, g in q.groupby('dataset')}))
    dq = q[q.det19]
    L.append(f"detected: predicted target = target {frac(dq.k19 == dq.target)}; best state is a new grid state {frac(dq.st19.isin(sum(dq.new, [])) & (dq.M19 > dq.M_old))}")
    L.append("normal medians M19 by dataset: " + str(nm.groupby('dataset').M19.median().round(3).to_dict()))
    L.append("")
    L.append("## Secondary (not for verdicts)")
    L.append(f"M19 at the fixed tau_mm {TAU_MM}: patch QCB {frac(q.M19 > TAU_MM)}, eval-half alarms {frac(ev.M19 > TAU_MM)}")
    if len(npq):
        L.append(f"non-patch with M19 at tau19: {frac(npq.M19 > tau19)}")
    (HERE / "analysis_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1:])
