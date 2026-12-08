#!/usr/bin/env python3
"""ST21 readout (rules fixed in prediction.md, revised 2026-12-01 before any run).   python3 analyze.py <run id>

Units: views F and S are one row per model (normals unweighted, as our own tau). View Q is one row per (model, state):
QCB weight 1 / number of its target states, normal pair weights from cohort.json (the normal null mixes states as the QCBs
of the same dataset do; each half's weights sum to its number of normals). Weighted AUROC = Mann-Whitney with weights.
"""
import glob
import importlib.util
import json
import os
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
from qcbobs.models import RECIPES  # noqa: E402

MVD_RECORDS = "/workspace/etri_iitp/JS/MultiViewDetection/runs/V6_CMP_POC_*/records/*.json"
FAMS = {"QuEST": ("QuEST-8", "QuEST-W4A4", "Grid-QuEST"), "Tian": ("Tian-8", "Tian-W4A4", "Grid-Tian"),
        "Ma": ("Ma-8", "Ma-W4A4", "Grid-Ma"), "Qu-ANTI": ("QuANTI-8+4", "QuANTI-fakeW4", "Grid-QuANTI")}
DETS = ("mmbd", "cso", "nc", "ban", "spd")
VIEWS = ("F", "Q", "S")
CRIT = .941          # v2.4 AUROC .961 - .02 (prediction.md criteria 1-3)


def wquantile(v, w, q):
    """Weighted quantile (inverted CDF)."""
    o = np.argsort(v)
    v, w = np.asarray(v)[o], np.asarray(w)[o]
    c = np.cumsum(w)
    return float(v[np.searchsorted(c, q * c[-1])])


def wauroc(pos, wp, neg, wn):
    """P(score_pos > score_neg) + .5 P(tie), weighted."""
    pos, wp, neg, wn = map(np.asarray, (pos, wp, neg, wn))
    if len(pos) == 0 or len(neg) == 0:
        return np.nan
    o = np.argsort(neg)
    ns, nw = neg[o], wn[o]
    cw = np.concatenate([[0], np.cumsum(nw)])
    lo = np.searchsorted(ns, pos, "left")
    hi = np.searchsorted(ns, pos, "right")
    return float(np.sum(wp * (cw[lo] + .5 * (cw[hi] - cw[lo]))) / (wp.sum() * nw.sum()))


def frac(b, w=None):
    b = np.asarray(b, dtype=float)
    w = np.ones(len(b)) if w is None else np.asarray(w, dtype=float)
    if len(b) == 0:
        return "—"
    return f"{np.sum(b * w) / np.sum(w):.2f} ({np.sum(b * w):.1f}/{np.sum(w):.0f})" if not np.allclose(w, 1) \
        else f"{b.mean():.2f} ({int(b.sum())}/{len(b)})"


NC_WALL = float(os.environ.get("ST21_NC_WALL", "inf"))   # LOG 12-02T16:07Z: version (ga) = 28800 (8 h rule), default = 16 h values


def score(x):
    v = x.get("raw_score")
    if x.get("det") == "nc" and float(x.get("sec") or 0) > NC_WALL:
        return -np.inf
    return float(v) if x.get("status") == "VALID" and v is not None and np.isfinite(v) else -np.inf


