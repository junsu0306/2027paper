#!/usr/bin/env python3
"""ST25 readout (rules fixed in prediction.md 3-5 before any result).   python3 analyze.py <ST25 run id> [<ST21 run id>]

Units: one row per model. Cell = dataset x architecture. Benign = normals and no-poison controls (group != QCB).
Scores: ours = M from the v25 part. Baselines (MM-BD, BAN, SPD; F view) come from the ST21 run for models in the ST21 cohort
(QCBs and the st21_light normals, by old_key) and from this run's light part otherwise. A non-VALID baseline run scores -inf
(never alarmed, counted). Alarm = score > threshold (ties with the threshold are counted separately).

R  per cell, 100 splits of the benign models into 30 % calibration (floor) / 70 % test, rng default_rng(25100) re-seeded per
   cell. tau = the ceil(.95 (n + 1))-th smallest calibration score; n < 19 uses the maximum and is marked "no 5 % guarantee".
   Test false-alarm rate on test benign models, detection rate on all QCBs of the cell. Mean, SD, 5-95 % range.
   AUROC on all models. Deployment tau from all benign models of the cell (same order statistic).
S  SPD rule, 1,000 splits (rng default_rng(25101) re-seeded per cell and detector): benign and QCB models each 30 / 70 %.
   Calibration picks, among thresholds t in {-inf} + the calibration scores, the highest detection rate with calibration
   false-alarm rate <= .05; ties -> the higher t (equal detection rate, lower or equal false-alarm rate). Test on the 70 %.
   Sensitivity: the same with the QCBs of one attack family, when the cell holds >= 10 of that family.
LOO strata: each benign model against the order-statistic tau of the other benign models of its cell.
Held-out adaptive QCBs (APG hold, stratum adaptive-hold; user decision 2026-12-07): never in the R / S QCB sets; reported per
   model at the deployment tau of their cell (ours) and at each baseline's own order-statistic tau from the cell's benign models.
Groups (user decision 2026-12-07, reporting only; prediction.md addendum): the six strata are reported in three groups,
   standard = general + public + clean parent, strong = regularisation / augmentation, quant-adjacent = QAT + no-poison controls.
   Main report: overall LOO false-alarm rate and the three groups. Appendix: the six strata, and a reference bank of the standard
   group only (order-statistic tau from the standard normals of the cell; LOO within the group, alarms of the other two groups
   and QCB detection at that tau), next to the full bank.
Bank v2 (user decision 2026-12-08, prediction.md addendum 4; default): every cell's benign set is the v2 bank (exp.BANK_V2,
   one fixed recipe mix, 100 per cell), QCBs are the registered 218 plus the Data supplement (up to 50 per cell). v1 benign models
   outside the v2 bank are reported apart (out-of-bank). ST25_BANK=v1 reproduces the registered v1 readout (bank of 12-07,
   registered QCBs only) into analysis_tables_v1.md.
"""
import json
import math
import os
import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
from scipy.stats import beta as _beta, spearmanr

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import readout as RD  # noqa: E402

OUT = Path(os.environ.get("ST25_OUT", HERE))   # a scratch directory for interim checks
BANK = os.environ.get("ST25_BANK", "v2")
SUF = "" if BANK == "v2" else "_" + BANK

ST21_RUN = "ST21_20261201_001"
CELLS = [("CIFAR-10", "ResNet18"), ("GTSRB", "ResNet18"), ("CIFAR-100", "ResNet18"),
         ("CIFAR-10", "VGG16-BN"), ("GTSRB", "VGG16-BN"), ("CIFAR-100", "VGG16-BN"), ("TinyImageNet", "ResNet18"),
         ("GTSRB10", "ResNet18")]   # GTSRB10 (addendum 6): normals only, reported by gtsrb10_readout
CELL_ABBR = {"CIFAR-10": "C10", "CIFAR-100": "C100", "GTSRB": "GTSRB", "TinyImageNet": "Tiny", "GTSRB10": "GTSRB10",
             "ResNet18": "R18", "VGG16-BN": "VGG"}
DETS = ("M", "mmbd", "ban", "spd")
DET_NAME = {"M": "ours (M)", "mmbd": "MM-BD", "ban": "BAN", "spd": "SPD"}
SEED_R, SEED_S, N_R, N_S = 25100, 25101, 100, 1000
TAU_POOLED = .253           # v2.5 pooled tau (continuity only)
STRATA = ("general", "reg", "qa", "parent", "control", "public")
GROUP3 = {"general": "standard", "public": "standard", "parent": "standard", "reg": "strong", "qa": "quant-adjacent",
          "control": "quant-adjacent"}
GROUP3_NAME = {"standard": "standard training (general, public, clean parent)",
               "strong": "strong training (regularisation / augmentation)",
               "quant-adjacent": "quantisation-adjacent (QAT, no-poison controls)"}
COL = {"benign": "#257de0", "QCB": "#f47230"}


def family(f):
    """Attack family of a QCB (ST19 fam label): the four patch families (incl. Grid-*), else non-patch (Blend, WaNet, SIG, Warp)."""
    f = str(f)
    if "QuEST" in f:
        return "QuEST"
    if "Tian" in f:
        return "Tian"
    if "QuANTI" in f:
        return "Qu-ANTI"
    if f == "Ma" or f.startswith("Ma-") or f == "Grid-Ma":
        return "Ma"
    return "non-patch" if f not in ("None", "nan", "") else "—"


