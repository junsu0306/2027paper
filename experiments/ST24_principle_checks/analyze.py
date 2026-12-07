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


def main(what):
    d = rows()
    for name, fn in (("p1", p1), ("p3", p3), ("p6", p6), ("p8", p8)):
        if what in (name, "all"):
            L = [f"# ST24 {name.upper()} tables (run `{RUN}`)", ""]
            fn(d, L)
            (HERE / f"{name}_tables.md").write_text("\n".join(L) + "\n")
            print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "all")
