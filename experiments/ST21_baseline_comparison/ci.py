#!/usr/bin/env python3
"""ST21 addendum (2026-12-08, 12-08 theory review; descriptive, post hoc): bootstrap 95 % intervals for the AUROCs of
analysis section 3 (NC 8 h version, nc8h/results/scores.csv), per dataset and pooled, and for ours (v2.5, ST19 rows) minus
each detector on the same resamples.

Units as in analyze.py: QCBs vs non-fine-tuned normals (ift False); Q-view rows carry weights (weighted Mann-Whitney).
Resampling is by model, separately for QCBs and normals and within each dataset (stratified), 2,000 times, seed 21099.
"""
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
SEED, N = 21099, 2000
DETS = [("ours", "none"), ("ours24", "none")] + [(d, v) for d in ("mmbd", "cso", "nc", "ban", "spd") for v in ("F", "Q", "S")]


def wauroc(pos, wp, neg, wn):
    o = np.argsort(neg)
    ns, nw = neg[o], wn[o]
    cw = np.concatenate([[0], np.cumsum(nw)])
    lo, hi = np.searchsorted(ns, pos, "left"), np.searchsorted(ns, pos, "right")
    return float(np.sum(wp * (cw[lo] + .5 * (cw[hi] - cw[lo]))) / (wp.sum() * nw.sum()))


def main():
    U = pd.read_csv(HERE / "nc8h/results/scores.csv")
    U = U[(U.group == "QCB") | ~U.ift.astype(bool)]
    U["s"] = U.s.astype(float).fillna(-np.inf).clip(lower=-1e18)
    U["pos"] = U.group == "QCB"
    models = U.drop_duplicates("model_key").set_index("model_key")[["dataset", "pos"]]
    rows = {dv: U[(U.det == dv[0]) & (U.view == dv[1])] for dv in DETS}
    idx = {dv: {k: g.index.to_numpy() for k, g in r.groupby("model_key")} for dv, r in rows.items()}
    rng = np.random.default_rng(SEED)
    subsets = {"pooled": models.index}
    for ds in ("CIFAR-10", "CIFAR-100", "GTSRB"):
        subsets[ds] = models.index[models.dataset == ds]
    draws = {name: [] for name in subsets}
    for _ in range(N):
        pick = []
        for ds in ("CIFAR-10", "CIFAR-100", "GTSRB"):
            for pos in (True, False):
                ks = models.index[(models.dataset == ds) & (models.pos == pos)].to_numpy()
                pick.append(rng.choice(ks, len(ks), replace=True))
        pick = np.concatenate(pick)
        for name, keep in subsets.items():
            ks = pick[np.isin(pick, keep)]
            out = []
            for dv in DETS:
                ii = np.concatenate([idx[dv][k] for k in ks if k in idx[dv]])
                g = U.loc[ii]
                p, n = g[g.pos], g[~g.pos]
                out.append(wauroc(p.s.to_numpy(), p.weight.to_numpy(float), n.s.to_numpy(), n.weight.to_numpy(float)))
            draws[name].append(out)
    pt = {}
    for name, keep in subsets.items():
        out = []
        for dv in DETS:
            g = rows[dv][rows[dv].model_key.isin(keep)]
            p, n = g[g.pos], g[~g.pos]
            out.append(wauroc(p.s.to_numpy(), p.weight.to_numpy(float), n.s.to_numpy(), n.weight.to_numpy(float)))
        pt[name] = out
    ci = lambda v: f"[{np.percentile(v, 2.5):.3f}, {np.percentile(v, 97.5):.3f}]"
    L = ["# ST21 AUROC bootstrap intervals (descriptive, 2026-12-08; NC 8 h version)", "",
         f"Stratified by dataset and class, resampled by model, {N} draws, seed {SEED}. Ours = v2.5 (ST19 rows, post hoc on "
         "this cohort); ours24 = v2.4 (pre-registered score).", "",
         "| detector | view | " + " | ".join(subsets) + " | ours − detector (pooled) |", "|---|---|" + "---|" * (len(subsets) + 1)]
    for j, (det, view) in enumerate(DETS):
        cells = [f"{pt[name][j]:.3f} {ci(np.array(draws[name])[:, j])}" for name in subsets]
        dd = np.array(draws["pooled"])[:, 0] - np.array(draws["pooled"])[:, j]
        diff = "—" if j == 0 else f"{pt['pooled'][0] - pt['pooled'][j]:+.3f} {ci(dd)}"
        L.append(f"| {det} | {view} | " + " | ".join(cells) + f" | {diff} |")
    (HERE / "ci_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
