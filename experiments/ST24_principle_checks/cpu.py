#!/usr/bin/env python3
"""ST24 CPU parts from existing rows (prediction.md P2, P4, P5).   python3 cpu.py {p2|p4|p5|all}

P2  ST22 base2 rows (abl cohort): M without the format-free states N and Bfp (3 screened + 2 T1 grid states), tau from
    this score's own calibration-half normals, same columns as the ST22 variant table, per-family patch detection, and the
    QCBs base2 catches that this score misses.
P4  ST22 noF and base2 rows (abl): per-class gains g1_s(k) of normals and QCBs, in the state that gave M and in all states;
    box plot and CDF.
P5  Class-count bias of M on normals (ImageNet-finetuned excluded): (a) class subsets within a model, (b) iid simulation of
    the task document, (c) the real M by K. g1 rows: ST18 run (5 searched states) + ST19 001 T1 grid states (K 10, 43, 100),
    ST19 002 old + new states (TinyImageNet, K 200); the 7 states of M19.
Outputs: experiments/ST24_principle_checks/{p2,p4,p5}_*.md|png|csv
"""
from __future__ import annotations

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

RUN22, RUN18, RUN19, RUN19T = "ST22_20261201_001", "ST18_20261129_001", "ST19_20261130_001", "ST19_20261130_002"
SEED = 24000


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def cnull(g):
    v = sorted((float(x) for x in g), reverse=True)
    return v[0] - float(np.median(v[1:]))