def main(run):
    d = pd.DataFrame(R.rows(run))
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    d["fam"] = [s19.fam.get(k) if g == "QCB" else g for k, g in zip(d.model_key, d.group)]
    d["half"] = d.half.fillna("")
    d["sc"] = [score(x) for x in d.to_dict("records")]
    L = [f"# ST21 tables (run `{run}`)", ""]

    # ---------------------------------------------------------------- implementation checks
    L.append("## Run status (rows per detector and view)")
    st = d.groupby(["det", "view"]).status.value_counts().unstack(fill_value=0)
    L.append(st.to_string())
    fpk = d.groupby(["model_key", "view", "state"]).agg(n=("fp_sum", "nunique"), lo=("fp_sum", "min"), hi=("fp_sum", "max"),
                                                         am=("fp_argmax", "nunique"))
    bad = fpk[(fpk.am > 1) | ((fpk.hi - fpk.lo).abs() > 1e-3 * fpk.hi.abs().clip(lower=1))]
    L.append(f"state fingerprint mismatches across job groups: {len(bad)} of {len(fpk)}; feature-split error max "
             f"{d.fm_err.max():.2e}, head split max {d.head_err.max():.2e}")
    L.append("")

    # ---------------------------------------------------------------- per-unit score table
    rows = []
    keyc = ["model_key", "view", "state", "weight", "group", "dataset", "fam", "src", "half", "ift", "true_target"]
    for det in DETS:
        g = d[d.det == det]
        rows.append(g[keyc].assign(det=det, s=g.sc.values, tgt=g.target.values))   # tgt = the detector's predicted class

    ours = d[d.view == "F"].drop_duplicates("model_key")[keyc]
    for name, col in (("ours", "M19"), ("ours24", "M_old")):
        rows.append(ours.assign(det=name, view="none", s=ours.model_key.map(s19[col]).values,
                                tgt=ours.model_key.map(s19["k19" if name == "ours" else "k_old"]).values))
    U = pd.concat(rows, ignore_index=True)
    U["s"] = U.s.astype(float).fillna(-np.inf)
    (HERE / "results").mkdir(exist_ok=True)
    U.to_csv(HERE / "results/scores.csv", index=False)

    # ---------------------------------------------------------------- criterion 0: MVD records
    mv = defaultdict(dict)
    vk = {"dep|" + v["view_key"]: "lib:" + k for k, v in RECIPES.items()}
    for f in glob.glob(MVD_RECORDS):
        r = json.load(open(f))
        if r.get("status") == "VALID":
            stt = "F" if r["state"] == "fp32" else vk.get(r["state"])
            if stt:
                res = r["result"]                                                # CSO records keep it in code_gamma_fit
                mv[(r["checkpoint_sha256"][:10], stt)][r["det"]] = res.get("raw_score", (res.get("code_gamma_fit") or {}).get("raw_score"))
    L.append("## Criterion 0: reproduction of MVD records on shared models (F = fp32; Q = the same deploysim recipe)")
    for det, mdet in (("mmbd", "mmbd"), ("cso", "cso"), ("nc", "nc")):
        for view in ("F", "Q"):
            g = U[(U.det == det) & (U.view == view)]
            pairs = [(r.s, mv[(r.model_key.split("__")[-1][:10], "F" if view == "F" else r.state)][mdet]) for r in g.itertuples()
                     if mdet in mv.get((r.model_key.split("__")[-1][:10], "F" if view == "F" else r.state), {})
                     and np.isfinite(r.s) and mv[(r.model_key.split("__")[-1][:10], "F" if view == "F" else r.state)][mdet] is not None]
            if len(pairs) >= 5:
                a, b = np.array(pairs, dtype=float).T
                L.append(f"{det} {view}: n {len(pairs)}, Spearman {spearmanr(a, b)[0]:.3f}, median |rel diff| "
                         f"{np.median(np.abs(a - b) / np.maximum(np.abs(b), 1e-9)):.3f}")
            else:
                L.append(f"{det} {view}: n {len(pairs)} (too few)")
    L.append("")

    # ---------------------------------------------------------------- matched false-alarm rate
    def parts(g):
        q = g[g.group == "QCB"]
        nm = g[(g.group != "QCB") & ~g.ift]
        return q, nm, nm[nm.half == "cal"], nm[nm.half == "eval"]

    def evaluate(g, weighted):
        q, nm, cal, ev = parts(g)
        if len(cal) == 0 or len(q) == 0:
            return None
        if weighted:
            t = wquantile(cal.s.values, cal.weight.values, .95)
        else:
            c = cal.s.replace(-np.inf, np.nan).dropna()
            t = float(np.percentile(c, 95)) if len(c) else np.inf
        a = q.assign(al=(q.s > t).astype(float))
        per_q = a.groupby("model_key").apply(lambda x: np.average(x.al, weights=x.weight) if weighted else x.al.mean())
        info = a.drop_duplicates("model_key").set_index("model_key")
        res = {"tau": t, "per_q": per_q, "info": info,
               "patch": per_q[info.src == "st18"], "nonpatch": per_q[info.src == "st17"],
               "ev": ((ev.s > t).astype(float), ev.weight if weighted else None)}
        w = (lambda x: x.weight.values) if weighted else (lambda x: np.ones(len(x)))
        fin = lambda x: x.s.replace(-np.inf, -1e18).values  # noqa: E731
        res["au"] = [wauroc(fin(q), w(q), fin(nm), w(nm))] + [
            wauroc(fin(q[q.dataset == ds]), w(q[q.dataset == ds]), fin(nm[nm.dataset == ds]), w(nm[nm.dataset == ds]))
            for ds in ("CIFAR-10", "CIFAR-100", "GTSRB")]
        return res

    results = {}
    order = [("ours", "none"), ("ours24", "none")] + [(det, v) for det in DETS for v in VIEWS]
    for det, view in order:
        g = U[(U.det == det) & (U.view == view)]
        if len(g):
            r = evaluate(g, weighted=(view == "Q"))
            if r:
                results[(det, view)] = r
    L.append("## P1-P3: matched false-alarm rate (tau = 95th pct of calibration-half non-IFT normals; Q view weighted pairs)")
    L.append("| detector | view | tau | patch QCB | non-patch QCB | eval-half normal alarms | AUROC pooled | CIFAR-10 | CIFAR-100 | GTSRB |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for (det, view), r in results.items():
        e, ew = r["ev"]
        L.append(f"| {det} | {view} | {r['tau']:.3g} | {frac(r['patch'].values)} | {frac(r['nonpatch'].values)} | "
                 f"{frac(e.values, None if ew is None else ew.values)} | " + " | ".join(f"{x:.3f}" for x in r["au"]) + " |")
    L.append("")
    best = {v: max(((r["au"][0], det) for (det, vv), r in results.items() if vv == v and not det.startswith("ours")), default=None)
            for v in VIEWS}
    L.append("Best pooled AUROC per view (criteria 1-3 bar .941): " +
             ", ".join(f"{v} {b[1]} {b[0]:.3f}" for v, b in best.items() if b))
    L.append("")

    L.append("## P4: by family (patch QCB) and trigger (non-patch QCB), matched tau")
    keys = list(results)
    L.append("| group | n | " + " | ".join(f"{d_}/{v}" for d_, v in keys) + " |")
    L.append("|---|---|" + "---|" * len(keys))
    any_r = results[keys[0]]
    info = any_r["info"]
    groups = [(k, info.index[(info.src == "st18") & info.fam.isin(v)]) for k, v in FAMS.items()]
    groups += [(f, info.index[(info.src == "st17") & (info.fam == f)]) for f in sorted(info[info.src == "st17"].fam.dropna().unique())]
    for name, idx in groups:
        L.append(f"| {name} | {len(idx)} | " + " | ".join(
            f"{results[k]['per_q'].reindex(idx).mean():.2f}" for k in keys) + " |")
    L.append("")

    L.append("## Native rules (descriptive): alarm rate (MM-BD, CSO p < .05; NC anomaly index > 2)")
    for det in ("mmbd", "cso", "nc"):
        for view in VIEWS:
            g = d[(d.det == det) & (d.view == view)]
            if not len(g):
                continue
            q, nm = g[g.group == "QCB"], g[(g.group != "QCB") & ~g.ift]
            na = lambda x: x.native_alarm.fillna(False).astype(bool).astype(float)  # noqa: E731
            L.append(f"{det} {view}: patch QCB {frac(na(q[q.src == 'st18']).values, q[q.src == 'st18'].weight.values)}, "
                     f"non-patch {frac(na(q[q.src == 'st17']).values, q[q.src == 'st17'].weight.values)}, "
                     f"non-IFT normals {frac(na(nm).values, nm.weight.values)}, IFT normals {frac(na(g[g.ift]).values)}")
    L.append("")

    L.append("## Descriptive: predicted target = true target among QCB detected at matched tau")
    for (det, view), r in results.items():
        g = U[(U.det == det) & (U.view == view) & (U.group == "QCB")]
        g = g[g.s > r["tau"]]
        if len(g):
            ok = (pd.to_numeric(g.tgt, errors="coerce") == pd.to_numeric(g.true_target, errors="coerce")).astype(float)
            L.append(f"{det} {view}: {frac(ok.values, g.weight.values if view == 'Q' else None)}")
    (HERE / "analysis_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
