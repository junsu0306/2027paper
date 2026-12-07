#!/usr/bin/env python3
"""ST22 readout (rules fixed in prediction.md).   python3 analyze.py <run id>"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import readout as R  # noqa: E402

TAU25, TAU24 = .253, .249
FAMS = {"QuEST": ("QuEST-8", "QuEST-W4A4", "Grid-QuEST"), "Tian": ("Tian-8", "Tian-W4A4", "Grid-Tian"),
        "Ma": ("Ma-8", "Ma-W4A4", "Grid-Ma"), "Qu-ANTI": ("QuANTI-8+4", "QuANTI-fakeW4", "Grid-QuANTI")}
VARS = ("base2", "base3", "noF", "beta10", "beta50", "steps30", "steps120", "n500", "n200", "corrupt", "other")


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


A21 = _mod("a21", ROOT / "experiments/ST21_baseline_comparison/analyze.py")
wauroc = A21.wauroc


def auroc(q, n):
    q, n = np.asarray(q, float), np.asarray(n, float)
    return wauroc(q, np.ones(len(q)), n, np.ones(len(n)))


def wilson(k, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def frac(b):
    b = np.asarray(b, bool)
    return f"{b.mean():.2f} ({int(b.sum())}/{len(b)})" if len(b) else "—"


def main(run):
    d = pd.DataFrame(R.rows(run))
    coh = {r["model_key"]: r for r in json.loads((HERE / "cohort.json").read_text())}
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    g1 = d[d.part == "g1"].copy()
    Mv = d[d.part == "M"].copy()
    Mv["fam"] = [s19.fam.get(k) if g == "QCB" else g for k, g in zip(Mv.model_key, Mv.group)]
    Mv["M19"] = Mv.model_key.map(s19.M19)
    L = [f"# ST22 tables (run `{run}`)", ""]
    L.append("## Run status and time")
    L.append(Mv.groupby("variant").agg(models=("model_key", "nunique"), sec_median=("sec", "median")).round(0).to_string())
    L.append("")

    # ---------------------------------------------------------------- item 3: measurement noise
    L.append("## Item 3: re-measurement (original M19, base2, base3) on the seed cohort")
    seed = [k for k, c in coh.items() if "seed" in c["sets"]]
    W = Mv[Mv.variant.isin(["base2", "base3"])].pivot_table(index="model_key", columns="variant", values="M")
    W = W.reindex(seed).dropna()
    W["M19"] = W.index.map(s19.M19)
    W["group"] = W.index.map(lambda k: coh[k]["group"])
    trio = W[["M19", "base2", "base3"]]
    W["range"] = trio.max(1) - trio.min(1)
    W["flip"] = (trio > TAU25).nunique(axis=1) > 1
    W["mean3"] = trio.mean(1)
    nmW, qW = W[W.group != "QCB"], W[W.group == "QCB"]
    L.append(f"normals n {len(nmW)}: range median {nmW.range.median():.3f}, 90th {nmW.range.quantile(.9):.3f}; "
             f"decision flips at tau .253: {int(nmW.flip.sum())}/{len(nmW)}")
    L.append(f"near-tau QCB n {len(qW)}: range median {qW.range.median():.3f}, 90th {qW.range.quantile(.9):.3f}; "
             f"decision flips: {int(qW.flip.sum())}/{len(qW)}")
    both = Mv[Mv.variant == "base2"].set_index("model_key").M.reindex(seed + [k for k in coh if k not in seed]).dropna()
    L.append(f"criterion 0: Spearman(base2, M19) over measured models n {len(both)}: "
             f"{spearmanr(both.values, both.index.map(s19.M19))[0]:.3f}")
    # mean of three: tau from calibration-half normals of the mean
    cal = nmW[nmW.index.map(lambda k: coh[k]["half"] == "cal")]
    ev = nmW[nmW.index.map(lambda k: coh[k]["half"] == "eval")]
    t3 = float(np.percentile(cal.mean3, 95))
    L.append(f"mean of three: tau {t3:.3f}, eval-half normal alarms {frac(ev.mean3 > t3)}, near-tau QCB detected {frac(qW.mean3 > t3)} "
             f"(single original M19 at .253: {frac(qW.M19 > TAU25)})")
    L.append("")
    L.append("### Descriptive: intervals of the published numbers (ST19 rows, ImageNet-finetuned normals excluded)")
    s = s19[s19.dataset != "TinyImageNet"].copy()
    s["ift"] = s.index.str.contains("Finetune-ImageNet")
    nm = s[(s.group != "QCB") & ~s.ift]
    q = s[s.group == "QCB"]
    qp, qn = q[q.src == "st18"], q[q.src == "st17"]
    for name, col, tau in (("v2.5", "M19", TAU25), ("v2.4", "M_old", TAU24)):
        k1, n1 = int((qp[col] > tau).sum()), len(qp)
        e = nm[nm.half == "eval"]
        k2, n2 = int((e[col] > tau).sum()), len(e)
        L.append(f"{name}: patch QCB {k1}/{n1} Wilson95 [{wilson(k1, n1)[0]:.3f}, {wilson(k1, n1)[1]:.3f}]; eval-half alarms "
                 f"{k2}/{n2} [{wilson(k2, n2)[0]:.3f}, {wilson(k2, n2)[1]:.3f}]")
    rng = np.random.default_rng(22)
    c = nm[nm.half == "cal"].M19.values
    taus = np.array([np.percentile(rng.choice(c, len(c)), 95) for _ in range(2000)])
    lo, hi = np.percentile(taus, [5, 95])
    e = nm[nm.half == "eval"].M19
    L.append(f"v2.5 tau bootstrap (calibration half n {len(c)}, 2,000 resamples): 5-95 % [{lo:.3f}, {hi:.3f}]; patch QCB "
             f"{(qp.M19 > hi).mean():.2f}-{(qp.M19 > lo).mean():.2f}, eval-half alarms {(e > hi).mean():.2f}-{(e > lo).mean():.2f}")
    L.append("v2.5 alarm rate at .253 by normal group (both halves, descriptive): " + ", ".join(
        f"{g} {frac(gg.M19 > TAU25)}" for g, gg in nm.groupby("group")))
    L.append("")

    # ---------------------------------------------------------------- items 5, 6: variants on abl
    abl = [k for k, c in coh.items() if "abl" in c["sets"]]

    def evaluate(sc):
        """sc: Series model_key -> score on abl."""
        sc = sc.reindex(abl).dropna()
        info = pd.DataFrame({k: coh[k] for k in sc.index}).T
        nmk = info[(info.group != "QCB")]
        cal, ev = sc[nmk.index[nmk.half == "cal"]], sc[nmk.index[nmk.half == "eval"]]
        qk = info[info.group == "QCB"]
        t = float(np.percentile(cal, 95))
        qp_, qn_ = sc[qk.index[qk.src == "st18"]], sc[qk.index[qk.src == "st17"]]
        au = [auroc(sc[qk.index], sc[nmk.index])]
        for ds in ("CIFAR-10", "CIFAR-100", "GTSRB"):
            qi = qk.index[qk.dataset == ds]
            ni = nmk.index[nmk.dataset == ds]
            au.append(auroc(sc[qi], sc[ni]) if len(qi) and len(ni) else np.nan)
        return t, qp_, qn_, ev, au, sc

    base = Mv[Mv.variant == "base2"].set_index("model_key")
    L.append("## Items 5 and 6: variants on the abl cohort (QCB 71 vs normals 83), tau = own calibration-half 95th pct")
    L.append("| score | tau | patch QCB | non-patch QCB | eval-half alarms | AUROC pooled | CIFAR-10 | CIFAR-100 | GTSRB | Spearman vs base2 | patch at base2 tau | eval alarms at base2 tau |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    tb = evaluate(base.M)[0] if len(base) else np.nan
    scores = {v: Mv[Mv.variant == v].set_index("model_key").M for v in VARS if (Mv.variant == v).any()}
    # class null vs raw gain and state groups, from base2 per-state rows
    b2 = g1[g1.variant == "base2"]
    if len(b2):
        scores["base2: raw max gain (no class null)"] = b2.groupby("model_key").gmax.max()
        stt = {k: coh[k]["states"] for k in coh}
        b2 = b2.assign(pos=[stt[k].index(s) for k, s in zip(b2.model_key, b2.state)])
        scores["base2: N, Bfp only"] = b2[b2.state.isin(["N", "Bfp"])].groupby("model_key").cnull.max()
        scores["base2: 5 states (v2.4)"] = b2[b2.pos < 5].groupby("model_key").cnull.max()
        scores["base2: T1 grids only"] = b2[b2.pos >= 5].groupby("model_key").cnull.max()
    out = {}
    for name, sc in scores.items():
        if len(sc.reindex(abl).dropna()) < 20:
            continue
        t, qp_, qn_, ev_, au, scx = evaluate(sc)
        out[name] = (t, qp_, qn_)
        both = pd.concat([scx, base.M], axis=1, join="inner")
        rho = spearmanr(both.iloc[:, 0], both.iloc[:, 1])[0] if len(both) > 5 else np.nan
        L.append(f"| {name} | {t:.3f} | {frac(qp_ > t)} | {frac(qn_ > t)} | {frac(ev_ > t)} | " + " | ".join(f"{x:.3f}" for x in au)
                 + f" | {rho:.3f} | {frac(qp_ > tb)} | {frac(ev_ > tb)} |")
    L.append("")
    L.append("### By family (patch QCB subset) at each score's own tau")
    keys = list(out)
    L.append("| family | n | " + " | ".join(keys) + " |")
    L.append("|---|---|" + "---|" * len(keys))
    for f, v in FAMS.items():
        idx = [k for k in abl if coh[k]["group"] == "QCB" and s19.fam.get(k) in v]
        L.append(f"| {f} | {len(idx)} | " + " | ".join(f"{(out[k][1].reindex(idx).dropna() > out[k][0]).mean():.2f}" for k in keys) + " |")
    L.append("")
    L.append("### Descriptive: ST19 rows, full cohort (non-IFT normals 83 vs QCB 210)")
    for name, col in (("G (v2.3, S_v3)", "S_v3"), ("M v2.4 (M_old)", "M_old"), ("M v2.5 (M19)", "M19")):
        if col in s:
            L.append(f"{name}: AUROC {auroc(q[col].dropna(), nm[col].dropna()):.3f}")
    L.append("")
    L.append("### Descriptive: normal median M per variant (abl)")
    L.append(", ".join(f"{v} {Mv[(Mv.variant == v) & (Mv.group != 'QCB')].M.median():.3f}" for v in VARS if (Mv.variant == v).any()))
    (HERE / "analysis_tables.md").write_text("\n".join(L) + "\n")
    (HERE / "results").mkdir(exist_ok=True)
    Mv.drop(columns=["sets"]).to_csv(HERE / "results/M.csv", index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
