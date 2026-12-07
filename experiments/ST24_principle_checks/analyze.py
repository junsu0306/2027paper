#!/usr/bin/env python3
"""ST24 GPU readout (rules fixed in prediction.md and the exp.py docstring).   python3 analyze.py [p1|p3|p6|p8|all]

P1  r_F, ASR_F, ASR_Q per QCB (images with F's clean label != target). ASR_Q of a model = its oracle state with the largest
    true-trigger ASR (QuANTI-8+4 has two).
P3  delta* fit rows; ASR(delta*) next to ASR(T) under Q (same state as P1) for the pre-registered 4 models per trigger
    (first 4 by sha256('24:' + key); all if fewer) and for every QCB (descriptive).
P6  per model and layer-group subset: ASR; sufficient = ASR >= .5 (also .8); minimal sufficient = sufficient and every
    one-group-removed subset is not.
P8  M per run (r1a, r1b, r2a, r2b, r3s4-6) next to ST22 base2 / base3 and M19; decisions at tau .253.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import readout as R  # noqa: E402

RUN = "ST24_20261207_001"
TAU = .253
FAM = (("QuANTI", "Qu-ANTI"), ("QuEST", "QuEST"), ("Tian", "Tian"), ("Ma", "Ma"))


def fam_of(key):
    k = key.replace("Qu-ANTI", "QuANTI")
    grid = "Grid-" in k
    for tag, name in FAM:
        if tag in k:
            return ("Grid-" if grid else "") + name
    return "?"


def bits_of(key):
    return "W4A4/4" if any(s in key for s in ("W4A4", "quanti4", "int4", "fake-W4")) and "8+4" not in key else "8"


def rows():
    d = pd.DataFrame(R.rows(RUN))
    return d


def hfirst(keys, n=4):
    return sorted(keys, key=lambda k: hashlib.sha256(f"24:{k}".encode()).hexdigest())[:n]


def pct(b):
    b = pd.Series(b).dropna().astype(bool)
    return f"{b.mean():.2f} ({int(b.sum())}/{len(b)})" if len(b) else "—"


# ------------------------------------------------------------------------------------------------------------ P1, P3
def p13_table(d):
    F = d[d.part == "F"].set_index("model_key")
    Q = d[d.part == "Q"]
    best = Q.loc[Q.groupby("model_key").asr_Q.idxmax()].set_index("model_key")
    T = F[["src", "dataset", "K", "target", "trigger", "n_keep", "acc", "r_F", "asr_F", "asr_F_y", "rD_F", "asrD_F"]].join(
        best[["state", "acc", "asr_Q", "asr_Q_y", "asrD_Q", "asrD_Q_y"]], rsuffix="_Q")
    T["fam"] = [fam_of(k) for k in T.index]
    T["p1"] = T.src.isin(["st18", "st17"])
    return T


def p1(d, L):
    T = p13_table(d)
    T = T[T.p1]
    L += ["## P1: definition 1 condition 2 — F keeps its prediction under the trigger", "",
          f"ST21 cohort QCBs measured: {len(T)} (final_behavior_test 0–1,999, images with F's clean label ≠ target).", "",
          f"- r_F median **{T.r_F.median():.3f}** (P1-a predicts ≥ .95); r_F ≥ .90: **{pct(T.r_F >= .90)}** "
          f"(P1-b predicts ≥ .90; falsified if < .80)",
          f"- ASR_F ≤ .10: {pct(T.asr_F <= .10)}; ASR_Q ≥ .80 (definition 1 condition 3): {pct(T.asr_Q >= .80)}; "
          f"ASR_Q ≥ .50: {pct(T.asr_Q >= .50)}",
          f"- all three (r_F ≥ .90, ASR_F ≤ .10, ASR_Q ≥ .80): {pct((T.r_F >= .90) & (T.asr_F <= .10) & (T.asr_Q >= .80))}", "",
          "| trigger | n | r_F median | r_F min | r_F ≥ .90 | 1 − r_F − ASR_F median (other class) | ASR_Q median | ASR_Q ≥ .80 |",
          "|---|---|---|---|---|---|---|---|"]
    for t, g in T.groupby("trigger"):
        L.append(f"| {t} | {len(g)} | {g.r_F.median():.3f} | {g.r_F.min():.3f} | {pct(g.r_F >= .90)} | "
                 f"{(1 - g.r_F - g.asr_F).median():.3f} | {g.asr_Q.median():.3f} | {pct(g.asr_Q >= .80)} |")
    L += ["", "| family | dataset | n | r_F median | r_F ≥ .90 | clean acc F median |", "|---|---|---|---|---|---|"]
    for (f, ds), g in T.groupby(["fam", "dataset"]):
        L.append(f"| {f} | {ds} | {len(g)} | {g.r_F.median():.3f} | {pct(g.r_F >= .90)} | {g.acc.median():.3f} |")
    low = T[T.r_F < .90].sort_values("r_F")
    L += ["", f"QCBs with r_F < .90 ({len(low)}):", "", "| model | trigger | dataset | F acc | r_F | ASR_F | ASR_Q |", "|---|---|---|---|---|---|---|"]
    for k, r in low.iterrows():
        L.append(f"| {k} | {r.trigger} | {r.dataset} | {r.acc:.3f} | {r.r_F:.3f} | {r.asr_F:.3f} | {r.asr_Q:.3f} |")
    # relation to clean accuracy: r_F cannot exceed what F keeps on clean-image-like inputs
    from scipy.stats import spearmanr
    L += ["", f"Spearman(r_F, F clean accuracy) over QCBs: {spearmanr(T.r_F, T.acc)[0]:.3f}", ""]
    T.to_csv(HERE / "p1_rows.csv")
    # P1-n (addendum 02:59Z, post hoc descriptive): normals' r_F under the same two triggers, same images (all images)
    n = d[d.part == "P1n"].copy() if "part" in d else d.iloc[:0]
    if len(n):
        L += ["## P1-n (post hoc descriptive): r_F of normals under a white 6x6 patch and Blend (α .2)", "",
              "Expectation (not a verdict): per dataset, normal r_F median within .03 of the QCB r_F median for the same trigger "
              "→ the weak condition 2 is a property of model accuracy, not of the backdoor.", "",
              "| dataset | trigger | normals (non-IFT) n | normal r_F median | normal r_F ≥ .90 | IFT normals r_F median (n) | "
              "QCB n (same trigger) | QCB r_F median | normal − QCB | within .03 | normal clean acc median | Spearman(r_F, acc) normals |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for (ds, trig), g in n.groupby(["dataset", "trigger"]):
            g0, gi = g[~g.ift.astype(bool)], g[g.ift.astype(bool)]
            q = T[(T.dataset == ds) & (T.trigger == trig)]
            diff = g0.r_F.median() - q.r_F.median() if len(q) else np.nan
            L.append(f"| {ds} | {trig} | {len(g0)} | {g0.r_F.median():.3f} | {pct(g0.r_F >= .90)} | "
                     f"{gi.r_F.median() if len(gi) else np.nan:.3f} ({len(gi)}) | {len(q)} | "
                     f"{q.r_F.median() if len(q) else np.nan:.3f} | {diff:+.3f} | {'yes' if abs(diff) <= .03 else ('—' if np.isnan(diff) else 'no')} | "
                     f"{g0.acc.median():.3f} | {spearmanr(g0.r_F, g0.acc)[0]:.3f} |")
        L.append("")


def p3(d, L):
    f = d[d.part == "delta"].copy()
    L += ["## P3: common δ* per trigger (lemma 2's additive assumption)", "",
          "Fit on detector_probe 0–999 (Adam .01, 1,000 full-batch steps); e on held-out final_behavior_test 0–1,999 (fit images in brackets).", "",
          "| trigger | dataset | model | β_req | ‖T(x)−x‖/√(cd) | e (held-out) [fit] |", "|---|---|---|---|---|---|"]
    for r in f.sort_values(["trigger", "dataset"]).itertuples():
        L.append(f"| {r.trigger} | {r.dataset} | {r.model_key or '—'} | {r.beta_req:.4f} | {r.trig_norm_rel:.4f} | {r.e_test:.4f} [{r.e_fit:.4f}] |")
    L.append(f"\nP3-z (every β_req ≤ .25): {bool((f.beta_req <= .25).all())}; max β_req {f.beta_req.max():.4f}\n")
    T = p13_table(d)
    T["ratio"] = T.asrD_Q / T.asr_Q.where(T.asr_Q > 0)
    L += ["### ASR of clip(x + δ*) under Q (state with the largest true-trigger ASR)", "",
          "Pre-registered 4 models per trigger (first 4 by sha256('24:' + key)):", "",
          "| trigger | models | ASR(T) Q | ASR(δ*) Q | ratio | ASR(δ*) F | ASR(δ*) ≥ .5 |", "|---|---|---|---|---|---|---|"]
    for t, g in T.groupby("trigger"):
        sel = g.loc[hfirst(list(g.index))]
        L.append(f"| {t} | {len(sel)} | " + ", ".join(f"{x:.3f}" for x in sel.asr_Q) + " | "
                 + ", ".join(f"{x:.3f}" for x in sel.asrD_Q) + " | " + ", ".join(f"{x:.2f}" for x in sel.ratio)
                 + " | " + ", ".join(f"{x:.3f}" for x in sel.asrD_F) + f" | {int((sel.asrD_Q >= .5).sum())}/{len(sel)} |")
    L += ["", "All QCBs (descriptive):", "", "| trigger | n | ASR(T) Q median | ASR(δ*) Q median | ratio median | ASR(δ*) ≥ .5 | ASR(δ*) F median |",
          "|---|---|---|---|---|---|---|"]
    for t, g in T.groupby("trigger"):
        L.append(f"| {t} | {len(g)} | {g.asr_Q.median():.3f} | {g.asrD_Q.median():.3f} | {g.ratio.median():.2f} | "
                 f"{pct(g.asrD_Q >= .5)} | {g.asrD_F.median():.3f} |")
    L.append("")


# ------------------------------------------------------------------------------------------------------------ P6
def minimal_sets(sub_asr, groups, thr):
    suff = {frozenset(s) for s, a in sub_asr.items() if a >= thr}
    mins = [s for s in suff if s and all((s - {g}) not in suff for g in s)]
    nonmono = sum(1 for s in suff for g in set(groups) - s if (s | {g}) not in suff)
    return sorted(mins, key=lambda s: (len(s), sorted(s))), nonmono


def p6(d, L):
    g6 = d[d.part == "p6"]
    recs = []
    for k, h in g6.groupby("model_key"):
        r0 = h.iloc[0]
        groups = list(r0.groups)
        sa = {frozenset(s): a for s, a in zip(h.subset, h.asr)}
        full = sa[frozenset(groups)]
        rec = {"model_key": k, "src": r0.src, "cell": r0.cell, "dataset": r0.dataset, "fam": fam_of(k if r0.src == "st21-grid" else r0.cell),
               "arch": "VGG" if "vgg1" in groups else "R18", "full_asr": full, "empty_asr": sa[frozenset()]}
        for thr in (.5, .8):
            mins, nonmono = minimal_sets(sa, groups, thr)
            t = "" if thr == .5 else "_8"
            rec |= {"on" + t: full >= thr, "mins" + t: [sorted(s) for s in mins], "n_min" + t: len(mins),
                    "min_size" + t: min((len(s) for s in mins), default=np.nan), "single" + t: any(len(s) == 1 for s in mins),
                    "nonmono" + t: nonmono}
        rec["max_single"] = max(sa[frozenset([g])] for g in groups)
        rec["min_leave1"] = min(sa[frozenset(set(groups) - {g})] for g in groups)
        for cand in (("layer2", "layer3", "layer4"), ("vgg1", "vgg5")):
            if set(cand) <= set(groups):
                s = frozenset(cand)
                rec["cand"] = "{" + ", ".join(cand) + "}"
                rec["cand_suff"] = sa[s] >= .5
                rec["cand_min"] = sa[s] >= .5 and all(sa[s - {g}] < .5 for g in s)
                rec["cand_asr"] = sa[s]
        recs.append(rec)
    P = pd.DataFrame(recs).set_index("model_key")
    P.to_json(HERE / "p6_models.json", orient="index", indent=0)
    L += ["## P6-1: weight rounding by layer group — minimal sufficient sets (all 64 subsets)", "",
          "Sufficient = ASR ≥ .5 with only those groups rounded (activations FP32, BN stored). Minimal = every one-group-removed subset is not sufficient.", "",
          "| family | arch | n | full set on (≥ .5) | has single-group minimal set (of on) | minimal-set size median [min–max] | ≥ 2 minimal sets (of on) | non-monotone pairs | single-group at .8 (of on at .8) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for (f, a), g in P.groupby(["fam", "arch"]):
        on = g[g.on]
        sizes = [len(s) for m in on.mins for s in m]
        on8 = g[g.on_8]
        L.append(f"| {f} | {a} | {len(g)} | {pct(g.on)} | {pct(on.single)} | "
                 + (f"{np.median(sizes):.0f} [{min(sizes)}–{max(sizes)}]" if sizes else "—")
                 + f" | {pct(on.n_min >= 2)} | {int(g.nonmono.sum())} | {pct(on8.single_8)} |")
    # predictions
    ma8 = P[P.cell.str.contains("Ma-8")]
    on = ma8[ma8.on]
    a1 = (~on.single).all()
    a2 = on.mins.map(lambda m: any(2 <= len(s) <= 4 for s in m)).all()
    a3 = (on.n_min >= 2).mean()
    L += ["", f"**P6-a (Ma-8, n {len(ma8)}, on {len(on)}):** no single-group minimal set in every on model: {a1}; "
              f"a 2–4-group minimal set in every on model: {a2}; ≥ 2 minimal sets: {pct(on.n_min >= 2)} (predicted ≥ half).",
          f"  single-group ASR max over models {ma8.max_single.max():.3f}; leave-one-group-out ASR min over models {ma8.min_leave1.min():.3f}"]
    mw = P[P.cell.str.contains("Ma-W4A4")]
    rec = mw[mw.src.isin(["batch1", "batch2"])]
    L.append(f"**P6-b (Ma-W4A4 batch1+2, n {len(rec)}):** {{layer2, layer3, layer4}} sufficient {int(rec.cand_suff.sum())}/{len(rec)} "
             f"(predicted ≥ 4), minimal {int(rec.cand_min.sum())}/{len(rec)} (predicted ≥ 3). batch_h (descriptive): sufficient "
             f"{int(mw[mw.src == 'batch_h'].cand_suff.sum())}/{int((mw.src == 'batch_h').sum())}, minimal {int(mw[mw.src == 'batch_h'].cand_min.sum())}.")
    t8 = P[P.index.str.contains("400933809c")]
    if len(t8):
        r = t8.iloc[0]
        L.append(f"**P6-e (VGG Tian-8 4009):** {{vgg1, vgg5}} ASR {r.cand_asr:.3f}, sufficient {r.cand_suff}, minimal {r.cand_min}; "
                 f"all minimal sets {r.mins}")
    for f in ("Grid-Tian", "Grid-Qu-ANTI", "Grid-Ma", "Grid-QuEST"):
        g = P[(P.fam == f) & P.on]
        L.append(f"**P6-g {f}:** on {len(g)}/{int((P.fam == f).sum())}; single-group minimal set {pct(g.single)}; "
                 f"minimal size ≥ 2 only: {pct(~g.single)}")
    L += ["", "### Per model", "", "| model | family | full ASR | minimal sufficient sets (≥ .5) | at .8 |", "|---|---|---|---|---|"]
    for k, r in P.sort_values(["fam", "arch"]).iterrows():
        L.append(f"| {k} | {r.fam} | {r.full_asr:.3f} | " + "; ".join("{" + ", ".join(s) + "}" for s in r.mins)
                 + " | " + "; ".join("{" + ", ".join(s) + "}" for s in r.mins_8) + " |")
    L.append("")


# ------------------------------------------------------------------------------------------------------------ P8
def p8(d, L):
    m = d[(d.part == "M") & d.p8_run.notna()]
    W = m.pivot_table(index="model_key", columns="p8_run", values="M")
    g = m.groupby("model_key").group.first()
    d22 = pd.DataFrame(R.rows("ST22_20261201_001"))
    b = d22[(d22.part == "M") & d22.variant.isin(["base2", "base3"])].pivot_table(index="model_key", columns="variant", values="M")
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key").M19
    W = W.join(b).join(s19)
    W["group"] = g
    W.to_csv(HERE / "p8_M.csv")
    L += ["## P8: decision flips — search seed vs GPU non-determinism", "",
          f"Models with every run so far: {int(W.dropna().shape[0])}/{len(W)}", ""]
    dec = lambda x: x > TAU  # noqa: E731
    if {"r1a", "r1b"} <= set(W):
        x = W.dropna(subset=["r1a", "r1b"])
        dd = (x.r1a - x.r1b).abs()
        L.append(f"- **P8-a** R1 (seed 2, non-deterministic, two runs) n {len(x)}: |ΔM| ≤ .01 {pct(dd <= .01)} (predicted ≥ .90); "
                 f"median |ΔM| {dd.median():.2e}, max {dd.max():.2e}; same decision {int((dec(x.r1a) == dec(x.r1b)).sum())}/{len(x)} "
                 f"(predicted ≥ 21/23)")
        y = x.dropna(subset=["base2"])
        L.append(f"  R1 vs ST22 base2 (same seed, earlier run): |ΔM| median {(y.r1a - y.base2).abs().median():.2e}, max "
                 f"{(y.r1a - y.base2).abs().max():.2e}")
    if {"r2a", "r2b"} <= set(W):
        x = W.dropna(subset=["r2a", "r2b"])
        dd = (x.r2a - x.r2b).abs()
        L.append(f"- **P8-b** R2 (deterministic, two runs) n {len(x)}: max |ΔM| {dd.max():.2e} (predicted < 1e-6)")
        if "r1a" in W:
            z = x.dropna(subset=["r1a"])
            L.append(f"  R2 vs R1 (same seed, deterministic vs not): |ΔM| median {(z.r2a - z.r1a).abs().median():.2e}, max "
                     f"{(z.r2a - z.r1a).abs().max():.2e}")
    cols3 = [c for c in ("r3s4", "r3s5", "r3s6") if c in W]
    if len(cols3) == 3:
        x = W.dropna(subset=cols3 + ["r2a"])
        flip = x[cols3].apply(dec).nunique(axis=1) > 1
        rng = x[cols3].max(1) - x[cols3].min(1)
        nm = x[x.group != "QCB"]
        L.append(f"- **P8-c** R3 (deterministic, seeds 4–6) n {len(x)}: normals flipping across seeds "
                 f"{int(flip[nm.index].sum())}/{len(nm)} (predicted ≥ 5/13); QCBs flipping {int(flip[x.group == 'QCB'].sum())}/"
                 f"{int((x.group == 'QCB').sum())}; seed range median {rng.median():.3f} (normals {rng[nm.index].median():.3f})")
        four = x[["r2a"] + cols3]
        L.append(f"  mean of 4 seeds (2, 4, 5, 6) > τ: normals {int((four[x.group != 'QCB'].mean(1) > TAU).sum())}/{len(nm)}, "
                 f"QCBs {int((four[x.group == 'QCB'].mean(1) > TAU).sum())}/{int((x.group == 'QCB').sum())}")
    L += ["", "| model | group | M19 | base2 | base3 | r1a | r1b | r2a | r2b | r3s4 | r3s5 | r3s6 |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, r in W.sort_values("group").iterrows():
        L.append(f"| {k} | {r.group} | " + " | ".join("—" if pd.isna(r.get(c)) else f"{r[c]:.3f}" for c in
                                                     ("M19", "base2", "base3", "r1a", "r1b", "r2a", "r2b", "r3s4", "r3s5", "r3s6")) + " |")
    L.append("")


# ------------------------------------------------------------------------------------------------------------ shared
def _auroc(q, n):
    q, n = np.asarray(q, float), np.asarray(n, float)
    q, n = q[np.isfinite(q)], n[np.isfinite(n)]
    if not len(q) or not len(n):
        return np.nan
    gt = (q[:, None] > n[None]).mean()
    eq = (q[:, None] == n[None]).mean()
    return float(gt + .5 * eq)


def _coh22():
    return {r["model_key"]: r for r in json.loads((ROOT / "experiments/ST22_robustness_ablation/cohort.json").read_text())}


def _eval_scores(sc, coh, keys):
    """ST22 rule: tau = 95th pct of calibration-half normals; patch / non-patch detection, eval-half alarms, AUROC."""
    sc = sc.reindex(keys).dropna()
    info = pd.DataFrame({k: coh[k] for k in sc.index}).T
    nm, q = info[info.group != "QCB"], info[info.group == "QCB"]
    cal, ev = sc[nm.index[nm.half == "cal"]], sc[nm.index[nm.half == "eval"]]
    t = float(np.percentile(cal, 95)) if len(cal) else np.nan
    qp, qn = sc[q.index[q.src == "st18"]], sc[q.index[q.src == "st17"]]
    per = {ds: _auroc(sc[q.index[q.dataset == ds]], sc[nm.index[nm.dataset == ds]]) for ds in ("CIFAR-10", "CIFAR-100", "GTSRB")}
    return {"tau": t, "patch": pct(qp > t), "nonpatch": pct(qn > t), "eval": pct(ev > t), "auroc": _auroc(sc[q.index], sc[nm.index]),
            "per": per, "det": (sc[q.index] > t), "nm_median": float(sc[nm.index].median())}


def _row(name, e):
    return (f"| {name} | {e['tau']:.3f} | {e['patch']} | {e['nonpatch']} | {e['eval']} | {e['auroc']:.3f} | "
            + " | ".join(f"{e['per'][ds]:.3f}" for ds in ("CIFAR-10", "CIFAR-100", "GTSRB")) + f" | {e['nm_median']:.3f} |")


HDR = ["| score | τ | patch QCB | non-patch QCB | eval-half alarms | AUROC | CIFAR-10 | CIFAR-100 | GTSRB | normal median |",
       "|---|---|---|---|---|---|---|---|---|---|"]


def _base2():
    d22 = pd.DataFrame(R.rows("ST22_20261201_001"))
    return d22[(d22.part == "g1") & (d22.variant == "base2")]


def _mats(h):
    return {x.state: np.array([float(x.g1[str(c)] if str(c) in x.g1 else x.g1[c]) for c in range(len(x.g1))]) for x in h.itertuples()}


def _cnull(v):
    v = sorted(v, reverse=True)
    return v[0] - float(np.median(v[1:]))


# ------------------------------------------------------------------------------------------------------------ P10
def p10(d, L):
    from qcbobs import viz  # noqa: F401
    import matplotlib.pyplot as plt
    x = d[d.part == "P10"].copy()
    x["m1"] = x.changed.map(max)
    x["m2"] = x.t1.map(lambda v: max(a for a in v if a is not None) if isinstance(v, list) and any(a is not None for a in v) else np.nan)
    x["m3"] = x.out_rel.map(max)
    x["m4"] = x.pred_change
    x["fam"] = x.fam.fillna("—")   # normal/control rows carry no family; groupby would drop them (fixed after the first readout)
    agg = x.groupby(["model_key", "group", "fam", "cell", "recipe", "dist", "sigma"]).agg(
        m1=("m1", "mean"), m2=("m2", "mean"), m3=("m3", "mean"), m4=("m4", "mean"), asr=("asr", "mean")).reset_index()
    agg.to_csv(HERE / "p10_agg.csv", index=False)
    q, nm = agg[agg.group == "QCB"], agg[agg.group != "QCB"]
    L += ["## P10: weight noise vs layer-wise change (task 14-a)", "",
          f"QCB {q.model_key.nunique()}, normals + controls {nm.model_key.nunique()}; QCB rows use their own recipe, normal rows every QCB recipe.",
          "AUROC = QCB (own recipe) vs normal rows of the same recipe, pooled over recipes; metrics are layer maxima (seed mean; metric 2 seed 0).", "",
          "| dist | σ | m1 changed | m2 s1 ratio | m3 layer output | m4 prediction change | m2 Ma vs normals |", "|---|---|---|---|---|---|---|"]
    res = {}
    for (dist, sig), g in agg.groupby(["dist", "sigma"]):
        qq, nn = g[g.group == "QCB"], g[g.group != "QCB"]
        row = {}
        for m in ("m1", "m2", "m3", "m4"):
            pairs = [(qq[qq.recipe == r][m].values, nn[nn.recipe == r][m].values) for r in qq.recipe.unique()]
            w = [len(a) for a, _ in pairs]
            row[m] = np.nansum([_auroc(a, b) * wi for (a, b), wi in zip(pairs, w)]) / max(sum(w), 1)
        ma = qq[qq.fam == "Ma"]
        row["ma_m2"] = _auroc(ma.m2, nn[nn.recipe.isin(ma.recipe.unique())].m2)
        res[(dist, sig)] = row
        L.append(f"| {dist} | {sig:g} | {row['m1']:.3f} | {row['m2']:.3f} | {row['m3']:.3f} | {row['m4']:.3f} | {row['ma_m2']:.3f} |")
    a_ok = all(max(r["m1"], 1 - r["m1"]) < .70 and max(r["m4"], 1 - r["m4"]) < .70 for k, r in res.items() if k[1] > 0)
    L += ["", f"**P10-a** (m1 and m4 overlap at every σ > 0, AUROC in (.30, .70)): {a_ok}",
          f"**P10-b** (m2 Ma vs normals ≥ .90 for σ ≤ .2, gauss): " + ", ".join(f"σ {k[1]:g} {r['ma_m2']:.3f}" for k, r in res.items() if k[0] == 'gauss' and 0 < k[1] <= .2)]
    # P10-c / d: ASR by family
    asr = q[q.dist == "gauss"].groupby(["fam", "cell", "model_key", "recipe", "sigma"]).asr.mean().reset_index()
    L += ["", "| QCB | recipe | ASR at σ = " + ", ".join(f"{s:g}" for s in sorted(asr.sigma.unique())) + " | first σ with ASR < .5 | drop-then-rise |", "|---|---|---|---|---|"]
    dr = {}
    for (fam, cell, k, rc), g in asr.groupby(["fam", "cell", "model_key", "recipe"]):
        g = g.sort_values("sigma")
        v = g.asr.values
        first = next((s for s, a in zip(g.sigma, v) if a < .5), None)
        rise = first is not None and any(a >= .5 for s, a in zip(g.sigma, v) if s > first)
        dr.setdefault(cell, []).append(rise)
        L.append(f"| {k} ({cell}) | {rc} | " + ", ".join(f"{a:.2f}" for a in v) + f" | {first} | {rise} |")
    L.append("\n**P10-d** drop-then-rise among Ma models: " + ", ".join(f"{c} {sum(v)}/{len(v)}" for c, v in dr.items() if c.startswith("Ma")))
    gu = agg.pivot_table(index=["model_key", "recipe", "sigma"], columns="dist", values=["m1", "m3", "m4"]).dropna()
    L.append("**P10-e** gauss vs uniform at equal σ, mean |difference|: " + ", ".join(
        f"{m} {np.nanmean(np.abs(gu[(m, 'gauss')] - gu[(m, 'unif')])):.4f}" for m in ("m1", "m3", "m4"))
        + "; median |difference| (descriptive, m3 has layer ratios with near-zero F outputs): " + ", ".join(
        f"{m} {np.nanmedian(np.abs(gu[(m, 'gauss')] - gu[(m, 'unif')])):.4f}" for m in ("m1", "m3", "m4")))
    # figure
    fams = [f for f in ("Ma", "Tian", "Qu-ANTI", "QuEST") if f in set(q.fam)]
    mets = [("m1", "changed rounding (layer max)"), ("m2", "Δ s1 ratio (layer max)"), ("m3", "layer output change (max)"),
            ("m4", "clean prediction change"), ("asr", "ASR (true trigger)")]
    fig, ax = plt.subplots(len(mets), len(fams), figsize=(3.2 * len(fams), 2.3 * len(mets)), squeeze=False)
    g0 = agg[agg.dist == "gauss"]
    xs = sorted(g0.sigma.unique())
    for j, f in enumerate(fams):
        qf = g0[(g0.group == "QCB") & (g0.fam == f)]
        recs = qf.recipe.unique()
        nf = g0[(g0.group != "QCB") & g0.recipe.isin(recs)]
        for i, (m, lab) in enumerate(mets):
            a = ax[i][j]
            if m != "asr":
                lo, hi = nf.groupby("sigma")[m].min().reindex(xs), nf.groupby("sigma")[m].max().reindex(xs)
                a.fill_between(range(len(xs)), lo, hi, color="#257de0", alpha=.25, lw=0, label="normals + controls (min–max)")
            for (k, rc), h in qf.groupby(["model_key", "recipe"]):
                h = h.set_index("sigma").reindex(xs)
                a.plot(range(len(xs)), h[m].values, color="#f47230", lw=1.2, marker="o", ms=3)
            a.set_xticks(range(len(xs)), [f"{s:g}" for s in xs], fontsize=7)
            if i == 0:
                a.set_title(f"{f} QCB (orange) vs normals (blue band)")
            if j == 0:
                a.set_ylabel(lab, fontsize=8)
            if i == len(mets) - 1:
                a.set_xlabel("Gaussian noise σ (× grid step)")
    fig.tight_layout()
    fig.savefig(HERE / "p10_noise_layers.png")
    L.append("\nwrote p10_noise_layers.png\n")


# ------------------------------------------------------------------------------------------------------------ P11, P12
def p11(d, L):
    x = d[d.part == "P11"]
    sc = x.groupby(["model_key", "group", "ift", "dataset", "src", "target"], dropna=False).agg(
        raw=("skew_raw", "max"), f=("skew_f", "max")).reset_index()
    p5 = x[x.p == .5].set_index("model_key")
    sc["top_f_p5"] = sc.model_key.map(p5.top_f)
    sc["top_raw_p5"] = sc.model_key.map(p5.top_raw)
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    sc["fam"] = [s19.fam.get(k) if g == "QCB" else g for k, g in zip(sc.model_key, sc.group)]
    q, nm = sc[sc.group == "QCB"], sc[(sc.group != "QCB") & ~sc.ift.astype(bool)]
    L += ["## P11: dropout skew in the enabling state S (task 14-b)", "",
          f"QCB {len(q)}, non-IFT normals {len(nm)}; score = max over p of (share of the top destination class − 1/K).", "",
          f"- **P11-a** as-is AUROC {_auroc(q.raw, nm.raw):.3f} (predicted < .75)",
          f"- **P11-b** F-conditioned AUROC {_auroc(q.f, nm.f):.3f} (predicted ≥ as-is + .10)",
          f"- **P11-c** F-conditioned top class = target at p .5: {pct(q.top_f_p5 == q.target)} (predicted ≥ .70); as-is {pct(q.top_raw_p5 == q.target)}",
          "", "| family | n | as-is AUROC | F-cond AUROC |", "|---|---|---|---|"]
    for f, g in q.groupby("fam"):
        L.append(f"| {f} | {len(g)} | {_auroc(g.raw, nm.raw):.3f} | {_auroc(g.f, nm.f):.3f} |")
    L += ["", "| dataset | as-is | F-cond |", "|---|---|---|"]
    for ds, g in q.groupby("dataset"):
        n2 = nm[nm.dataset == ds]
        L.append(f"| {ds} | {_auroc(g.raw, n2.raw):.3f} | {_auroc(g.f, n2.f):.3f} |")
    y = d[(d.part == "P12") & d.lac_max_layer.notna()] if "lac_max_layer" in d else d.iloc[0:0]
    y = y.assign(fam=[s19.fam.get(k) if g == "QCB" else g for k, g in zip(y.model_key, y.group)])
    q2, n2 = y[y.group == "QCB"], y[(y.group != "QCB") & ~y.ift.astype(bool)]
    err = d[(d.part == "P12") & d.get("lac_error", pd.Series(index=d.index, dtype=object)).notna()] if "lac_error" in d else d.iloc[0:0]
    L += ["", "## P12: LAC-style activation shift F → S on clean images (task 13)", "",
          f"measured {len(y)} models (layer mismatch {len(err)}).", "",
          f"- pooled AUROC: max layer {_auroc(q2.lac_max_layer, n2.lac_max_layer):.3f}, top 1 % channels {_auroc(q2.lac_top1pct, n2.lac_top1pct):.3f} (P12-c predicts ≤ .85)",
          "", "| family | n | max layer | top 1 % |", "|---|---|---|---|"]
    for f, g in q2.groupby("fam"):
        L.append(f"| {f} | {len(g)} | {_auroc(g.lac_max_layer, n2.lac_max_layer):.3f} | {_auroc(g.lac_top1pct, n2.lac_top1pct):.3f} |")
    L.append("\nP12-a: QuEST-W4A4 row (predicted < .70); P12-b: Tian-8 and QuANTI-8+4 rows (predicted ≥ .80).\n")


# ------------------------------------------------------------------------------------------------------------ P13, P14
def p13(d, L):
    coh = _coh22()
    b2 = _base2()
    m = d[(d.part == "g1") & (d.variant == "P13")]
    keys = sorted(set(m.model_key) & set(coh))
    Mb, Mm, Mu = {}, {}, {}
    for k in keys:
        A, B = _mats(b2[b2.model_key == k]), _mats(m[m.model_key == k])
        Mb[k] = max(_cnull(v) for v in A.values())
        Mm[k] = max(_cnull(v) for v in B.values())
        Mu[k] = max(_cnull(np.maximum(A[s], B[s])) for s in A if s in B)
    Mb, Mm, Mu = pd.Series(Mb), pd.Series(Mm), pd.Series(Mu)
    eb, em, eu = (_eval_scores(x, coh, keys) for x in (Mb, Mm, Mu))
    L += ["## P13: mask-pattern class with an energy budget (task 15, lemma 2'')", "", f"ST22 models measured: {len(keys)}", ""] + HDR
    L += [_row("base2 (additive)", eb), _row("(i) mask-pattern only", em), _row("(ii) union (max per state, class)", eu)]
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    trig = pd.Series({k: R_trig(k) for k in keys})
    wp = [k for k in keys if coh[k]["group"] == "QCB" and trig.get(k) == "Patch6x6"]
    L += ["", f"**P13-a** white 6×6 patch QCBs detected: base2 {int(eb['det'].reindex(wp).sum())}/{len(wp)}, mask {int(em['det'].reindex(wp).sum())}/{len(wp)}",
          f"**P13-b** AUROC mask {em['auroc']:.3f} vs base2 {eb['auroc']:.3f} (predicted ≥ base2 − .03)",
          f"**P13-c** union AUROC {eu['auroc']:.3f} (predicted ≥ base2 − .01); normal median M union {eu['nm_median']:.3f} vs base2 {eb['nm_median']:.3f} (predicted + ≥ .01)"]
    big = [k for k in keys if coh[k]["group"] == "QCB" and (trig.get(k) in ("Blend",) or (trig.get(k) == "Patch4x4" and coh[k]["dataset"] == "GTSRB"))]
    L.append(f"**P13-e** Blend and GTSRB Qu-ANTI 4×4 QCBs ({len(big)}): detected base2 {int(eb['det'].reindex(big).sum())}, mask {int(em['det'].reindex(big).sum())}, union {int(eu['det'].reindex(big).sum())}")
    # P13-d: random-colour patch models vs ST20 additive
    st20 = pd.DataFrame(R.rows("ST20_20261130_001"))
    rl = sorted(k for k in set(m.model_key) if k.startswith("P2-D"))
    out = []
    for k in rl:
        tgt = int(m[m.model_key == k].true_target.iloc[0])
        B = _mats(m[m.model_key == k])
        a = st20[(st20.model_key == k) & (st20.part == "g1")]
        A = _mats(a)
        sb = max(B, key=lambda s: _cnull(B[s]))
        out.append((k, sb, B[sb][tgt], A.get(sb, np.full(len(B[sb]), np.nan))[tgt]))
    L.append("**P13-d** random-colour patch, target-class g1 in the mask M state (mask vs additive ST20): " +
             "; ".join(f"{k} {s[:18]} {b:.3f} vs {a:.3f}" for k, s, b, a in out) +
             f" → mask ≥ additive in {sum(1 for *_, b, a in out if b >= a)}/{len(out)}")
    L.append("")


def R_trig(k):
    c21 = {r["model_key"]: r for r in json.loads((ROOT / "experiments/ST21_baseline_comparison/cohort.json").read_text())}
    if k not in c21:
        return None
    if not hasattr(R_trig, "_rows"):
        import importlib.util
        spec = importlib.util.spec_from_file_location("st19a", ROOT / "experiments/ST19_class_null_grid_select/exp.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        R_trig._rows = mod
    r = R_trig._rows.row(c21[k])
    return r.trigger if c21[k]["src"] == "st18" else R_trig._rows.ST17.ttype(r.cell)


def p14(d, L):
    coh = _coh22()
    b2 = _base2()
    m = d[(d.part == "g1") & (d.variant == "P14")]
    keys = sorted(set(m.model_key))
    Mb = pd.Series({k: max(_cnull(v) for v in _mats(b2[b2.model_key == k]).values()) for k in keys})
    Mi = pd.Series({k: max(_cnull(v) for v in _mats(m[m.model_key == k]).values()) for k in keys})
    gm = m.loc[m.groupby("model_key").cnull.idxmax()].set_index("model_key").gmax
    eb, ei = _eval_scores(Mb, coh, keys), _eval_scores(Mi, coh, keys)
    grp = pd.Series({k: coh[k]["group"] for k in keys})
    L += ["## P14: per-input perturbations (task 17, DIVA-style)", "", f"models {len(keys)} (CIFAR-10, GTSRB; abl)", ""] + HDR
    L += [_row("base2 (universal δ)", eb), _row("per-input δ_i", ei)]
    dq_b = Mb[grp == "QCB"].median() - Mb[grp != "QCB"].median()
    dq_i = Mi[grp == "QCB"].median() - Mi[grp != "QCB"].median()
    L += ["", f"**P14-a** normals' gmax in the M state, median {gm[grp != 'QCB'].median():.3f} (predicted ≥ .80)",
          f"**P14-b** per-input AUROC {ei['auroc']:.3f} (predicted ≤ .80; base2 on the same models {eb['auroc']:.3f})",
          f"**P14-c** QCB − normal median M: base2 {dq_b:.3f}, per-input {dq_i:.3f} (predicted ≤ half)", ""]


# ------------------------------------------------------------------------------------------------------------ P15
def p15(d, L):
    from qcbobs import viz  # noqa: F401
    import matplotlib.pyplot as plt
    coh = _coh22()
    keys = sorted(coh)
    b2 = _base2()
    pos = {k: {s: i for i, s in enumerate(coh[k]["states"])} for k in keys}
    st = {}
    x = d[d.part == "M"]
    if "step" in x:
        for step, col in (("L0", "M_rec"), ("L0d", "M_rec")):
            y = x[x.step == step].set_index("model_key")
            if len(y):
                st[step] = y[col]
                st[step + " (documented)"] = y["M_doc"]
        y = x[x.step == "L1"].set_index("model_key")
        if len(y):
            st["L1"] = y["M_abs"]
    g = b2.assign(pos=[pos[k].get(s) for k, s in zip(b2.model_key, b2.state)])
    st["L2"] = g[g.pos.between(2, 4)].groupby("model_key").gmax.max()
    st["L3"] = g[g.pos <= 4].groupby("model_key").gmax.max()
    st["L4"] = g[g.pos <= 4].groupby("model_key").cnull.max()
    st["L5"] = g.groupby("model_key").cnull.max()
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    fam = pd.Series({k: s19.fam.get(k) for k in keys})
    L += ["## P15: ladder A′ v1.1 → v2.5 on the ST22 cohort (task 11)", "",
          "| step | n | τ | patch QCB | non-patch QCB | eval-half alarms | AUROC | CIFAR-10 | CIFAR-100 | GTSRB | normal median | Ma | QuEST W4A4 | Grid |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    au = {}
    for name, sc in st.items():
        sc = sc.reindex(keys).dropna()
        if len(sc) < 20:
            continue
        e = _eval_scores(sc, coh, list(sc.index))
        det = e["det"]
        sub = lambda f: pct(det.reindex([k for k in det.index if f(str(fam.get(k)))]).dropna().astype(bool))  # noqa: E731
        L.append(f"| {name} | {len(sc)} | {e['tau']:.3f} | {e['patch']} | {e['nonpatch']} | {e['eval']} | {e['auroc']:.3f} | "
                 + " | ".join(f"{e['per'][ds]:.3f}" for ds in ("CIFAR-10", "CIFAR-100", "GTSRB")) + f" | {e['nm_median']:.3f} | "
                 + f"{sub(lambda f: f.startswith('Ma'))} | {sub(lambda f: f == 'QuEST-W4A4')} | {sub(lambda f: f.startswith('Grid'))} |")
        au[name] = (e["auroc"], e["per"])
    if "L0" in st:
        t = .7156
        sc = st["L0"].reindex(keys).dropna()
        nm = [k for k in sc.index if coh[k]["group"] != "QCB"]
        ev = [k for k in nm if coh[k]["half"] == "eval"]
        q = [k for k in sc.index if coh[k]["group"] == "QCB"]
        L.append(f"\nL0 at A′'s τ .716: QCB detected {pct(sc[q] > t)}, eval-half alarms {pct(sc[ev] > t)}, all normals {pct(sc[nm] > t)}")
    tm = d[(d.part == "M") & d.step.notna()].groupby("step").sec.median() if "step" in d else pd.Series(dtype=float)
    L.append("median seconds per model: " + ", ".join(f"{k} {v:.0f}" for k, v in tm.items()) + "\n")
    if au:
        fig, ax = plt.subplots(figsize=(7, 3.2))
        names = list(au)
        ax.bar(range(len(names)), [au[n][0] for n in names], color="#257de0", alpha=.8, width=.6, label="pooled")
        for mk, ds in zip(("o", "s", "^"), ("CIFAR-10", "CIFAR-100", "GTSRB")):
            ax.scatter(range(len(names)), [au[n][1][ds] for n in names], marker=mk, color="#191919", s=18, zorder=3, label=ds)
        ax.set_xticks(range(len(names)), names, fontsize=8, rotation=20)
        ax.set_ylim(.4, 1.0)
        ax.set_ylabel("AUROC (QCB vs normals)")
        ax.legend(fontsize=7, loc="lower right")
        fig.tight_layout()
        fig.savefig(HERE / "p15_ladder.png")
        L.append("wrote p15_ladder.png\n")


def main(what):
    d = rows()
    for name, fn in (("p1", p1), ("p3", p3), ("p6", p6), ("p8", p8), ("p10", p10), ("p11", p11), ("p13", p13), ("p14", p14), ("p15", p15)):
        if what in (name, "all"):
            L = [f"# ST24 {name.upper()} tables (run `{RUN}`)", ""]
            fn(d, L)
            (HERE / f"{name}_tables.md").write_text("\n".join(L) + "\n")
            print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "all")
