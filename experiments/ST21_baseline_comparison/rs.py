#!/usr/bin/env python3
"""ST21 readouts R and S (prediction.md addendum 2026-12-07T08:11Z).   python3 rs.py [<dir holding results/scores.csv>]

Run after analyze.py (which writes results/scores.csv; one row per unit: F, S and ours one per model, Q one per
(model, state) with weights). Cells = dataset (architectures pooled); fine-tuned (IFT) normals excluded; benign = normals and
no-poison controls. Splits are by model. Alarm = score > threshold; ties with the threshold are counted.

R-split  per cell 1,000 splits of the benign models, 30 % (floor) calibration / 70 % test, default_rng(21070) re-seeded per
         cell and (detector, view). tau = the ceil(.95 (n + 1))-th smallest calibration score (n = calibration models;
         weighted rows: the first score whose cumulative weight reaches k / n of the calibration weight); n < 19 -> maximum,
         marked "no 5 % guarantee, expected false-alarm 1 / (n + 1)". Test false-alarm rate on test benign rows (weighted),
         detection rate on all QCB rows of the cell (weighted; each QCB weighs 1).
R-LOO    each benign model against tau from the other benign models; QCB detection at tau from all benign models.
S        SPD rule, 1,000 splits (default_rng(21071) re-seeded per cell and (detector, view)): benign and QCB models each
         30 / 70 %; among t in {-inf} + calibration scores, the highest calibration detection rate with calibration
         false-alarm rate <= .05, ties -> higher t; measured on the 70 %. Sensitivity: one attack family per threshold when the
         cell holds >= 10 QCBs of the family.
"""
import math
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
CELLS = ("CIFAR-10", "CIFAR-100", "GTSRB")
COMBOS = [("ours", "none")] + [(d, v) for d in ("mmbd", "cso", "nc", "ban", "spd") for v in ("F", "Q", "S")]
SEED_R, SEED_S, N_SPLIT = 21070, 21071, 1000
FAM_OF = (("QuEST", "QuEST"), ("Tian", "Tian"), ("QuANTI", "Qu-ANTI"))


def family(f):
    f = str(f)
    for key, name in FAM_OF:
        if key in f:
            return name
    if f == "Ma" or f.startswith("Ma-") or f == "Grid-Ma":
        return "Ma"
    return "non-patch"


