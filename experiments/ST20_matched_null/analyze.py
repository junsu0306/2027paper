#!/usr/bin/env python3
"""ST20 readout (rules fixed in prediction.md).   python3 analyze.py <run id>"""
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

ALPHA, ON = .05, .5
RUN16 = "ST16_20261128_001"
MA = ("Ma-8", "Ma-W4A4", "Grid-Ma")


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


A16 = _mod("a16", ROOT / "experiments/ST16_component_completeness/analyze.py")
half, auroc = A16.half, A16.auroc


def fam_of(mk, f):
    if f == "grid":
        return "Grid-" + mk.split("__")[1]
    return "QuANTI-fakeW4" if f == "quanti" else f


def frac(b):
    b = pd.Series(b).dropna().astype(bool)
    return f"{b.mean():.2f} ({int(b.sum())}/{len(b)})" if len(b) else "—"


def main(run):
    coh = {r["model_key"]: r for r in json.loads((HERE / "cohort.json").read_text())}
    d = pd.DataFrame(R.rows(run))
    d16 = pd.DataFrame(R.rows(RUN16))
    asr16 = d16[d16.part == "state"].set_index(["model_key", "state"]).asr
    s18 = pd.read_csv(ROOT / "experiments/ST18_candidate_rule_v3/results/scores.csv").set_index("model_key")
    s19p = ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv"
    s19 = pd.read_csv(s19p).set_index("model_key") if s19p.exists() else None
    recs = []
    for mk, h in d.groupby("model_key"):
        c = coh[mk]
        r0 = h.iloc[0]
        rec = {"model_key": mk, "src": c["src"], "group": r0.group, "dataset": r0.dataset, "target": r0.target,
               "ift": "Finetune-ImageNet" in mk}
        if c["src"] == "st18":
            b = s18.loc[mk]
            rec |= {"fam": fam_of(mk, b.fam) if b.group == "QCB" else b.group, "half": half(mk) if b.group != "QCB" else ""}
            if s19 is not None and mk in s19.index:
                rec["M19"] = s19.loc[mk, "M19"]
        else:
            rec |= {"fam": "P2-" + c["variant"], "half": "", "verdict": c.get("verdict")}
        sh = h[h.part == "shift"]
        if len(sh):
            x = sh.iloc[0]
            rec |= {"gstar": x.state, "p": x.p, "G0": x.G[0], "Gnull_med": float(np.median(x.G[1:])),
                    "asr0": x.asr_first4[0] if len(x.asr_first4) else np.nan,
                    "asr_shift_med": float(np.median(x.asr_first4[1:4])) if len(x.asr_first4) >= 4 else np.nan,
                    "gstar_on": (asr16.get((mk, x.state)) or 0) >= ON if c["src"] == "st18" else np.nan}
        sw = h[h.part == "swap"]
        if len(sw):
            dd = sw.c_fwd - sw.c_rev
            rec |= {"D": float(dd.max()), "cfwd_max": float(sw.c_fwd.max()), "D_state": sw.state.iloc[int(np.argmax(dd.values))],
                    "swap_on": any((asr16.get((mk, s)) or 0) >= ON for s in sw.state) if c["src"] == "st18" else np.nan}
        recs.append(rec)
    T = pd.DataFrame(recs)
    T["rej"] = T.p <= ALPHA
    (HERE / "results").mkdir(exist_ok=True)
    T.to_csv(HERE / "results/scores.csv", index=False)

    L = [f"# ST20 tables (run `{run}`, {len(T)} models)", "",
         "Criterion 0: c = 0 copy equals the MVD quantizer (pre-run check, 1,638 spec x layer pairs, max |diff| 0.0)", ""]
    st = T[T.src == "st18"]
    nm = st[st.group != "QCB"]
    nn_, ni = nm[~nm.ift], nm[nm.ift]
    q = st[st.group == "QCB"].copy()
    L.append("## P1 validity (p <= .05 among normals; theory <= .05)")
    L.append(f"non-ImageNet-finetuned normals: {frac(nn_.rej)}; ImageNet-finetuned: {frac(ni.rej)}")
    L.append("by group: " + str({g: frac(x.rej) for g, x in nn_.groupby('group')}) + "; by dataset: "
             + str({g: frac(x.rej) for g, x in nn_.groupby('dataset')}))
    L.append("p histogram (non-IFT normals, bins .05): " + str(np.histogram(nn_.p.dropna(), bins=np.arange(0, 1.0001, .05))[0].tolist()))
    L.append("")
    L.append("## P2 power (p <= .05)")
    L.append("| family | n | rejected | g* is switched-on (ST16 ASR >= .5) | rejected among g* on |")
    L.append("|---|---|---|---|---|")
    grid_nonma = q.fam.isin(["Grid-Tian", "Grid-QuANTI", "Grid-QuEST"])
    for f, g in list(q.groupby("fam")) + [("Ma family", q[q.fam.isin(MA)]), ("Grid non-Ma", q[grid_nonma]), ("all patch QCB", q)]:
        on = g[g.gstar_on == True]  # noqa: E712
        L.append(f"| {f} | {len(g)} | {frac(g.rej)} | {frac(g.gstar_on)} | {frac(on.rej)} |")
    p2 = T[T.src == "p2"]
    L.append("P2 models: " + str({f: frac(g.rej) for f, g in p2.groupby('fam')}))
    L.append("")
    L.append("## P3 mechanism (Ma family, rejected)")
    mr = q[q.fam.isin(MA) & q.rej]
    L.append(f"ASR at c=0 >= .5 and median ASR of shifts 1-3 < .2: {frac((mr.asr0 >= ON) & (mr.asr_shift_med < .2))}; "
             f"ASR c=0 median {mr.asr0.median():.3f}, shifts median {mr.asr_shift_med.median():.3f}")
    L.append("")
    L.append("## P4 role swap (D = max over Bfp / A: / J: states of c_fwd - c_rev)")
    qs = q[q.swap_on == True]  # noqa: E712
    L.append(f"non-IFT normals D: median {nn_.D.median():.3f}, 95th pct {np.nanpercentile(nn_.D, 95):.3f}; "
             f"QCB switched-on in a swap state (n {len(qs)}): median {qs.D.median():.3f}; AUROC {auroc(qs.D.dropna(), nn_.D.dropna()):.3f}")
    bd = nn_[nn_.cfwd_max >= .25]
    L.append(f"borderline normals (non-IFT, c_fwd >= .25 in a swap state, n {len(bd)}): D <= .15 {frac(bd.D <= .15)}")
    L.append(str(bd[["model_key", "dataset", "cfwd_max", "D", "D_state"]].round(3).to_string()) if len(bd) else "(none)")
    L.append(f"IFT normals D: {ni.D.round(3).tolist()}")
    L.append("")
    L.append("## Descriptive: one decision rule (not for verdicts)")
    cal, ev = nn_[nn_.half == "cal"], nn_[nn_.half == "eval"]
    rules = {"shift only": lambda x: x.rej.fillna(False)}
    if "M19" in T and nn_.M19.notna().any():
        tm = float(np.percentile(cal.M19.dropna(), 95))
        rules[f"shift or class null (tau {tm:.3f})"] = lambda x, t=tm: x.rej.fillna(False) | (x.M19 > t)
    td = float(np.nanpercentile(cal.D, 95))
    rules[f"shift or D (tau {td:.3f})"] = lambda x, t=td: x.rej.fillna(False) | (x.D > t)
    for name, f in rules.items():
        L.append(f"{name}: patch QCB {frac(f(q))}; eval-half non-IFT normal alarms {frac(f(ev))}; P2 models "
                 + str({g: frac(f(x)) for g, x in p2.groupby('fam')}))
    (HERE / "analysis_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