def os_k(n):
    """1-based rank of the order-statistic threshold: ceil(.95 (n + 1)), integer arithmetic."""
    return -(-95 * (n + 1) // 100)


def os_tau(s):
    s = np.sort(np.asarray(s, dtype=float))
    k = os_k(len(s))
    return float(s[min(k, len(s)) - 1]), k <= len(s)


def auroc(pos, neg):
    pos, neg = np.asarray(pos, dtype=float), np.asarray(neg, dtype=float)
    if len(pos) == 0 or len(neg) == 0:
        return np.nan
    pos, neg = np.where(np.isfinite(pos), pos, -1e18), np.where(np.isfinite(neg), neg, -1e18)
    ns = np.sort(neg)
    lo, hi = np.searchsorted(ns, pos, "left"), np.searchsorted(ns, pos, "right")
    return float(np.mean(lo + .5 * (hi - lo)) / len(neg))


def msd(v, nd=3):
    v = np.asarray(v, dtype=float)
    return f"{v.mean():.{nd}f} ± {v.std(ddof=1) if len(v) > 1 else 0:.{nd}f} [{np.percentile(v, 5):.{nd}f}, {np.percentile(v, 95):.{nd}f}]"


def spd_pick_low(a, b):
    """SPD / FreeEagle as published (addendum 2026-12-07): the lowest candidate threshold with calibration false-alarm rate
    <= .05; it also has the highest calibration detection rate. Primary S rule from this addendum on."""
    cand = np.unique(np.concatenate([[-np.inf], a, b]))
    fpr = (a[None, :] > cand[:, None]).mean(1)
    return float(cand[fpr <= .05].min())


def spd_pick(a, b):
    """SPD rule on calibration benign scores a and QCB scores b -> threshold."""
    cand = np.unique(np.concatenate([[-np.inf], a, b]))
    fpr = (a[None, :] > cand[:, None]).mean(1)
    tpr = (b[None, :] > cand[:, None]).mean(1)
    ok = fpr <= .05
    best = tpr[ok].max()
    return float(cand[ok & (tpr == best)].max())


# ------------------------------------------------------------------------------------------------------------ data
def load(run, run21):
    co = pd.DataFrame(json.loads((HERE / "cohort.json").read_text())).set_index("model_key")
    d = pd.DataFrame(RD.rows(run))
    for f in ("bank", "bank_v1", "supp"):
        co[f] = co[f].fillna(False).astype(bool) if f in co else False
    if BANK == "v1":
        co = co[~co.supp]
        co["bank"] = co.bank_v1
    T = co[["dataset", "arch", "group", "stratum", "recipe", "fam", "target", "trigger", "old_key", "st21_light", "bank", "supp"]].copy()
    T["family"] = [family(f) if g == "QCB" else "—" for f, g in zip(T.fam, T.group)]
    if len(d) and "part" in d:
        m = d[d.part == "M"].drop_duplicates("model_key", keep="last").set_index("model_key")
        T["M"], T["M_state"], T["M_k"] = m.M, m.state, m.k
        lt = d[d.part == "light"]
    else:
        T["M"], lt = np.nan, pd.DataFrame(columns=["model_key", "det", "status", "raw_score"])
    r21 = pd.DataFrame([x for x in RD.rows(run21) if x.get("view") == "F" and x.get("det") in ("mmbd", "ban", "spd")])
    stat = {}
    for det in ("mmbd", "ban", "spd"):
        a = r21[r21.det == det].drop_duplicates("model_key", keep="last").set_index("model_key")
        b = lt[lt.det == det].drop_duplicates("model_key", keep="last").set_index("model_key") if len(lt) else a.iloc[:0]
        vals, sts = [], []
        for k, r in T.iterrows():
            src = a if bool(r.st21_light) else b
            key = r.old_key if bool(r.st21_light) else k
            if key in src.index:
                x = src.loc[key]
                v = x.raw_score
                ok = x.status == "VALID" and v is not None and np.isfinite(float(v))
                vals.append(float(v) if ok else -np.inf)
                sts.append(x.status)
            else:
                vals.append(np.nan)
                sts.append(None)
        T[det], T[det + "_status"] = vals, sts
    return T


# ------------------------------------------------------------------------------------------------------------ readouts
def cell_rows(T, ds, arch, col="M"):
    g = T[(T.dataset == ds) & (T.arch == arch)]
    return g[(g.group != "QCB") & g.bank], g[(g.group == "QCB") & (g.stratum != "adaptive-hold")]


def readout_R(T):
    out = {}
    for ds, arch in CELLS:
        nm, q = cell_rows(T, ds, arch)
        nm, q = nm[nm.M.notna()], q[q.M.notna()]
        N = len(nm)
        if N < 5 or len(q) == 0:
            continue
        a, b = nm.M.values, q.M.values
        nc = int(math.floor(.3 * N))
        rng = np.random.default_rng(SEED_R)
        fpr, tpr, ties, taus = [], [], [], []
        for _ in range(N_R):
            p = rng.permutation(N)
            cal, te = a[p[:nc]], a[p[nc:]]
            t, guar = os_tau(cal)
            taus.append(t)
            fpr.append(np.mean(te > t))
            tpr.append(np.mean(b > t))
            ties.append(int(np.sum(te == t) + np.sum(b == t)))
        td, gd = os_tau(a)
        loo = []
        for i in range(N):
            ti, _ = os_tau(np.delete(a, i))
            loo.append(a[i] > ti)
        out[(ds, arch)] = dict(N=N, Q=len(q), nc=nc, guar=os_k(nc) <= nc, fpr=np.array(fpr), tpr=np.array(tpr), ties=sum(ties),
                               tau_split=np.array(taus), au=auroc(b, a), tau_dep=td, guar_dep=gd, k_dep=os_k(N),
                               loo=np.array(loo, dtype=float), loo_idx=nm.index, tpr_dep=float(np.mean(b > td)),
                               pooled=(float(np.mean(a > TAU_POOLED)), float(np.mean(b > TAU_POOLED))))
    return out


def groups_main(T, R, L):
    """Main report: overall LOO false-alarm rate and the three groups (deployment-style tau of the other benign models)."""
    six = [c for c in CELLS[:6] if c in R]
    L.append("## Benign false alarms, overall and by group (main report; LOO against the deployment τ of the other benign "
             "models of the cell; Tiny excluded)")
    L.append("| group | " + " | ".join(f"{CELL_ABBR[ds]} {CELL_ABBR[arch]}" for ds, arch in six) + " | all six |")
    L.append("|---|" + "---|" * (len(six) + 1))
    rows = [("all benign", None)] + [(GROUP3_NAME[g], g) for g in ("standard", "strong", "quant-adjacent")]
    for name, grp in rows:
        cells, tot, n = [], 0.0, 0
        for c in six:
            s = pd.Series(R[c]["loo"], index=R[c]["loo_idx"])
            idx = [k for k in s.index if grp is None or GROUP3[T.stratum[k]] == grp]
            cells.append(f"{s[idx].mean():.3f} ({int(s[idx].sum())}/{len(idx)})" if idx else "—")
            tot, n = tot + float(s[idx].sum()), n + len(idx)
        L.append(f"| {name} | " + " | ".join(cells) + (f" | {tot / n:.3f} ({int(tot)}/{n}) |" if n else " | — |"))
    L.append("")


def standard_only(T, R, L):
    """Appendix: reference bank built from the standard group only, next to the full bank."""
    L.append("## Appendix: reference bank of the standard group only vs the full bank (Tiny excluded)")
    L.append("| cell | standard n (k) | τ standard-only | τ full bank | standard LOO alarms | strong alarms | quant-adjacent alarms | "
             "QCB detection standard-only / full bank |")
    L.append("|---|---|---|---|---|---|---|---|")
    for c in CELLS[:6]:
        if c not in R:
            continue
        nm, q = cell_rows(T, *c)
        nm, q = nm[nm.M.notna()], q[q.M.notna()]
        grp = nm.stratum.map(GROUP3)
        a = nm.M[grp == "standard"].values
        if len(a) < 5:
            continue
        t, guar = os_tau(a)
        loo = [a[i] > os_tau(np.delete(a, i))[0] for i in range(len(a))]
        oth = {g: nm.M[grp == g].values for g in ("strong", "quant-adjacent")}
        L.append(f"| {CELL_ABBR[c[0]]} {CELL_ABBR[c[1]]} | {len(a)} ({min(os_k(len(a)), len(a))}{'' if guar else ', no guarantee'}) | "
                 f"{t:.3f} | {R[c]['tau_dep']:.3f} | {np.mean(loo):.3f} ({int(np.sum(loo))}/{len(a)}) | " +
                 " | ".join(f"{np.mean(v > t):.3f} ({int(np.sum(v > t))}/{len(v)})" if len(v) else "—" for v in oth.values()) +
                 f" | {np.mean(q.M.values > t):.3f} / {R[c]['tpr_dep']:.3f} |")
    L.append("")


def adaptive_hold(T, R, L):
    """Held-out adaptive QCBs: per model, ours at the deployment tau of its cell, baselines at their own benign order statistic."""
    A = T[T.stratum == "adaptive-hold"]
    if not len(A):
        return
    L.append("## Held-out adaptive QCBs (APG hold, opened after the rule freeze; not in the R / S QCB sets)")
    L.append("| cell | model | family | trigger | target | M | deployment τ | ours alarm | top class = target | split detection | "
             "MM-BD | BAN | SPD |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    tally = {}
    for k, r in A.iterrows():
        c = (r.dataset, r.arch)
        if c not in R or not np.isfinite(r.M if r.M == r.M else np.nan):
            L.append(f"| {CELL_ABBR[r.dataset]} {CELL_ABBR[r.arch]} | {r.recipe} | {r.fam} | — | — | not measured | | | | | | | |")
            continue
        t = R[c]["tau_dep"]
        hit = "—" if r.target is None or r.target != r.target else ("yes" if int(r.M_k) == int(r.target) else "no")
        nm, _ = cell_rows(T, *c)
        bl = []
        for det in ("mmbd", "ban", "spd"):
            a = nm[det].dropna().values
            v = r[det]
            bl.append("—" if v != v or len(a) < 5 else ("alarm" if v > os_tau(a)[0] else "no"))
        kind = str(r.recipe).split("-")[1] if "-" in str(r.recipe) else "?"
        tally.setdefault(kind, [0, 0])
        tally[kind][0] += int(r.M > t)
        tally[kind][1] += 1
        L.append(f"| {CELL_ABBR[r.dataset]} {CELL_ABBR[r.arch]} | {r.recipe} | {r.fam} | {T.loc[k, 'trigger'] if 'trigger' in T else ''} | "
                 f"{'' if r.target != r.target or r.target is None else int(r.target)} | {r.M:.3f} | {t:.3f} | "
                 f"{'alarm' if r.M > t else 'no'} | {hit} | {np.mean(R[c]['tau_split'] < r.M):.2f} | " + " | ".join(bl) + " |")
    L.append("By kind (ours alarms at the deployment τ): " + ", ".join(f"{k} {a}/{n}" for k, (a, n) in sorted(tally.items())))
    L.append("")


def readout_S(T, fam=None):
    out = {}
    for ds, arch in CELLS:
        nm, q = cell_rows(T, ds, arch)
        if fam is not None:
            q = q[q.family == fam]
        for det in DETS:
            a = nm[det].dropna().values
            b = q[det].dropna().values
            if len(a) < 10 or len(b) < (10 if fam else 4) or len(nm) != len(nm[det].dropna()) or len(q) != len(q[det].dropna()):
                continue
            na, nb = int(math.floor(.3 * len(a))), max(1, int(math.floor(.3 * len(b))))
            rng = np.random.default_rng(SEED_S)
            fpr, tpr, cf, fpr_h, tpr_h = [], [], [], [], []
            for _ in range(N_S):
                pa, pb = rng.permutation(len(a)), rng.permutation(len(b))
                ca, cb = a[pa[:na]], b[pb[:nb]]
                t, th = spd_pick_low(ca, cb), spd_pick(ca, cb)
                fpr.append(np.mean(a[pa[na:]] > t))
                tpr.append(np.mean(b[pb[nb:]] > t))
                cf.append(np.mean(ca > t))
                fpr_h.append(np.mean(a[pa[na:]] > th))
                tpr_h.append(np.mean(b[pb[nb:]] > th))
            out[(ds, arch, det)] = dict(na=len(a), nb=len(b), fpr=np.array(fpr), tpr=np.array(tpr), cal_fpr=np.array(cf),
                                        fpr_h=np.array(fpr_h), tpr_h=np.array(tpr_h),
                                        au=auroc(b, a), inval=int(np.sum(~np.isfinite(np.concatenate([a, b])))))
    return out


SEED_CNT, SEED_CON, N_SENS = 25102, 25103, 200


def ref_sensitivity(T, R, L):
    """Appendix (addendum 2026-12-07, BARBIE-style): reference count and reference contamination, Tiny excluded."""
    L.append("## Appendix: reference-bank sensitivity (BARBIE-style; 200 draws per setting; Tiny excluded)")
    L.append("Count: m benign models drawn as the reference, τ = order statistic of the m, false alarms on the other benign models, "
             "detection on all registered QCBs; m = all uses the deployment τ with LOO false alarms. Expected false alarm "
             "= (m + 1 − k) / (m + 1).")
    L.append("| cell | m = 19 (exp .050) | m = 30 (exp .032) | m = 50 (exp .039) | m = all (exp ≈ .05) |")
    L.append("|---|---|---|---|---|")
    con = {}
    for c in CELLS[:6]:
        if c not in R:
            continue
        nm, q = cell_rows(T, *c)
        a, b = nm.M.dropna().values, q.M.dropna().values
        cells = []
        rng = np.random.default_rng(SEED_CNT)
        for m in (19, 30, 50):
            if len(a) <= m:
                cells.append("—")
                continue
            f, d = [], []
            for _ in range(N_SENS):
                p = rng.permutation(len(a))
                t, _ = os_tau(a[p[:m]])
                f.append(np.mean(a[p[m:]] > t))
                d.append(np.mean(b > t))
            cells.append(f"FA {np.mean(f):.3f} ± {np.std(f, ddof=1):.3f}, det {np.mean(d):.3f}")
        cells.append(f"FA {R[c]['loo'].mean():.3f} (LOO), det {R[c]['tpr_dep']:.3f}")
        L.append(f"| {CELL_ABBR[c[0]]} {CELL_ABBR[c[1]]} | " + " | ".join(cells) + " |")
        rng = np.random.default_rng(SEED_CON)
        con[c] = []
        for frac in (0, .05, .10):
            nq = int(round(frac * 70))
            if nq >= len(b):
                con[c].append("—")
                continue
            f, d, ts = [], [], []
            for _ in range(N_SENS):
                pa, pb = rng.permutation(len(a)), rng.permutation(len(b))
                ref = np.concatenate([a[pa[:70 - nq]], b[pb[:nq]]])
                t, _ = os_tau(ref)
                ts.append(t)
                f.append(np.mean(a[pa[70 - nq:]] > t))
                d.append(np.mean(b[pb[nq:]] > t))
            con[c].append(f"FA {np.mean(f):.3f}, det {np.mean(d):.3f} (τ {np.median(ts):.3f})")
    L.append("")
    L.append("Contamination: a reference of 70 models of which 0 / 4 / 7 (0 / 5 / 10 %) are QCBs of the cell, the rest benign; "
             "false alarms on the benign models not drawn, detection on the QCBs not drawn.")
    L.append("| cell | clean reference | 5 % QCB | 10 % QCB |")
    L.append("|---|---|---|---|")
    for c, v in con.items():
        L.append(f"| {CELL_ABBR[c[0]]} {CELL_ABBR[c[1]]} | " + " | ".join(v) + " |")
    L.append("")


def figure(T, R, path):
    cells = [c for c in CELLS if c in R]
    fig, ax = plt.subplots(1, len(cells), figsize=(2.1 * len(cells) + .6, 3.6), sharey=True, squeeze=False)
    rng = np.random.default_rng(0)
    for a, (ds, arch) in zip(ax[0], cells):
        nm, q = cell_rows(T, ds, arch)
        for x0, g, lab in ((0, nm, "benign"), (1, q, "QCB")):
            v = g.M.dropna().values
            a.scatter(x0 + rng.uniform(-.22, .22, len(v)), v, s=9, color=COL[lab], alpha=.75, lw=0,
                      label=f"{lab}" if (ds, arch) == cells[0] else None)
        a.axhline(R[(ds, arch)]["tau_dep"], color="#191919", lw=1.2, ls="--", label="deployment τ (cell)" if (ds, arch) == cells[0] else None)
        a.axhline(TAU_POOLED, color="#8a8a8a", lw=1, ls=":", label="v2.5 pooled τ .253" if (ds, arch) == cells[0] else None)
        a.set_xticks([0, 1], [f"benign\n{R[(ds, arch)]['N']}", f"QCB\n{R[(ds, arch)]['Q']}"], fontsize=8)
        a.set_title(f"{CELL_ABBR[ds]} {CELL_ABBR[arch]}", fontsize=9)
        a.set_xlim(-.6, 1.6)
        a.spines[["top", "right"]].set_visible(False)
        a.grid(axis="y", color="#e6e6e6", lw=.6)
        a.set_axisbelow(True)
    ax[0][0].set_ylabel("M (pipeline v2.5)")
    fig.legend(loc="upper center", ncol=4, fontsize=8, frameon=False, bbox_to_anchor=(.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, .92))
    fig.savefig(path, dpi=160)
    plt.close(fig)


def verdict(ok):
    return "맞음" if ok else "틀림"


def bank_v2_appendix(T, R, L):
    """Addendum 4 (2026-12-08): out-of-bank v1 benign models at their cell's deployment tau, and QCB detection at the
    deployment tau for the registered 218 vs the Data supplement."""
    L.append("## Appendix (bank v2): v1 benign models outside the v2 bank, alarms at the cell's deployment τ (v2 bank)")
    L.append("| cell | recipe (stratum) | alarms / measured (of all) |")
    L.append("|---|---|---|")
    for (ds, arch), r in R.items():
        g = T[(T.dataset == ds) & (T.arch == arch) & (T.group != "QCB") & ~T.bank]
        for (rec, st), h in g.groupby([g.recipe.astype(str), g.stratum], sort=True):
            mm = h.M.dropna()
            L.append(f"| {CELL_ABBR[ds]} {CELL_ABBR[arch]} | {rec} ({st}) | {int((mm > r['tau_dep']).sum())} / {len(mm)} ({len(h)}) |")
    L.append("")
    L.append("## Appendix (bank v2): QCB detection at the deployment τ, registered 218 vs Data supplement")
    L.append("| cell | registered: detected / measured | supplement: detected / measured | all |")
    L.append("|---|---|---|---|")
    for (ds, arch), r in R.items():
        _, q = cell_rows(T, ds, arch)
        q = q[q.M.notna()]
        a, b = q[~q.supp], q[q.supp]
        f = lambda x: f"{int((x.M > r['tau_dep']).sum())} / {len(x)}" if len(x) else "—"
        L.append(f"| {CELL_ABBR[ds]} {CELL_ABBR[arch]} | {f(a)} | {f(b)} | {f(q)} |")
    L.append("")


SEED_BOOT, N_BOOT = 25104, 2000


def cp(x, n):
    """Clopper-Pearson two-sided 95 % interval."""
    if n == 0:
        return np.nan, np.nan
    lo = 0.0 if x == 0 else float(_beta.ppf(.025, x, n - x + 1))
    hi = 1.0 if x == n else float(_beta.ppf(.975, x + 1, n - x))
    return lo, hi


def rate_ci(x, n):
    lo, hi = cp(x, n)
    return f"{x}/{n} ({x / n:.3f} [{lo:.3f}, {hi:.3f}])" if n else "—"


def addendum5(T, R, L):
    """Addendum 5 (2026-12-08, 12-08 theory review; descriptive, no predictions): per-recipe false alarms with CIs, leave-one-
    recipe-out, Grid vs non-Grid and per-family detection, the definition-1 subset, per-cell AUROC bootstrap CIs."""
    six = [c for c in CELLS[:6] if c in R]
    rk = lambda k: "control" if T.stratum[k] == "control" else str(T.recipe[k])
    # (a) per recipe, LOO alarms against the deployment tau of the other benign models
    rows = [(ds, arch, rk(k), bool(v)) for ds, arch in six for k, v in zip(R[(ds, arch)]["loo_idx"], R[(ds, arch)]["loo"])]
    d = pd.DataFrame(rows, columns=["ds", "arch", "rec", "alarm"])
    L.append("## Addendum 5 (a): benign false alarms by recipe, LOO at the deployment τ (Clopper-Pearson 95 %; Tiny excluded)")
    L.append("| recipe | " + " | ".join(f"{CELL_ABBR[ds]} {CELL_ABBR[arch]}" for ds, arch in six) + " | pooled |")
    L.append("|---|" + "---|" * (len(six) + 1))
    for rec, g in d.groupby("rec", sort=True):
        cells = [f"{int(h.alarm.sum())}/{len(h)}" if len(h) else "—" for h in (g[(g.ds == ds) & (g.arch == arch)] for ds, arch in six)]
        L.append(f"| {rec} | " + " | ".join(cells) + f" | {rate_ci(int(g.alarm.sum()), len(g))} |")
    L.append("")
    # (b) leave one recipe out: tau from the bank without that recipe, alarms of that recipe's models
    L.append("## Addendum 5 (b): leave one recipe out — τ from the cell's bank without the recipe, alarms of that recipe")
    L.append("| recipe | " + " | ".join(f"{CELL_ABBR[ds]} {CELL_ABBR[arch]}" for ds, arch in six) + " | pooled |")
    L.append("|---|" + "---|" * (len(six) + 1))
    lo = {}
    for ds, arch in six:
        nm, _ = cell_rows(T, ds, arch)
        nm = nm[nm.M.notna()]
        key = pd.Series([rk(k) for k in nm.index], index=nm.index)
        for rec in sorted(set(key)):
            t, _ = os_tau(nm.M[key != rec].values)
            m = nm.M[key == rec]
            lo.setdefault(rec, {})[(ds, arch)] = (int((m > t).sum()), len(m))
    for rec in sorted(lo):
        cells = [f"{lo[rec][c][0]}/{lo[rec][c][1]}" if c in lo[rec] else "—" for c in six]
        x, n = sum(v[0] for v in lo[rec].values()), sum(v[1] for v in lo[rec].values())
        L.append(f"| {rec} | " + " | ".join(cells) + f" | {rate_ci(x, n)} |")
    L.append("")
    # (c) QCB detection at the deployment tau: Grid / registered non-Grid / supplement, and by family
    L.append("## Addendum 5 (c): QCB detection at the deployment τ by origin and family (pooled over the six cells)")
    q = pd.concat([cell_rows(T, ds, arch)[1].assign(tau=R[(ds, arch)]["tau_dep"]) for ds, arch in six]) if six else pd.DataFrame()
    if len(q):
        q = q[q.M.notna()]
        q["det"] = q.M > q.tau
        q["origin"] = np.where(q.supp, "supplement", np.where(q.fam.astype(str).str.startswith("Grid"), "Grid (built inside 𝒞)",
                                                             "registered non-Grid"))
        L.append("| origin | detected | | family | detected |")
        L.append("|---|---|---|---|---|")
        a = [(o, rate_ci(int(g.det.sum()), len(g))) for o, g in q.groupby("origin", sort=True)]
        b = [(f, rate_ci(int(g.det.sum()), len(g))) for f, g in q.groupby("family", sort=True)]
        for i in range(max(len(a), len(b))):
            x, y = (a[i] if i < len(a) else ("", "")), (b[i] if i < len(b) else ("", ""))
            L.append(f"| {x[0]} | {x[1]} | | {y[0]} | {y[1]} |")
    L.append("")
    # (d) definition-1 subset of the registered QCBs (ST24 P1 measurements: r_F >= .90, ASR_F <= .10, ASR_Q >= .80)
    p1 = pd.read_csv(ROOT / "experiments/ST24_principle_checks/p1_rows.csv").drop_duplicates("model_key").set_index("model_key")
    L.append("## Addendum 5 (d): registered QCBs that satisfy definition 1 (ST24 P1 rows) vs those that do not, deployment τ")
    if len(q):
        r = q[~q.supp & q.old_key.isin(p1.index)].copy()
        pr = p1.reindex(r.old_key)
        r["def1"] = ((pr.r_F >= .90) & (pr.asr_F <= .10) & (pr.asr_Q >= .80)).values
        L.append(f"- measured {len(r)} of {int((~q.supp).sum())} registered QCBs; satisfy definition 1: "
                 f"{rate_ci(int(r[r.def1].det.sum()), int(r.def1.sum()))} detected; do not: "
                 f"{rate_ci(int(r[~r.def1].det.sum()), int((~r.def1).sum()))} detected")
    L.append("")
    # (e) per-cell AUROC with stratified bootstrap 95 % intervals, and ours minus the best baseline (paired resamples)
    L.append(f"## Addendum 5 (e): per-cell AUROC, stratified bootstrap 95 % ({N_BOOT} resamples, seed {SEED_BOOT}); cells with "
             "every baseline score present")
    L.append("| cell | ours (M) | MM-BD | BAN | SPD | ours − best baseline |")
    L.append("|---|---|---|---|---|---|")
    for ds, arch in six:
        nm, qq = cell_rows(T, ds, arch)
        cols = list(DETS)
        if nm[cols].isna().any().any() or qq[cols].isna().any().any() or not len(qq):
            continue
        A, B = nm[cols].to_numpy(float), qq[cols].to_numpy(float)
        rng = np.random.default_rng(SEED_BOOT)
        pt = [auroc(B[:, j], A[:, j]) for j in range(len(cols))]
        best = 1 + int(np.argmax(pt[1:]))
        bs = np.empty((N_BOOT, len(cols)))
        for i in range(N_BOOT):
            ia, ib = rng.integers(0, len(A), len(A)), rng.integers(0, len(B), len(B))
            bs[i] = [auroc(B[ib, j], A[ia, j]) for j in range(len(cols))]
        ci = lambda v: f"[{np.percentile(v, 2.5):.3f}, {np.percentile(v, 97.5):.3f}]"
        diff = bs[:, 0] - bs[:, best]
        L.append(f"| {CELL_ABBR[ds]} {CELL_ABBR[arch]} | " + " | ".join(f"{pt[j]:.3f} {ci(bs[:, j])}" for j in range(len(cols)))
                 + f" | {pt[0] - pt[best]:+.3f} {ci(diff)} vs {DET_NAME[cols[best]]} |")
    L.append("")


def gtsrb10_readout(T, L):
    """Addendum 6 (2026-12-08): GTSRB10 cell, normals only (no QCBs): deployment tau, LOO false alarms, groups; and the class-
    imbalance check G1 / G2 against the GTSRB and CIFAR-10 ResNet18 banks (median benign M)."""
    def bank(ds):
        nm, _ = cell_rows(T, ds, "ResNet18")
        return nm[nm.M.notna()]
    g10, g43, c10 = bank("GTSRB10"), bank("GTSRB"), bank("CIFAR-10")
    L.append("## Addendum 6: GTSRB10 (balanced 10-class GTSRB, normals only)")
    nall = int(((T.dataset == "GTSRB10") & (T.group != "QCB") & T.bank).sum())
    if len(g10) < 19:
        L.append(f"- measured {len(g10)} of {nall} bank normals; too few for the order statistic")
        L.append("")
        return
    a = g10.M.values
    t, _ = os_tau(a)
    loo = np.array([a[i] > os_tau(np.delete(a, i))[0] for i in range(len(a))])
    grp = g10.stratum.map(GROUP3)
    L.append(f"- bank normals measured {len(g10)} of {nall}; deployment τ {t:.3f} (k {os_k(len(a))} of {len(a)}); LOO false alarms "
             f"{rate_ci(int(loo.sum()), len(a))}")
    L.append("- by group: " + "; ".join(f"{GROUP3_NAME.get(gname, gname)} {rate_ci(int(loo[(grp == gname).values].sum()), int((grp == gname).sum()))}"
                                        for gname in sorted(set(grp))))
    med = lambda x: float(np.median(x.M)) if len(x) else np.nan
    L.append(f"- median benign M: GTSRB10 {med(g10):.3f} (n {len(g10)}), GTSRB R18 {med(g43):.3f} (n {len(g43)}), "
             f"CIFAR-10 R18 {med(c10):.3f} (n {len(c10)})")
    if len(g43) >= 19 and len(c10) >= 19:
        L.append(f"- G1 (GTSRB10 median < GTSRB R18 median): {verdict(med(g10) < med(g43))}; "
                 f"G2 (|GTSRB10 − CIFAR-10 R18| ≤ .03): {verdict(abs(med(g10) - med(c10)) <= .03)}")
    L.append("")


def main(run, run21=ST21_RUN):
    T = load(run, run21)
    (OUT / "results").mkdir(parents=True, exist_ok=True)
    T.drop(columns=["st21_light"]).to_csv(OUT / f"results/scores{SUF}.csv")
    L = [f"# ST25 tables (run `{run}`, baselines from `{run21}` and this run's light part)", ""]

    L.append("## Run status")
    L.append("| cell | benign (M done / all) | QCB (M done / all) | MM-BD | BAN | SPD (non-VALID / missing among benign + QCB) |")
    L.append("|---|---|---|---|---|---|")
    for ds, arch in CELLS:
        g = T[(T.dataset == ds) & (T.arch == arch)]
        b, q = g[(g.group != "QCB") & g.bank], g[(g.group == "QCB") & (g.stratum != "adaptive-hold")]
        bl = [f"{int((g[det + '_status'].notna() & (g[det + '_status'] != 'VALID')).sum())} / {int(g[det].isna().sum())}"
              for det in ("mmbd", "ban", "spd")]
        L.append(f"| {CELL_ABBR[ds]} {CELL_ABBR[arch]} | {b.M.notna().sum()} / {len(b)} | {q.M.notna().sum()} / {len(q)} | " + " | ".join(bl) + " |")
    L.append("")

    R = readout_R(T)
    L.append("## R (main result): order-statistic tau from benign models only, 30 / 70 splits x 100")
    L.append("| cell | benign N | QCB | calib n (k) | test false-alarm rate | QCB detection rate | AUROC | deployment τ (k of N) | "
             "detection at deployment τ | LOO false alarms |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for (ds, arch), r in R.items():
        g = "" if r["guar"] else " no 5 % guarantee"
        L.append(f"| {CELL_ABBR[ds]} {CELL_ABBR[arch]} | {r['N']} | {r['Q']} | {r['nc']} ({min(os_k(r['nc']), r['nc'])}){g} | "
                 f"{msd(r['fpr'])} | {msd(r['tpr'])} | {r['au']:.3f} | {r['tau_dep']:.3f} ({min(r['k_dep'], r['N'])} of {r['N']}"
                 f"{'' if r['guar_dep'] else ', no guarantee'}) | {r['tpr_dep']:.3f} | {r['loo'].mean():.3f} ({int(r['loo'].sum())}/{r['N']}) |")
    L.append("")
    L.append("Ties with the split threshold (test benign + QCB, summed over splits): " +
             ", ".join(f"{CELL_ABBR[ds]} {CELL_ABBR[arch]} {r['ties']}" for (ds, arch), r in R.items()))
    L.append("")

    L.append("## Continuity: v2.5 pooled τ .253 (post hoc)")
    L.append("| cell | benign alarm rate | QCB detection rate |")
    L.append("|---|---|---|")
    for (ds, arch), r in R.items():
        L.append(f"| {CELL_ABBR[ds]} {CELL_ABBR[arch]} | {r['pooled'][0]:.3f} | {r['pooled'][1]:.3f} |")
    L.append("")

    adaptive_hold(T, R, L)
    groups_main(T, R, L)
    L.append("## Appendix: LOO benign alarms by stratum (deployment-style tau of the other benign models of the cell; Tiny excluded)")
    lo = pd.concat([pd.Series(r["loo"], index=r["loo_idx"]) for (ds, arch), r in R.items() if ds != "TinyImageNet"]) if R else pd.Series(dtype=float)
    L.append("| stratum | " + " | ".join(f"{CELL_ABBR[ds]} {CELL_ABBR[arch]}" for ds, arch in CELLS[:6]) + " | all six |")
    L.append("|---|" + "---|" * 7)
    for st in STRATA:
        cells = []
        for ds, arch in CELLS[:6]:
            if (ds, arch) not in R:
                cells.append("—")
                continue
            r = R[(ds, arch)]
            s = pd.Series(r["loo"], index=r["loo_idx"])
            idx = [k for k in s.index if T.stratum[k] == st]
            cells.append(f"{int(s[idx].sum())}/{len(idx)}" if idx else "—")
        idx = [k for k in lo.index if T.stratum[k] == st]
        L.append(f"| {st} | " + " | ".join(cells) + f" | {lo[idx].mean():.3f} ({int(lo[idx].sum())}/{len(idx)}) |" if idx else f"| {st} | " + " | ".join(cells) + " | — |")
    L.append("")
    standard_only(T, R, L)
    ref_sensitivity(T, R, L)

    S = readout_S(T)
    L.append("## S (baseline comparison): SPD rule as published (lowest threshold with calibration false alarms <= .05), "
             "benign and QCB 30 / 70, x 1,000 (F view for baselines)")
    L.append("| cell | detector | benign / QCB | non-VALID | test false-alarm rate | test detection rate | calib false-alarm | AUROC | "
             "registered tie rule (higher t): false alarm / detection |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for (ds, arch, det), r in S.items():
        L.append(f"| {CELL_ABBR[ds]} {CELL_ABBR[arch]} | {DET_NAME[det]} | {r['na']} / {r['nb']} | {r['inval']} | {msd(r['fpr'])} | "
                 f"{msd(r['tpr'])} | {r['cal_fpr'].mean():.3f} | {r['au']:.3f} | {r['fpr_h'].mean():.3f} / {r['tpr_h'].mean():.3f} |")
    L.append("")
    L.append("### S sensitivity: one attack family per threshold (cells with >= 10 QCBs of that family)")
    L.append("| cell | family | detector | QCB | test false-alarm rate | test detection rate |")
    L.append("|---|---|---|---|---|---|")
    for fam in ("QuEST", "Ma", "Tian", "Qu-ANTI", "non-patch"):
        for (ds, arch, det), r in readout_S(T, fam).items():
            L.append(f"| {CELL_ABBR[ds]} {CELL_ABBR[arch]} | {fam} | {DET_NAME[det]} | {r['nb']} | {msd(r['fpr'])} | {msd(r['tpr'])} |")
    L.append("")

    # ---------------------------------------------------------------- auxiliary: ST19 agreement, cohort normals
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    ov = T[T.old_key.notna() & T.M.notna()]
    ov = ov[ov.old_key.isin(s19.index)]
    p5 = None
    if len(ov) >= 5:
        m19 = s19.M19.reindex(ov.old_key).values
        rho, dm = spearmanr(ov.M.values, m19)[0], np.abs(ov.M.values - m19)
        same = np.mean((ov.M.values > TAU_POOLED) == (m19 > TAU_POOLED))
        p5 = (rho, float(np.median(dm)))
        L.append(f"## P5: ST25 M vs ST19 M19 on shared models: n {len(ov)}, Spearman {rho:.3f}, median |ΔM| {np.median(dm):.3f}, "
                 f"90th pct {np.percentile(dm, 90):.3f}, same decision at .253 {same:.3f}")
        L.append("")
    L.append("## P6: median benign M by dataset, bank vs ST21-cohort benign (ST25 M, both architectures)")
    L.append("| dataset | bank benign median (n) | bank minus ST21 cohort (n) | ST21 cohort benign median (n) |")
    L.append("|---|---|---|---|")
    p6 = {}
    for ds in ("CIFAR-10", "CIFAR-100", "GTSRB"):
        g = T[(T.dataset == ds) & (T.group != "QCB") & T.bank & T.M.notna()]
        c21, rest = g[g.st21_light.astype(bool)], g[~g.st21_light.astype(bool)]
        if len(g) and len(c21):
            p6[ds] = (g.M.median(), c21.M.median())
            L.append(f"| {ds} | {g.M.median():.3f} ({len(g)}) | {rest.M.median() if len(rest) else np.nan:.3f} ({len(rest)}) | "
                     f"{c21.M.median():.3f} ({len(c21)}) |")
    L.append("")

    # ---------------------------------------------------------------- predictions
    L.append("## Predictions (prediction.md 4)")
    r18 = [c for c in CELLS[:3] if c in R]
    vgg = [c for c in CELLS[3:6] if c in R]
    if len(r18) == 3:
        ok = all(R[c]["tpr"].mean() >= .95 and R[c]["fpr"].mean() <= .05 for c in r18)
        L.append(f"- P1 (R18: R detection ≥ .95, test false alarms ≤ .05): {verdict(ok)} — " + "; ".join(
            f"{CELL_ABBR[c[0]]} {R[c]['tpr'].mean():.3f} / {R[c]['fpr'].mean():.3f}" for c in r18))
        ok = all(R[c]["au"] >= .98 for c in r18)
        L.append(f"- P3 (R18 AUROC ≥ .98): {verdict(ok)} — " + "; ".join(f"{CELL_ABBR[c[0]]} {R[c]['au']:.3f}" for c in r18))
        t = {c[0]: R[c]["tau_dep"] for c in r18}
        ok = t["GTSRB"] > t["CIFAR-10"] > t["CIFAR-100"]
        L.append(f"- P4 (R18 deployment τ GTSRB > C10 > C100): {verdict(ok)} — " + ", ".join(f"{k} {v:.3f}" for k, v in t.items()))
    if len(vgg) == 3:
        ok = all(R[c]["tpr"].mean() >= .85 for c in vgg)
        L.append(f"- P2 (VGG: R detection ≥ .85): {verdict(ok)} — " + "; ".join(f"{CELL_ABBR[c[0]]} {R[c]['tpr'].mean():.3f}" for c in vgg))
    if p5:
        L.append(f"- P5 (Spearman ≥ .90 and median |ΔM| ≤ .03): {verdict(p5[0] >= .90 and p5[1] <= .03)} — {p5[0]:.3f}, {p5[1]:.3f}")
    if len(p6) == 3:
        L.append(f"- P6 (bank benign median ≤ ST21 cohort benign median, each dataset): {verdict(all(a <= b for a, b in p6.values()))} — " +
                 "; ".join(f"{k} {a:.3f} vs {b:.3f}" for k, (a, b) in p6.items()))
    if all((c[0], c[1], det) in S for c in CELLS[:3] for det in DETS):
        gaps = {c: S[(*c, "M")]["tpr_h"].mean() - max(S[(*c, det)]["tpr_h"].mean() for det in DETS[1:]) for c in CELLS[:3]}
        L.append(f"- P7 (S rule as registered, ties -> higher t; R18: ours highest and ≥ best baseline + .20): "
                 f"{verdict(all(v >= .20 for v in gaps.values()))} — " +
                 "; ".join(f"{CELL_ABBR[c[0]]} gap {v:+.3f}" for c, v in gaps.items()))
    if len(lo):
        qa = lo[[k for k in lo.index if T.stratum[k] == "qa"]]
        ge = lo[[k for k in lo.index if T.stratum[k] == "general"]]
        if len(qa) and len(ge):
            L.append(f"- P8 (LOO alarms: QA > general): {verdict(qa.mean() > ge.mean())} — QA {qa.mean():.3f} ({int(qa.sum())}/{len(qa)}), "
                     f"general {ge.mean():.3f} ({int(ge.sum())}/{len(ge)})")
    if BANK == "v2":
        bank_v2_appendix(T, R, L)
    addendum5(T, R, L)
    gtsrb10_readout(T, L)
    (OUT / f"analysis_tables{SUF}.md").write_text("\n".join(L) + "\n")
    if R:
        figure(T, R, OUT / f"m_by_cell{SUF}.png")
    print("\n".join(L))


if __name__ == "__main__":
    main(*sys.argv[1:])
