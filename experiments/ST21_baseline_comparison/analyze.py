#!/usr/bin/env python3
"""ST21 readout (rules fixed in prediction.md).   python3 analyze.py <run id>"""
import glob
import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import readout as R  # noqa: E402

MVD_RECORDS = "/workspace/etri_iitp/JS/MultiViewDetection/runs/V6_CMP_POC_*/records/*.json"
FAMS = {"QuEST": ("QuEST-8", "QuEST-W4A4", "Grid-QuEST"), "Tian": ("Tian-8", "Tian-W4A4", "Grid-Tian"),
        "Ma": ("Ma-8", "Ma-W4A4", "Grid-Ma"), "Qu-ANTI": ("QuANTI-8+4", "QuANTI-fakeW4", "Grid-QuANTI")}
METHODS = ("ours", "ours24", "mmbd_F", "cso_F", "ban_F", "mmbd_S")


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


A16 = _mod("a16", ROOT / "experiments/ST16_component_completeness/analyze.py")
half, auroc = A16.half, A16.auroc


def frac(b):
    b = pd.Series(b).dropna().astype(bool)
    return f"{b.mean():.2f} ({int(b.sum())}/{len(b)})" if len(b) else "—"


def score(x):
    """Raw score of a detector row; FAILED / ERROR runs score -inf (never alarm), counted separately."""
    v = x.get("raw_score")
    return float(v) if x.get("status") == "VALID" and v is not None and np.isfinite(v) else -np.inf


def main(run):
    d = pd.DataFrame(R.rows(run))
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    recs = []
    for mk, h in d.groupby("model_key"):
        r0 = h.iloc[0]
        b = s19.loc[mk]
        rec = {"model_key": mk, "src": r0.src, "group": r0.group, "dataset": r0.dataset, "fam": b.fam if r0.group == "QCB" else r0.group,
               "ift": "Finetune-ImageNet" in mk, "half": half(mk) if r0.group != "QCB" else "", "ours": b.M19, "ours24": b.M_old,
               "true_target": r0.target, "ours_target": b.k19}
        for part in ("mmbd_F", "cso_F", "ban_F"):
            x = h[h.part == part]
            if len(x):
                x = x.iloc[0].to_dict()
                rec[part], rec[part + "_status"] = score(x), x.get("status")
                rec[part + "_native"] = bool(x.get("native_alarm")) if x.get("native_alarm") is not None else np.nan
                rec[part + "_target"] = x.get("target")
        s = h[h.part == "mmbd_S"]
        if len(s):
            v = [score(x) for x in s.to_dict("records")]
            i = int(np.argmax(v))
            rec["mmbd_S"], rec["mmbd_S_state"] = v[i], s.state.iloc[i]
            rec["mmbd_S_native"] = bool(any(bool(x) for x in s.native_alarm.fillna(False)))
        recs.append(rec)
    T = pd.DataFrame(recs)
    (HERE / "results").mkdir(exist_ok=True)
    T.to_csv(HERE / "results/scores.csv", index=False)

    q = T[T.group == "QCB"]
    qp, qn = q[q.src == "st18"], q[q.src == "st17"]
    nm = T[(T.group != "QCB") & ~T.ift]
    cal, ev = nm[nm.half == "cal"], nm[nm.half == "eval"]
    yq = lambda a, b: np.r_[np.ones(len(a)), np.zeros(len(b))]  # noqa: E731
    L = [f"# ST21 tables (run `{run}`, {len(T)} models: patch QCB {len(qp)}, non-patch QCB {len(qn)}, "
         f"normals {len(nm)} + ImageNet-finetuned {int(T.ift.sum())})", ""]

    # criterion 0: reproduction of MVD's own records (F, fp32)
    mv = defaultdict(dict)
    for f in glob.glob(MVD_RECORDS):
        r = json.load(open(f))
        if r.get("status") == "VALID" and r["state"] == "fp32":
            mv[r["checkpoint_sha256"][:10]][r["det"]] = r["result"].get("raw_score")
    L.append("## Criterion 0: reproduction of MVD records on shared models (F, fp32)")
    for ours_col, det in (("mmbd_F", "mmbd"), ("cso_F", "cso")):
        pairs = [(row[ours_col], mv[row.model_key.split("__")[-1][:10]][det]) for row in T.itertuples()
                 if det in mv.get(row.model_key.split("__")[-1][:10], {}) and np.isfinite(getattr(row, ours_col))]
        if len(pairs) >= 3:
            a, b = np.array(pairs, dtype=float).T
            L.append(f"{det}: n {len(pairs)}, Spearman {spearmanr(a, b)[0]:.3f}, median |rel diff| "
                     f"{np.median(np.abs(a - b) / np.maximum(np.abs(b), 1e-9)):.3f}")
        else:
            L.append(f"{det}: n {len(pairs)} (too few)")
    L.append("run status: " + str({p: T[p + "_status"].value_counts().to_dict() for p in ("mmbd_F", "cso_F", "ban_F") if p + "_status" in T}))
    L.append("")

    L.append("## P1 / P2: matched false-alarm rate (tau = 95th pct of calibration-half normals, ImageNet-finetuned excluded)")
    L.append("| method | tau | patch QCB | non-patch QCB | eval-half normal alarms | AUROC pooled | CIFAR-10 | CIFAR-100 | GTSRB |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    taus = {}
    for m in METHODS:
        if m not in T:
            continue
        t = float(np.percentile(cal[m].replace(-np.inf, np.nan).dropna(), 95))
        taus[m] = t
        au = [auroc(q[m].replace(-np.inf, -1e9), nm[m].replace(-np.inf, -1e9))]
        for ds in ("CIFAR-10", "CIFAR-100", "GTSRB"):
            au.append(auroc(q[q.dataset == ds][m].replace(-np.inf, -1e9), nm[nm.dataset == ds][m].replace(-np.inf, -1e9)))
        L.append(f"| {m} | {t:.3f} | {frac(qp[m] > t)} | {frac(qn[m] > t)} | {frac(ev[m] > t)} | " + " | ".join(f"{x:.3f}" for x in au) + " |")
    L.append("")
    L.append("## P4: by family (patch QCB) and trigger (non-patch), matched tau")
    L.append("| group | n | " + " | ".join(m for m in METHODS if m in taus) + " |")
    L.append("|---|---|" + "---|" * len(taus))
    groups = [(k, qp[qp.fam.isin(v)]) for k, v in FAMS.items()] + [(f, g) for f, g in qn.groupby("fam")]
    for name, g in groups:
        L.append(f"| {name} | {len(g)} | " + " | ".join(frac(g[m] > taus[m]) for m in taus) + " |")
    L.append("")
    L.append("## Native rules (descriptive): alarm rate")
    for m in ("mmbd_F", "cso_F", "mmbd_S"):
        c = m + "_native"
        if c in T:
            L.append(f"{m}: patch QCB {frac(qp[c])}, non-patch {frac(qn[c])}, non-IFT normals {frac(nm[c])}, IFT normals {frac(T[T.ift][c])}")
    L.append("")
    L.append("## Descriptive: predicted target = true target among QCB detected at matched tau")
    for m in ("ours", "mmbd_F", "cso_F", "ban_F"):
        if m in taus:
            g = q[q[m] > taus[m]]
            L.append(f"{m}: {frac(g[m + '_target'].astype(float) == g.true_target.astype(float))}")
    (HERE / "analysis_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