def os_k(n):
    return -(-95 * (n + 1) // 100)


class Rows:
    """Scores, weights and model index of one cell's rows for one (detector, view)."""

    def __init__(self, g):
        self.keys = np.array(sorted(g.model_key.unique()))
        self.mi = np.searchsorted(self.keys, g.model_key.values)
        self.s = np.where(np.isfinite(g.s.values), g.s.values, -np.inf).astype(float)
        self.w = g.weight.values.astype(float)

    def sel(self, models):
        m = np.isin(self.mi, models)
        return self.s[m], self.w[m]


def rate_above(s, w, t):
    """Weighted fraction of rows with s > t, for each t (vectorised)."""
    o = np.argsort(s)
    ss, cw = s[o], np.concatenate([[0], np.cumsum(w[o])])
    idx = np.searchsorted(ss, t, "right")
    return (cw[-1] - cw[idx]) / cw[-1]


def os_tau(s, w, n):
    """Order-statistic threshold from n calibration models' rows (weights sum to about n per model set)."""
    k = os_k(n)
    if k > n:
        return float(np.max(s)), False
    o = np.argsort(s)
    ss, cw = s[o], np.cumsum(w[o])
    i = int(np.searchsorted(cw, k / n * cw[-1] - 1e-9))
    return float(ss[min(i, len(ss) - 1)]), True


def spd_pick(a, wa, b, wb):
    cand = np.unique(np.concatenate([[-np.inf], a, b]))
    fpr, tpr = rate_above(a, wa, cand), rate_above(b, wb, cand)
    ok = fpr <= .05 + 1e-12
    best = tpr[ok].max()
    return float(cand[ok & (tpr >= best - 1e-12)].max())


def spd_pick_low(a, wa, b, wb):
    """SPD / FreeEagle as published: the LOWEST candidate threshold with calibration false-alarm rate <= .05 (it also has the
    highest calibration detection rate). Post-hoc sensitivity added 2026-12-07 (the registered S breaks ties to the higher t)."""
    cand = np.unique(np.concatenate([[-np.inf], a, b]))
    fpr = rate_above(a, wa, cand)
    return float(cand[fpr <= .05 + 1e-12].min())


def msd(v, nd=3):
    v = np.asarray(v, dtype=float)
    return f"{v.mean():.{nd}f} ± {v.std(ddof=1):.{nd}f} [{np.percentile(v, 5):.{nd}f}, {np.percentile(v, 95):.{nd}f}]"


def readout_R(nm, q):
    N, B, Q = Rows(nm), len(Rows(nm).keys), Rows(q)
    nc = int(math.floor(.3 * B))
    rng = np.random.default_rng(SEED_R)
    fpr, tpr, ties = [], [], 0
    for _ in range(N_SPLIT):
        p = rng.permutation(B)
        cs, cw = N.sel(p[:nc])
        ts, tw = N.sel(p[nc:])
        t, guar = os_tau(cs, cw, nc)
        fpr.append(float(rate_above(ts, tw, np.array([t]))[0]))
        tpr.append(float(rate_above(Q.s, Q.w, np.array([t]))[0]))
        ties += int(np.sum(ts == t) + np.sum(Q.s == t))
    alarms, wsum = 0.0, 0.0
    for i in range(B):
        others = np.delete(np.arange(B), i)
        t, _ = os_tau(*N.sel(others), B - 1)
        s, w = N.sel([i])
        alarms += float(np.sum(w * (s > t)))
        wsum += float(np.sum(w))
    tall, gall = os_tau(N.s, N.w, B)
    return dict(B=B, nQ=len(Q.keys), nc=nc, guar=os_k(nc) <= nc, fpr=np.array(fpr), tpr=np.array(tpr), ties=ties,
                loo=alarms / wsum, tau_all=tall, tpr_all=float(rate_above(Q.s, Q.w, np.array([tall]))[0]))


def readout_S(nm, q, pick=None):
    pick = pick or spd_pick
    N, Q = Rows(nm), Rows(q)
    B, P = len(N.keys), len(Q.keys)
    na, nb = int(math.floor(.3 * B)), max(1, int(math.floor(.3 * P)))
    rng = np.random.default_rng(SEED_S)
    fpr, tpr = [], []
    for _ in range(N_SPLIT):
        pa, pb = rng.permutation(B), rng.permutation(P)
        t = pick(*N.sel(pa[:na]), *Q.sel(pb[:nb]))
        fpr.append(float(rate_above(*N.sel(pa[na:]), np.array([t]))[0]))
        tpr.append(float(rate_above(*Q.sel(pb[nb:]), np.array([t]))[0]))
    return dict(B=B, nQ=P, fpr=np.array(fpr), tpr=np.array(tpr))


def main():
    U = pd.read_csv(SRC / "results/scores.csv")
    U["s"] = U.s.astype(float)
    U["ift"] = U.ift.astype(str).str.lower().eq("true")
    U["family"] = [family(f) if g == "QCB" else "—" for f, g in zip(U.fam, U.group)]
    L = ["# ST21 readouts R and S (addendum 2026-12-07T08:11Z)", "",
         "Cells = dataset, architectures pooled; IFT normals excluded; benign = normals + no-poison controls. "
         "`ours` = M19 (pipeline v2.5, ST19). Q rows weighted as in analyze.py.", ""]
    R, S = {}, {}
    for det, view in COMBOS:
        g = U[(U.det == det) & (U.view == view)]
        for ds in CELLS:
            c = g[g.dataset == ds]
            nm, q = c[(c.group != "QCB") & ~c.ift], c[c.group == "QCB"]
            if len(nm) and len(q):
                R[(det, view, ds)] = readout_R(nm, q)
                S[(det, view, ds)] = readout_S(nm, q)

    L.append("## R-split: order-statistic tau from benign models only (30 / 70 x 1,000)")
    L.append("| detector | view | cell | benign / QCB | calib n | test false-alarm rate | QCB detection rate | ties | R-LOO false alarms | "
             "tau (all benign) | detection at it |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for (det, view, ds), r in R.items():
        gtxt = "" if r["guar"] else f" (no 5 % guarantee, expected 1/{r['nc'] + 1} = {1 / (r['nc'] + 1):.3f})"
        L.append(f"| {det} | {view} | {ds} | {r['B']} / {r['nQ']} | {r['nc']}{gtxt} | {msd(r['fpr'])} | {msd(r['tpr'])} | {r['ties']} | "
                 f"{r['loo']:.3f} | {r['tau_all']:.4g} | {r['tpr_all']:.3f} |")
    L.append("")

    L.append("## S: SPD rule (benign and QCB 30 / 70 x 1,000; highest calibration detection with calibration false alarms <= .05)")
    L.append("| detector | view | cell | benign / QCB | test false-alarm rate | test detection rate |")
    L.append("|---|---|---|---|---|---|")
    for (det, view, ds), r in S.items():
        L.append(f"| {det} | {view} | {ds} | {r['B']} / {r['nQ']} | {msd(r['fpr'])} | {msd(r['tpr'])} |")
    L.append("")

    L.append("### S' (post hoc, 2026-12-07): SPD tie rule as published — the lowest threshold with calibration false alarms <= .05")
    L.append("Same splits and seed as S; only the choice among thresholds of equal calibration detection differs (S takes the highest).")
    L.append("| detector | view | cell | test false-alarm rate | test detection rate |")
    L.append("|---|---|---|---|---|")
    S2 = {}
    for det, view in COMBOS:
        g = U[(U.det == det) & (U.view == view)]
        for ds in CELLS:
            c = g[g.dataset == ds]
            nm, q = c[(c.group != "QCB") & ~c.ift], c[c.group == "QCB"]
            if len(nm) and len(q):
                S2[(det, view, ds)] = r = readout_S(nm, q, spd_pick_low)
                L.append(f"| {det} | {view} | {ds} | {msd(r['fpr'])} | {msd(r['tpr'])} |")
    s1b = {ds: (S2[("ours", "none", ds)]["tpr"].mean(),
                max(((S2[(d, v, ds)]["tpr"].mean(), f"{d}/{v}") for d, v in COMBOS[1:] if (d, v, ds) in S2))) for ds in CELLS}
    L.append(f"S1 under S': {'holds' if all(a > b[0] for a, b in s1b.values()) else 'fails'} — " +
             "; ".join(f"{ds} ours {a:.3f} vs best {b[1]} {b[0]:.3f}" for ds, (a, b) in s1b.items()))
    L.append("")

    L.append("### S sensitivity: one attack family per threshold (cells with >= 10 QCBs of the family)")
    L.append("| family | cell | QCB | " + " | ".join(f"{d}/{v}" for d, v in COMBOS) + " |")
    L.append("|---|---|---|" + "---|" * len(COMBOS))
    for fam in ("QuEST", "Ma", "Tian", "Qu-ANTI", "non-patch"):
        for ds in CELLS:
            cells, nq = [], 0
            for det, view in COMBOS:
                g = U[(U.det == det) & (U.view == view) & (U.dataset == ds)]
                nm, q = g[(g.group != "QCB") & ~g.ift], g[(g.group == "QCB") & (g.family == fam)]
                nq = q.model_key.nunique()
                if nq < 10 or not len(nm):
                    cells.append("—")
                    continue
                r = readout_S(nm, q)
                cells.append(f"{r['tpr'].mean():.2f} / {r['fpr'].mean():.2f}")
            if nq >= 10:
                L.append(f"| {fam} | {ds} | {nq} | " + " | ".join(cells) + " |")
    L.append("(cells: mean test detection / mean test false-alarm rate)")
    L.append("")

    L.append("## Predictions (addendum)")
    o = {ds: R[("ours", "none", ds)] for ds in CELLS}
    ok = all(o[ds]["tpr"].mean() >= .90 and o[ds]["fpr"].mean() <= .12 for ds in CELLS)
    L.append(f"- R1 (ours R-split detection ≥ .90 and mean test false alarms ≤ .12, each cell): {'맞음' if ok else '틀림'} — " +
             "; ".join(f"{ds} {o[ds]['tpr'].mean():.3f} / {o[ds]['fpr'].mean():.3f}" for ds in CELLS))
    gaps = {}
    for ds in ("CIFAR-10", "GTSRB"):
        bq = max(((R[(d, "Q", ds)]["tpr"].mean(), d) for d, v in COMBOS if v == "Q" and (d, "Q", ds) in R))
        gaps[ds] = (o[ds]["tpr"].mean() - bq[0], bq[1])
    L.append(f"- R2 (best Q-view baseline more than .15 below ours, CIFAR-10 and GTSRB): "
             f"{'맞음' if all(g > .15 for g, _ in gaps.values()) else '틀림'} — " +
             "; ".join(f"{ds} gap {g:+.3f} (best {d})" for ds, (g, d) in gaps.items()))
    s1 = {}
    for ds in CELLS:
        ours = S[("ours", "none", ds)]["tpr"].mean()
        best = max(((S[(d, v, ds)]["tpr"].mean(), f"{d}/{v}") for d, v in COMBOS[1:] if (d, v, ds) in S))
        s1[ds] = (ours, best)
    L.append(f"- S1 (S rule: ours highest in every cell vs all baselines, F/Q/S): "
             f"{'맞음' if all(a > b[0] for a, b in s1.values()) else '틀림'} — " +
             "; ".join(f"{ds} ours {a:.3f} vs best {b[1]} {b[0]:.3f}" for ds, (a, b) in s1.items()))
    out = Path(os.environ.get("ST21_RS_OUT", SRC))
    (out / "analysis_rs_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