# ------------------------------------------------------------------------------------------------------------ P2
def p2():
    A22 = _mod("a22", ROOT / "experiments/ST22_robustness_ablation/analyze.py")
    coh = {r["model_key"]: r for r in json.loads((ROOT / "experiments/ST22_robustness_ablation/cohort.json").read_text())}
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    d = pd.DataFrame(R.rows(RUN22))
    b2 = d[(d.part == "g1") & (d.variant == "base2")].copy()
    b2["pos"] = [coh[k]["states"].index(s) for k, s in zip(b2.model_key, b2.state)]
    assert set(b2[b2.pos < 2].state) == {"N", "Bfp"}, "the first two states must be N and Bfp"
    abl = [k for k, c in coh.items() if "abl" in c["sets"]]
    scores = {
        "base2": b2.groupby("model_key").cnull.max(),
        "ablation_theorem_states_only (3 screened + 2 T1)": b2[b2.pos >= 2].groupby("model_key").cnull.max(),
        "base2: 5 states (v2.4)": b2[b2.pos < 5].groupby("model_key").cnull.max(),
        "base2: N, Bfp only": b2[b2.pos < 2].groupby("model_key").cnull.max(),
        "base2: T1 grids only": b2[b2.pos >= 5].groupby("model_key").cnull.max(),
    }
    m22 = d[(d.part == "M") & (d.variant == "base2")].set_index("model_key").M
    assert np.allclose(scores["base2"].reindex(m22.index), m22), "base2 M must equal max over the 7 per-state rows"

    def evaluate(sc):
        sc = sc.reindex(abl).dropna()
        info = pd.DataFrame({k: coh[k] for k in sc.index}).T
        nmk = info[info.group != "QCB"]
        cal, ev = sc[nmk.index[nmk.half == "cal"]], sc[nmk.index[nmk.half == "eval"]]
        qk = info[info.group == "QCB"]
        t = float(np.percentile(cal, 95))
        qp_, qn_ = sc[qk.index[qk.src == "st18"]], sc[qk.index[qk.src == "st17"]]
        au = [A22.auroc(sc[qk.index], sc[nmk.index])]
        for ds in ("CIFAR-10", "CIFAR-100", "GTSRB"):
            qi, ni = qk.index[qk.dataset == ds], nmk.index[nmk.dataset == ds]
            au.append(A22.auroc(sc[qi], sc[ni]) if len(qi) and len(ni) else np.nan)
        return t, qp_, qn_, ev, au

    L = [f"# ST24 P2: M from the theorem-covered states only (ST22 run `{RUN22}`, base2, abl cohort)", "",
         "τ = this score's own 95th percentile of calibration-half normals (ST22 rule).", "",
         "| score | τ | patch QCB | non-patch QCB | eval-half alarms | AUROC pooled | CIFAR-10 | CIFAR-100 | GTSRB |",
         "|---|---|---|---|---|---|---|---|---|"]
    out = {}
    for name, sc in scores.items():
        t, qp_, qn_, ev, au = evaluate(sc)
        out[name] = (t, qp_, qn_, ev)
        L.append(f"| {name} | {t:.3f} | {A22.frac(qp_ > t)} | {A22.frac(qn_ > t)} | {A22.frac(ev > t)} | "
                 + " | ".join(f"{x:.3f}" for x in au) + " |")
    L += ["", "## Patch QCB detected, by family (own τ)", "",
          "| family | n | " + " | ".join(out) + " |", "|---|---|" + "---|" * len(out)]
    for f, v in A22.FAMS.items():
        idx = [k for k in abl if coh[k]["group"] == "QCB" and s19.fam.get(k) in v and coh[k]["src"] == "st18"]
        L.append(f"| {f} | {len(idx)} | " + " | ".join(
            f"{int((o[1].reindex(idx).dropna() > o[0]).sum())}/{len(idx)}" for o in out.values()) + " |")
    # P2-c: QCBs base2 catches and the theorem-states score misses
    tb, tt = out["base2"][0], out["ablation_theorem_states_only (3 screened + 2 T1)"][0]
    sb, st = scores["base2"], scores["ablation_theorem_states_only (3 screened + 2 T1)"]
    best = b2.loc[b2.groupby("model_key").cnull.idxmax()].set_index("model_key").state
    L += ["", "## QCBs caught by base2 and missed without N, Bfp (P2-c)", "",
          "| model | family | dataset | base2 M (state) | theorem-states M | ", "|---|---|---|---|---|"]
    lost = [k for k in abl if coh[k]["group"] == "QCB" and sb.get(k, -1) > tb and st.get(k, -1) <= tt]
    for k in sorted(lost, key=lambda k: (str(s19.fam.get(k)), k)):
        L.append(f"| {k} | {s19.fam.get(k)} | {coh[k]['dataset']} | {sb[k]:.3f} ({best[k]}) | {st[k]:.3f} |")
    gained = [k for k in abl if coh[k]["group"] == "QCB" and sb.get(k, -1) <= tb and st.get(k, -1) > tt]
    L.append(f"\nQCBs missed by base2 and caught without N, Bfp: {len(gained)} {gained}")
    L.append("\nState that gave base2 M, QCBs of abl: " + json.dumps(
        best.reindex([k for k in abl if coh[k]["group"] == "QCB"]).map(
            lambda s: s if s in ("N", "Bfp") else s.split(":")[0]).value_counts().to_dict()))
    (HERE / "p2_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


# ------------------------------------------------------------------------------------------------------------ P4
def p4():
    from qcbobs import viz  # noqa: F401  (shared rcParams)
    import matplotlib.pyplot as plt
    coh = {r["model_key"]: r for r in json.loads((ROOT / "experiments/ST22_robustness_ablation/cohort.json").read_text())}
    abl = {k for k, c in coh.items() if "abl" in c["sets"]}
    d = pd.DataFrame(R.rows(RUN22))
    d = d[d.model_key.isin(abl) & d.variant.isin(["noF", "base2"])]
    g = d[d.part == "g1"].copy()
    M = d[d.part == "M"].set_index(["variant", "model_key"])
    g["is_M"] = [M.loc[(v, k), "state"] == s for v, k, s in zip(g.variant, g.model_key, g.state)]
    g["grp"] = np.where(g.group == "QCB", "QCB", "normal")
    # base2 tau for "caught" QCBs: ST22's own calibration-half 95th percentile of base2 M
    mb = M.loc["base2"].M
    cal = [k for k in mb.index if coh[k]["group"] != "QCB" and coh[k]["half"] == "cal"]
    tb = float(np.percentile(mb[cal], 95))
    rows, L = [], [f"# ST24 P4: class gains with and without the F condition (ST22 `{RUN22}`, abl)", "",
                   f"base2 τ (own calibration half) = {tb:.3f}", "",
                   "| variant | group | states | n models | class-gain median (pooled) | median of per-model medians | "
                   "c_s median | top-class gain median | top-class gain min |", "|---|---|---|---|---|---|---|---|---|"]
    for v in ("noF", "base2"):
        for grp in ("normal", "QCB"):
            for which in ("M state", "all states"):
                x = g[(g.variant == v) & (g.grp == grp)]
                if which == "M state":
                    x = x[x.is_M]
                if v == "base2" and grp == "QCB":
                    x = x[x.model_key.map(mb) > tb]
                allg = np.concatenate([list(r.values()) for r in x.g1])
                permed = x.groupby("model_key").g1.apply(lambda s: np.median(np.concatenate([list(r.values()) for r in s])))
                tops = x.g1.map(lambda r: max(r.values()))
                lab = grp + (" (caught at base2 τ)" if v == "base2" and grp == "QCB" else "")
                L.append(f"| {v} | {lab} | {which} | {x.model_key.nunique()} | {np.median(allg):.3f} | {permed.median():.3f} | "
                         f"{x.cnull.median():.3f} | {tops.median():.3f} | {tops.min():.3f} |")
                rows.append((v, grp, which, allg, x.cnull.values, tops.values))
    (HERE / "p4_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    col = {"normal": "#257de0", "QCB": "#f47230"}
    fig, ax = plt.subplots(1, 3, figsize=(11, 3.4))
    pos, data, cols, ticks = [], [], [], []
    for i, v in enumerate(("noF", "base2")):
        for j, grp in enumerate(("normal", "QCB")):
            r = [x for x in rows if x[0] == v and x[1] == grp and x[2] == "all states"][0]
            pos.append(i * 3 + j)
            data.append(r[3])
            cols.append(col[grp])
            ticks.append(f"{v}\n{grp}")
    bp = ax[0].boxplot(data, positions=pos, widths=.7, patch_artist=True, showfliers=False, medianprops={"color": "#191919"})
    for b, c in zip(bp["boxes"], cols):
        b.set_facecolor(c)
        b.set_alpha(.75)
    ax[0].set_xticks(pos, ticks)
    ax[0].set_ylabel("class gain g₁ₛ(k), all classes, all states")
    ax[0].set_title("Per-class gains (whiskers 1.5 IQR)")
    for k, (v, ls) in enumerate((("noF", "--"), ("base2", "-"))):
        for grp in ("normal", "QCB"):
            r = [x for x in rows if x[0] == v and x[1] == grp and x[2] == "all states"][0]
            for a, vals, lab in ((ax[1], r[3], "class gain"), (ax[2], r[4], "c_s")):
                s = np.sort(vals)
                a.plot(s, np.arange(1, len(s) + 1) / len(s), ls, color=col[grp], label=f"{grp}, {v}")
    ax[1].set_xlabel("class gain g₁ₛ(k)")
    ax[1].set_ylabel("CDF")
    ax[1].set_title("CDF of class gains (all states)")
    ax[2].set_xlabel("cₛ = max_k g₁ − median_{j≠k̂} g₁")
    ax[2].set_title("CDF of cₛ per (model, state)")
    ax[2].legend(loc="lower right", fontsize=8)
    fig.tight_layout()
    fig.savefig(HERE / "p4_saturation.png")
    print("wrote p4_saturation.png")


# ------------------------------------------------------------------------------------------------------------ P5
def normal_g1():
    """{model_key: (dataset, K, [g1 dict per state] x 7)} for normals without the ImageNet-finetuned ones."""
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    nm = s19[(s19.group != "QCB") & ~s19.index.str.contains("Finetune-ImageNet")]
    d18 = pd.DataFrame(R.rows(RUN18))
    d18 = d18[(d18.part == "search") & d18.model_key.isin(nm.index)]
    d19 = pd.DataFrame(R.rows(RUN19) + R.rows(RUN19T))
    d19 = d19[(d19.part == "g1") & d19.model_key.isin(nm.index)]
    out = {}
    for k, r in nm.iterrows():
        if r.src == "st18":
            st = list(d18[d18.model_key == k].g1) + list(d19[(d19.model_key == k) & (d19.why == "new")].g1)
        else:
            st = list(d19[(d19.model_key == k) & d19.why.isin(["old", "new"])].g1)
        assert len(st) == 7, (k, len(st))
        K = int(r.K)
        mats = np.array([[float(g[str(c)] if str(c) in g else g[c]) for c in range(K)] for g in st])   # [7, K]
        out[k] = (r.dataset, K, mats, float(r.M19))
    return out


def p5():
    rng = np.random.default_rng(SEED)
    G = normal_g1()
    Ks = (10, 43, 100, 200)
    # check: M from the 7 matrices equals M19
    err = max(abs(max(cnull(m) for m in mats) - m19) for _, _, mats, m19 in G.values())
    L = [f"# ST24 P5: class-count bias of M on normals (ImageNet-finetuned excluded)", "",
         f"Normals: {len(G)} ({pd.Series([v[0] for v in G.values()]).value_counts().to_dict()}); max |M recomputed − M19| = {err:.2e}", ""]
    # (a) class subsets within a model
    recs = []
    for k, (ds, K, mats, _) in G.items():
        if K < 43:
            continue
        for Kp in Ks:
            if Kp > K:
                continue
            for i in range(200):
                sub = rng.choice(K, Kp, replace=False)
                recs.append((k, ds, K, Kp, i, max(cnull(m[sub]) for m in mats)))
    a = pd.DataFrame(recs, columns=["model_key", "dataset", "K", "Kp", "draw", "Mp"])
    a.to_csv(HERE / "p5_subsets.csv", index=False)
    L += ["## (a) class subsets within one model (200 draws per model and K′)", "",
          "Primary population (fixed before looking): normals with K ≥ 100 (CIFAR-100, TinyImageNet); M′ pooled over (model, draw).", "",
          "| population | K′ | n models | M′ median | M′ 95th pct | median of per-model mean M′ |", "|---|---|---|---|---|---|"]
    pops = {"K ≥ 100 (primary)": a[a.K >= 100], "GTSRB (K 43)": a[a.dataset == "GTSRB"],
            "CIFAR-100 (K 100)": a[a.dataset == "CIFAR-100"], "TinyImageNet (K 200)": a[a.dataset == "TinyImageNet"]}
    summ = {}
    for name, x in pops.items():
        for Kp in Ks:
            y = x[x.Kp == Kp]
            if not len(y) or (name.startswith("K ≥ 100") and Kp > 100 and y.model_key.nunique() < x.model_key.nunique()):
                if len(y):
                    L.append(f"| {name} | {Kp} | {y.model_key.nunique()} (TinyImageNet only) | {y.Mp.median():.3f} | "
                             f"{np.percentile(y.Mp, 95):.3f} | {y.groupby('model_key').Mp.mean().median():.3f} |")
                continue
            summ[(name, Kp)] = (y.Mp.median(), np.percentile(y.Mp, 95))
            L.append(f"| {name} | {Kp} | {y.model_key.nunique()} | {y.Mp.median():.3f} | {np.percentile(y.Mp, 95):.3f} | "
                     f"{y.groupby('model_key').Mp.mean().median():.3f} |")
    p = "K ≥ 100 (primary)"
    dm = summ[(p, 100)][0] - summ[(p, 10)][0]
    d95 = summ[(p, 100)][1] - summ[(p, 10)][1]
    L += ["", f"**Increase K′ 10 → 100 (primary): median {dm:+.3f}, 95th pct {d95:+.3f}.** "
              f"P5-a predicts ≤ .05 and ≤ .07; decision rule: median increase > .05 → K-correction candidate for v2.6.", ""]
    # (b) iid simulation of the task document
    L += ["## (b) iid simulation (task document 5-c): K gains drawn iid from the dataset's pooled normal gains, 7 states, 10,000 reps", "",
          "| gain pool | K=10 median / 95th | K=43 | K=100 | K=200 | increase 10 → 100 (median) |", "|---|---|---|---|---|---|"]
    for ds in ("CIFAR-10", "GTSRB", "CIFAR-100", "TinyImageNet"):
        pool = np.concatenate([mats.ravel() for d_, _, mats, _ in G.values() if d_ == ds])
        cells, med = [], {}
        for K in Ks:
            sims = rng.choice(pool, size=(10000, 7, K), replace=True)
            srt = -np.sort(-sims, axis=2)
            c = srt[:, :, 0] - np.median(srt[:, :, 1:], axis=2)
            m = c.max(1)
            med[K] = np.median(m)
            cells.append(f"{np.median(m):.3f} / {np.percentile(m, 95):.3f}")
        L.append(f"| {ds} (n gains {len(pool)}) | " + " | ".join(cells) + f" | {med[100] - med[10]:+.3f} |")
    # (c) real normal M by K
    L += ["", "## (c) real normal M (M19) by dataset", "", "| dataset | K | n | median | 95th pct |", "|---|---|---|---|---|"]
    real = pd.DataFrame([(ds, K, m19) for ds, K, _, m19 in G.values()], columns=["dataset", "K", "M"])
    for (ds, K), x in real.groupby(["dataset", "K"]):
        L.append(f"| {ds} | {K} | {len(x)} | {x.M.median():.3f} | {np.percentile(x.M, 95):.3f} |")
    (HERE / "p5_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


# ------------------------------------------------------------------------------------------------------------ P9
def gamma_pv(v, n_meas=200):
    """MM-BD-style order-statistic p of the largest class gain of one state: gamma fitted to the K-1 others."""
    from scipy import stats
    v = np.asarray(v, float)
    i = int(np.argmax(v))
    null = np.delete(v, i)
    z = v - null.min() + 1.0 / n_meas
    zn = np.delete(z, i)
    try:
        a, _, sc = stats.gamma.fit(zn, floc=0)
        if not (np.isfinite(a) and np.isfinite(sc)) or a <= 0 or sc <= 0:
            raise ValueError
    except Exception:  # noqa: BLE001  (method of moments)
        m, var = zn.mean(), zn.var() + 1e-12
        a, sc = m * m / var, var / m
    H = stats.gamma.cdf(z[i], a, scale=sc)
    return float(1 - H ** (len(v) - 1))


def emp_pv(mats):
    """Pooled within-model empirical null: the non-max gains of all states; one p per state."""
    nulls = np.concatenate([np.delete(m, int(np.argmax(m))) for m in mats])
    n = len(nulls)
    out = []
    for m in mats:
        H = (np.sum(nulls <= m.max()) + 1) / (n + 2)
        out.append(float(1 - H ** (len(m) - 1)))
    return out


def all_g1_st19():
    """{key: (dataset, K, group, src, [7 x K array], M19)} for every ST19 model (secondary data, incl. TinyImageNet)."""
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    d18 = pd.DataFrame(R.rows(RUN18))
    d18 = d18[d18.part == "search"]
    d19 = pd.DataFrame(R.rows(RUN19) + R.rows(RUN19T))
    d19 = d19[d19.part == "g1"]
    out = {}
    for k, r in s19.iterrows():
        if r.src == "st18":
            st = list(d18[d18.model_key == k].g1) + list(d19[(d19.model_key == k) & (d19.why == "new")].g1)
        else:
            st = list(d19[(d19.model_key == k) & d19.why.isin(["old", "new"])].g1)
        if len(st) != 7:
            continue
        K = int(r.K)
        mats = [np.array([float(g[str(c)] if str(c) in g else g[c]) for c in range(K)]) for g in st]
        out[k] = (r.dataset, K, r.group, r.src, mats, float(r.M19), r.get("half"))
    return out


def p9():
    from qcbobs import viz  # noqa: F401
    import matplotlib.pyplot as plt
    A22 = _mod("a22", ROOT / "experiments/ST22_robustness_ablation/analyze.py")
    coh = {r["model_key"]: r for r in json.loads((ROOT / "experiments/ST22_robustness_ablation/cohort.json").read_text())}
    d = pd.DataFrame(R.rows(RUN22))
    b2 = d[(d.part == "g1") & (d.variant == "base2")]
    recs = []
    for k, h in b2.groupby("model_key"):
        mats = [np.array([float(x[str(c)] if str(c) in x else x[c]) for c in range(len(x))]) for x in h.g1]
        c = coh[k]
        recs.append(_p9_rec(k, c["dataset"], len(mats[0]), c["group"], c["src"], mats, c.get("half")))
    P = pd.DataFrame(recs).set_index("model_key")
    L = [f"# ST24 P9: order-statistic score M_p (task 16)", "", f"Primary: ST22 `{RUN22}` base2 rows, {len(P)} models (abl + seed).", ""]
    L += _p9_tables(P, A22)
    sec = all_g1_st19()
    S = pd.DataFrame([_p9_rec(k, *v[:4], v[4], v[6]) for k, v in sec.items()]).set_index("model_key")
    S = S[~S.index.str.contains("Finetune-ImageNet")]
    L += ["", f"## Secondary: ST19 rows (M19's 7 states), {len(S)} models incl. TinyImageNet; ImageNet-finetuned excluded", ""]
    L += _p9_tables(S, A22, halves=False)
    (HERE / "p9_tables.md").write_text("\n".join(L) + "\n")
    P.to_csv(HERE / "p9_scores.csv")
    print("\n".join(L))
    fig, ax = plt.subplots(1, 3, figsize=(11, 3.4))
    nm = S[S.group != "QCB"]
    order = [ds for ds in ("CIFAR-10", "GTSRB", "CIFAR-100", "TinyImageNet") if ds in set(nm.dataset)]
    for a, col, lab in ((ax[0], "M", "M (v2.5)"), (ax[1], "lp_gamma", "−log10 M_p (gamma, Bonferroni)"),
                        (ax[2], "lp_emp", "−log10 M_p (pooled empirical)")):
        data = [nm[nm.dataset == ds][col].values for ds in order]
        bp = a.boxplot(data, widths=.6, patch_artist=True, showfliers=True, medianprops={"color": "#191919"})
        for b in bp["boxes"]:
            b.set_facecolor("#257de0")
            b.set_alpha(.6)
        a.set_xticks(range(1, len(order) + 1), [f"{ds}\nK={int(nm[nm.dataset == ds].K.iloc[0])}" for ds in order], fontsize=8)
        a.set_title(f"normals: {lab}")
    fig.tight_layout()
    fig.savefig(HERE / "p9_normals_by_K.png")
    print("wrote p9_normals_by_K.png")


def _p9_rec(k, ds, K, group, src, mats, half):
    pg = [gamma_pv(m) for m in mats]
    pe = emp_pv(mats)
    mn_g, mn_e = min(pg), min(pe)
    return {"model_key": k, "dataset": ds, "K": K, "group": group, "src": src, "half": half,
            "M": max(cnull(m) for m in mats),
            "p_gamma_bonf": min(1.0, 7 * mn_g), "p_gamma_sidak": 1 - (1 - mn_g) ** 7,
            "p_emp_bonf": min(1.0, 7 * mn_e),
            "lp_gamma": -np.log10(max(min(1.0, 7 * mn_g), 1e-300)), "lp_emp": -np.log10(max(min(1.0, 7 * mn_e), 1e-300))}


def _p9_tables(P, A22, halves=True):
    L = []
    q, nm = P[P.group == "QCB"], P[P.group != "QCB"]
    L += ["| score | AUROC pooled | " + " | ".join(sorted(set(P.dataset))) + " | normal median by dataset | spread ÷ pooled normal IQR |",
          "|---|---|" + "---|" * len(set(P.dataset)) + "---|---|"]
    for col, lab in (("M", "M (v2.5)"), ("lp_gamma", "M_p gamma (−log10, Bonferroni)"), ("lp_emp", "M_p pooled empirical (−log10)")):
        au = A22.auroc(q[col], nm[col])
        per = [A22.auroc(q[q.dataset == ds][col], nm[nm.dataset == ds][col]) if (q.dataset == ds).any() and (nm.dataset == ds).any()
               else np.nan for ds in sorted(set(P.dataset))]
        meds = nm.groupby("dataset")[col].median()
        iqr = nm[col].quantile(.75) - nm[col].quantile(.25)
        L.append(f"| {lab} | {au:.3f} | " + " | ".join(f"{x:.3f}" for x in per) + " | "
                 + ", ".join(f"{ds} {v:.3f}" for ds, v in meds.items()) + f" | {(meds.max() - meds.min()) / iqr:.2f} |")
    L += ["", "Normal alarm rate at the theoretical θ = .05 (no reference models):", ""]
    for col, lab in (("p_gamma_bonf", "gamma, Bonferroni"), ("p_gamma_sidak", "gamma, Šidák"), ("p_emp_bonf", "pooled empirical, Bonferroni")):
        L.append(f"- {lab}: normals {(nm[col] < .05).mean():.2f} ({int((nm[col] < .05).sum())}/{len(nm)}), by dataset "
                 + ", ".join(f"{ds} {int((g[col] < .05).sum())}/{len(g)}" for ds, g in nm.groupby("dataset"))
                 + f"; QCB detected {(q[col] < .05).mean():.2f} ({int((q[col] < .05).sum())}/{len(q)})")
    if halves:
        cal, ev = nm[nm.half == "cal"], nm[nm.half == "eval"]
        L += ["", "Calibrated threshold (5th percentile of calibration-half normals' p = 95th of −log10):", ""]
        for col, lab in (("M", "M"), ("lp_gamma", "M_p gamma"), ("lp_emp", "M_p empirical")):
            t = float(np.percentile(cal[col], 95))
            qp, qn = q[q.src == "st18"], q[q.src == "st17"]
            L.append(f"- {lab}: threshold {t:.3f}; patch QCB {(qp[col] > t).mean():.2f} ({int((qp[col] > t).sum())}/{len(qp)}), "
                     f"non-patch {(qn[col] > t).mean():.2f} ({int((qn[col] > t).sum())}/{len(qn)}), eval-half alarms "
                     f"{int((ev[col] > t).sum())}/{len(ev)}")
    return L


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in (("p2", p2), ("p4", p4), ("p5", p5), ("p9", p9)):
        if what in (name, "all"):
            fn()
