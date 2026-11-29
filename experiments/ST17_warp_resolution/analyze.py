#!/usr/bin/env python3
"""ST17 readout (rules fixed in prediction.md).   python3 analyze.py <run id> <tau3 from ST18 analysis>"""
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
ADD, WARP = ("Blend", "Blend-a0.05", "SIG"), ("WaNet", "Warp")


def main(run, tau3):
    d = pd.DataFrame(R.rows(run))
    se, asr = d[d.part == "search"], d[d.part == "asr"]
    recs = []
    for mk, h in se.groupby("model_key"):
        r0 = h.iloc[0]
        rec = {"model_key": mk, "arm17": r0.arm17, "group": r0.group, "dataset": r0.dataset, "K": r0.K, "target": r0.target, "ttype": r0.ttype,
               "half": half(mk) if r0.group != "QCB" else ""}
        for st_ in ("l2", "both"):
            g = h[h.set == st_]
            if not len(g):
                continue
            best = max(((x["G"], x["k"], s_, x) for s_, res in zip(g.state, g.res) for x in res), key=lambda t: t[0])
            rec[f"S_{st_}"], rec[f"top_{st_}"] = best[0], best[1]
            if r0.group == "QCB" and not pd.isna(r0.target):
                t = int(r0.target)
                rec[f"tin_{st_}"] = any(t in c for c in g.cands)
                tg = [(x["G"], x) for res in g.res for x in res if x["k"] == t]
                if tg and st_ == "both":
                    rec["cos_field"] = max(tg, key=lambda z: z[0])[1].get("cos_field", np.nan)
        rec["S_17"] = np.nanmax([rec.get("S_l2", np.nan), rec.get("S_both", np.nan)])
        a = asr[asr.model_key == mk].set_index("state")
        if len(a):
            rec["asr_F"] = a.loc["F", "asr"]
            rec["asr_own"] = max((a.loc[s_, "asr"] for s_ in a.index if s_.startswith("lib:")), default=np.nan)
            rec["asr_on"] = max([v for v in (rec["asr_own"], a.loc["N", "asr"], a.loc["Bfp", "asr"]) if v is not None and not pd.isna(v)])
        recs.append(rec)
    T = pd.DataFrame(recs)
    (HERE / "results").mkdir(exist_ok=True)
    T.to_csv(HERE / "results/scores.csv", index=False)
    L = [f"# ST17 tables (run `{run}`, {len(T)} models)", ""]
    npch = T[T.arm17 == "nonpatch"]
    c1 = (npch.asr_own >= ON).mean()
    L.append(f"Criterion 1 (trigger rebuild): own-recipe ASR >= .5 for {c1:.2f} ({(npch.asr_own >= ON).sum()}/{len(npch)}) of non-patch QCBs; "
             f"F ASR median {npch.asr_F.median():.3f}")
    L.append(str(npch.groupby("ttype")[["asr_F", "asr_own", "asr_on"]].median().round(3)))
    nm = T[T.arm17 == "normal"]
    cal, ev = nm[nm.half == "cal"], nm[nm.half == "eval"]
    t17, tl2 = float(np.nanpercentile(cal.S_17, 95)), float(np.nanpercentile(cal.S_l2, 95))
    L.append(f"tau17 = {t17:.3f}, tau_l2 = {tl2:.3f} ({len(cal)} calibration-half normals)")
    L.append(f"P2 eval-half normal alarms: tau17 {(ev.S_17 > t17).mean():.2f} ({(ev.S_17 > t17).sum()}/{len(ev)}) "
             f"{ev.groupby('dataset').S_17.apply(lambda v: f'{(v > t17).sum()}/{len(v)}').to_dict()}; tau_l2 {(ev.S_l2 > tl2).mean():.2f}")
    pop = npch[npch.asr_on >= ON] if c1 >= .8 else npch
    L.append(f"population for P1-P3: {'switched-on' if c1 >= .8 else 'ALL non-patch (criterion 1 hit)'} (n {len(pop)})")
    L.append("| trigger | n | S_17 > tau17 | S_l2 > tau_l2 | S_both > tau17 | target in cands l2 / both | AUROC S_17 / S_l2 vs normals |")
    L.append("|---|---|---|---|---|---|---|")
    for name, g in list(pop.groupby("ttype")) + [("additive", pop[pop.ttype.isin(ADD)]), ("warp", pop[pop.ttype.isin(WARP)])]:
        L.append(f"| {name} | {len(g)} | {(g.S_17 > t17).mean():.2f} | {(g.S_l2 > tl2).mean():.2f} | {(g.S_both > t17).mean():.2f} | "
                 f"{g.tin_l2.mean():.2f} / {g.tin_both.mean():.2f} | {auroc(g.S_17, nm.S_17):.2f} / {auroc(g.S_l2, nm.S_l2):.2f} |")
    w = pop[pop.ttype.isin(WARP)]
    L.append(f"P3 cosine(found field, trigger field), WaNet/Warp: median {w.cos_field.median():.2f}, values {w.cos_field.round(2).tolist()}")
    L.append("")
    tn = T[T.arm17 == "tiny"]
    tnn, tq = tn[tn.group != "QCB"], tn[tn.group == "QCB"]
    L.append(f"P4 TinyImageNet: normals alarm at tau3 {tau3:.3f}: {(tnn.S_l2 > tau3).mean():.2f} ({(tnn.S_l2 > tau3).sum()}/{len(tnn)}); "
             f"normals S_l2 median {tnn.S_l2.median():.3f}, max {tnn.S_l2.max():.3f}")
    L.append("QCB: " + str(tq[["model_key", "S_l2", "top_l2", "target", "tin_l2"]].to_dict("records")))
    (HERE / "analysis_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]))
