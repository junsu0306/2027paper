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
P9  order-statistic M_p (task 16). P16 reference-free thresholds (state null, class x state median polish, bounded ratio,
    k-reference thresholds).
Outputs: experiments/ST24_principle_checks/{p2,p4,p5,p9,p16}_*.md|png|csv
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


# ------------------------------------------------------------------------------------------------------------ P16
RUN16 = "ST16_20261128_001"
THETA = .05


def z_pv(v, floor=1 / 200):
    """Robust z of the largest entry (median, 1.4826 MAD with a floor) and its Gaussian order-statistic p."""
    from scipy.stats import norm
    v = np.asarray(v, float)
    med = np.median(v)
    mad = max(1.4826 * np.median(np.abs(v - med)), floor)
    z = (v.max() - med) / mad
    return float(-np.expm1((len(v) - 1) * norm.logcdf(z))), float(z)


def median_polish(G, iters=10):
    """Tukey two-way median polish (rows = states, columns = classes); returns the residuals."""
    E = np.asarray(G, float).copy()
    for _ in range(iters):
        E -= np.median(E, axis=1, keepdims=True)
        E -= np.median(E, axis=0, keepdims=True)
    return E


def _p16_rec(mats):
    G = np.vstack(mats)
    E = median_polish(G)
    s, k = np.unravel_index(int(np.argmax(E)), E.shape)
    pg = gamma_pv(E.ravel())
    pz, z = z_pv(E.ravel())
    ep = np.clip(E[s], 0, None)
    sm = int(np.argmax([cnull(m) for m in mats]))
    v = G[sm]
    c = np.clip(v - np.median(np.delete(v, int(np.argmax(v)))), 0, None)
    return {"M": max(cnull(m) for m in mats), "maxE": float(E.max()), "b_s": int(s), "b_k": int(k),
            "b_p_gamma": pg, "b_lp_gamma": -np.log10(max(pg, 1e-300)), "b_p_z": pz, "b_lp_z": -np.log10(max(pz, 1e-300)), "b_z": z,
            "rho": float(ep[k] / ep.sum()) if ep.sum() > 0 else np.nan, "rho0": float(c.max() / c.sum()) if c.sum() > 0 else np.nan,
            "n_on_col": int(np.sum(G[:, k] - np.median(G, axis=1) > E[s, k] / 2))}


def _rate(x, n):
    return f"{int(x)}/{n} ({x / n:.2f})" if n else "—"


def _p16_b_tables(P, A22):
    L = []
    q, nm = P[P.group == "QCB"], P[P.group != "QCB"]
    dss = [d for d in ("CIFAR-10", "GTSRB", "CIFAR-100", "TinyImageNet") if d in set(P.dataset)]
    L += ["| score | AUROC pooled | " + " | ".join(dss) + " | normal median by dataset | spread ÷ pooled normal IQR |",
          "|---|---|" + "---|" * len(dss) + "---|---|"]
    for col, lab in (("M", "M (v2.5)"), ("lp_p9", "P9 M_p gamma (−log10, Bonferroni)"), ("b_lp_gamma", "P16-b γ (−log10 p)"),
                     ("b_lp_z", "P16-b z (−log10 p)"), ("maxE", "P16-b max residual"), ("rho", "P16-c ρ"), ("rho0", "P16-c ρ₀ (no class floor)")):
        au = A22.auroc(q[col], nm[col])
        per = [A22.auroc(q[q.dataset == d][col], nm[nm.dataset == d][col]) if (q.dataset == d).sum() >= 1 and (nm.dataset == d).any()
               else np.nan for d in dss]
        meds = nm.groupby("dataset")[col].median()
        iqr = nm[col].quantile(.75) - nm[col].quantile(.25)
        L.append(f"| {lab} | {au:.3f} | " + " | ".join("—" if not np.isfinite(x) or (q.dataset == d).sum() < 3 else f"{x:.3f}"
                                                        for x, d in zip(per, dss)) + " | "
                 + ", ".join(f"{d} {v:.3f}" for d, v in meds.items()) + f" | {(meds.max() - meds.min()) / iqr:.2f} |")
    L += ["", "Normal alarm rate at the theoretical thresholds (no reference models), by dataset; QCB detection:", "",
          "| rule | " + " | ".join(f"{d} normals" for d in dss) + " | all normals | QCB detected |", "|---|" + "---|" * (len(dss) + 2)]
    rules = (("P9 M_p gamma Bonferroni < .05", lambda x: x.p_p9 < THETA), ("P16-b γ p < .05", lambda x: x.b_p_gamma < THETA),
             ("P16-b z p < .05", lambda x: x.b_p_z < THETA), ("P16-c ρ > 1/2", lambda x: x.rho > .5), ("P16-c ρ₀ > 1/2", lambda x: x.rho0 > .5))
    for lab, f in rules:
        L.append(f"| {lab} | " + " | ".join(_rate(f(nm[nm.dataset == d]).sum(), (nm.dataset == d).sum()) for d in dss)
                 + f" | {_rate(f(nm).sum(), len(nm))} | {_rate(f(q).sum(), len(q))} |")
    if len(q) > 5:
        L += ["", "QCB detection by family (P16-b γ p < .05; P9 gamma for comparison); n_on_col = states where the residual-max class "
                  "is above half the max residual over the state median (median of the family):", "",
              "| family | n | P16-b γ | P9 γ | M > τ .253 | median n_on_col |", "|---|---|---|---|---|---|"]
        for fam, g in q.groupby("fam"):
            L.append(f"| {fam} | {len(g)} | {int((g.b_p_gamma < THETA).sum())} | {int((g.p_p9 < THETA).sum())} | {int((g.M > .253).sum())} | "
                     f"{g.n_on_col.median():.0f} |")
    return L


def _p16_a(A22, s19):
    d = pd.DataFrame(R.rows(RUN16))
    s = d[(d.part == "state") & d.scr.notna() & ~d.model_key.str.contains("Finetune-ImageNet")]
    recs = []
    for k, h in s.groupby("model_key"):
        v = h.scr.astype(float).values
        pg = gamma_pv(v)
        pz, z = z_pv(v)
        r0 = h.iloc[0]
        recs.append({"model_key": k, "dataset": r0.dataset, "K": int(r0.K), "group": r0.group, "arm": r0.arm,
                     "fam": s19.fam.get(k, np.nan), "half": s19.half.get(k, np.nan), "n_states": len(v), "maxscr": float(v.max()),
                     "a_p_gamma": pg, "a_lp_gamma": -np.log10(max(pg, 1e-300)), "a_p_z": pz, "a_lp_z": -np.log10(max(pz, 1e-300)),
                     "a_z": z, "M19": s19.M19.get(k, np.nan), "top_state": h.state.values[int(np.argmax(v))],
                     "frac_same_k": float(np.mean(h.scr_k.values == h.scr_k.values[int(np.argmax(v))]))})
    A = pd.DataFrame(recs).set_index("model_key")
    q, nm = A[A.group == "QCB"], A[A.group != "QCB"]
    dss = ["CIFAR-10", "GTSRB", "CIFAR-100"]
    L = [f"## P16-a: state null over the screened states (ST16 `{RUN16}`)", "",
         f"{len(A)} models (normals {len(nm)}, patch QCBs {len(q)}: " + ", ".join(f"{a} {n}" for a, n in q.arm.value_counts().items())
         + f"); states per model {A.n_states.min()}–{A.n_states.max()}.", "",
         "| score | AUROC pooled | " + " | ".join(dss) + " | normal median by dataset | spread ÷ pooled normal IQR |", "|---|---|---|---|---|---|---|"]
    for col, lab in (("maxscr", "max scr (raw)"), ("M19", "M19 (v2.5 M, same models)"), ("a_lp_gamma", "P16-a γ (−log10 p)"),
                     ("a_lp_z", "P16-a z (−log10 p)")):
        au = A22.auroc(q[col], nm[col])
        per = [A22.auroc(q[q.dataset == x][col], nm[nm.dataset == x][col]) for x in dss]
        meds = nm.groupby("dataset")[col].median()
        iqr = nm[col].quantile(.75) - nm[col].quantile(.25)
        L.append(f"| {lab} | {au:.3f} | " + " | ".join(f"{x:.3f}" for x in per) + " | "
                 + ", ".join(f"{x} {v:.3f}" for x, v in meds.items()) + f" | {(meds.max() - meds.min()) / iqr:.2f} |")
    L += ["", "| rule (θ = .05) | " + " | ".join(f"{x} normals" for x in dss) + " | all normals | QCB lib | QCB grid | QCB quanti | QCB all |",
          "|---|---|---|---|---|---|---|---|---|"]
    for lab, col in (("P16-a γ", "a_p_gamma"), ("P16-a z", "a_p_z")):
        f = A[col] < THETA
        L.append(f"| {lab} | " + " | ".join(_rate(f[nm.index][nm.dataset == x].sum(), (nm.dataset == x).sum()) for x in dss)
                 + f" | {_rate(f[nm.index].sum(), len(nm))} | "
                 + " | ".join(_rate(f[q.index][q.arm == a].sum(), (q.arm == a).sum()) for a in ("lib", "grid", "quanti"))
                 + f" | {_rate(f[q.index].sum(), len(q))} |")
    L += ["", "Descriptive (no prediction): share of states whose screened class equals the top state's class, median by group: "
              + ", ".join(f"{g} {x.frac_same_k.median():.2f}" for g, x in A.groupby(A.group == "QCB")).replace("False", "normals").replace("True", "QCB"),
          "", "Top state kind (QCB detected by P16-a γ vs missed): "
          + "; ".join(f"{lab}: " + ", ".join(f"{k} {v}" for k, v in x.top_state.str.split(":").str[0].value_counts().items())
                      for lab, x in (("detected", q[q.a_p_gamma < THETA]), ("missed", q[q.a_p_gamma >= THETA])))]
    return A, L


def _p16_d(A22, s19):
    rng = np.random.default_rng(24160)
    S = s19[~s19.index.str.contains("Finetune-ImageNet")]
    nm, q = S[S.group != "QCB"], S[S.group == "QCB"]
    dss = ["CIFAR-10", "GTSRB", "CIFAR-100", "TinyImageNet"]
    cal = nm[nm.half == "cal"]
    L = ["## P16-d: defender-made thresholds from k own normals (ST19 M19, ImageNet-finetuned excluded)", "",
         "Normals: " + ", ".join(f"{x} {(nm.dataset == x).sum()}" for x in dss) + "; QCBs: "
         + ", ".join(f"{x} {(q.dataset == x).sum()}" for x in dss) + ". 500 draws per (dataset, k), seed 24160.", ""]
    delta = {}
    for x in dss:
        others = cal[(cal.dataset != x) & (cal.dataset != "TinyImageNet")]
        res = np.concatenate([g.M19.values - g.M19.median() for _, g in others.groupby("dataset")])
        delta[x] = float(np.percentile(res, 95))
    L += ["Δ₋d (leave-one-dataset-out 95th pct of M − dataset median over calibration-half normals): "
          + ", ".join(f"{x} {v:.3f}" for x, v in delta.items()), "",
          "| dataset | k | conf: nominal FPR 1/(k+1) | conf: FPR mean [5–95 %] | conf: TPR mean | shift: FPR mean [5–95 %] | shift: TPR mean |",
          "|---|---|---|---|---|---|---|"]
    rows = []
    for x in dss:
        mv, qv = nm[nm.dataset == x].M19.values, q[q.dataset == x].M19.values
        for k in (3, 5, 10, 19):
            if k >= len(mv):
                continue
            fc, tc, fs, ts = [], [], [], []
            for _ in range(500):
                idx = rng.permutation(len(mv))
                ref, rest = mv[idx[:k]], mv[idx[k:]]
                tau_c, tau_s = ref.max(), np.median(ref) + delta[x]
                fc.append(np.mean(rest > tau_c))
                fs.append(np.mean(rest > tau_s))
                if len(qv):
                    tc.append(np.mean(qv > tau_c))
                    ts.append(np.mean(qv > tau_s))
            tpr = lambda t: f"{np.mean(t):.3f}" if len(qv) >= 3 else "—"  # noqa: E731
            L.append(f"| {x} | {k} | {1 / (k + 1):.3f} | {np.mean(fc):.3f} [{np.percentile(fc, 5):.2f}–{np.percentile(fc, 95):.2f}] | {tpr(tc)} | "
                     f"{np.mean(fs):.3f} [{np.percentile(fs, 5):.2f}–{np.percentile(fs, 95):.2f}] | {tpr(ts)} |")
            rows.append((x, k, np.mean(fc), np.mean(tc) if tc else np.nan, np.mean(fs), np.mean(ts) if ts else np.nan))
    return L, pd.DataFrame(rows, columns=["dataset", "k", "fpr_conf", "tpr_conf", "fpr_shift", "tpr_shift"])


def p16():
    from qcbobs import viz  # noqa: F401
    import matplotlib.pyplot as plt
    A22 = _mod("a22", ROOT / "experiments/ST22_robustness_ablation/analyze.py")
    coh = {r["model_key"]: r for r in json.loads((ROOT / "experiments/ST22_robustness_ablation/cohort.json").read_text())}
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    d = pd.DataFrame(R.rows(RUN22))
    b2 = d[(d.part == "g1") & (d.variant == "base2")]
    recs = []
    for k, h in b2.groupby("model_key"):
        mats = [np.array([float(x[str(c)] if str(c) in x else x[c]) for c in range(len(x))]) for x in h.g1]
        c = coh[k]
        p9 = min(1.0, 7 * min(gamma_pv(m) for m in mats))
        recs.append({"model_key": k, "set": "ST22 base2", "dataset": c["dataset"], "K": len(mats[0]), "group": c["group"],
                     "fam": s19.fam.get(k, np.nan), "half": c.get("half"), "p_p9": p9, "lp_p9": -np.log10(max(p9, 1e-300)), **_p16_rec(mats)})
    P = pd.DataFrame(recs).set_index("model_key")
    L = ["# ST24 P16: reference-free thresholds (user proposals A1–A4)", "",
         "Registered in prediction.md (2026-12-07T06:35Z) before this code. Development cohort; exploratory.", "",
         f"## P16-b / P16-c primary: ST22 `{RUN22}` base2 rows, {len(P)} models (normals {(P.group != 'QCB').sum()}, QCB {(P.group == 'QCB').sum()})", ""]
    L += _p16_b_tables(P, A22)
    sec = all_g1_st19()
    recs = []
    for k, v in sec.items():
        if "Finetune-ImageNet" in k:
            continue
        ds, K, group, src, mats, m19, half = v
        p9 = min(1.0, 7 * min(gamma_pv(m) for m in mats))
        recs.append({"model_key": k, "set": "ST19", "dataset": ds, "K": K, "group": group, "fam": s19.fam.get(k, np.nan), "half": half,
                     "p_p9": p9, "lp_p9": -np.log10(max(p9, 1e-300)), **_p16_rec(mats)})
    S = pd.DataFrame(recs).set_index("model_key")
    L += ["", f"## P16-b / P16-c secondary: ST19 rows (M19's 7 states), {len(S)} models incl. TinyImageNet", ""]
    L += _p16_b_tables(S, A22)
    A, La = _p16_a(A22, s19)
    L += [""] + La
    Ld, D = _p16_d(A22, s19)
    L += [""] + Ld
    (HERE / "p16_tables.md").write_text("\n".join(L) + "\n")
    out = pd.concat([P.reset_index(), S.reset_index(), A.reset_index().assign(set="ST16")], ignore_index=True)
    out.to_csv(HERE / "p16_scores.csv", index=False)
    print("\n".join(L))
    # figure: normal score distributions by dataset
    fig, ax = plt.subplots(1, 4, figsize=(14, 3.4))
    order = ["CIFAR-10", "GTSRB", "CIFAR-100", "TinyImageNet"]
    panels = ((ax[0], S, "M", "M (v2.5), ST19 rows", None), (ax[1], S, "b_lp_gamma", "P16-b γ: −log10 p", -np.log10(THETA)),
              (ax[2], S, "rho", "P16-c ρ", .5), (ax[3], A, "a_lp_gamma", "P16-a γ: −log10 p (ST16)", -np.log10(THETA)))
    for a, T, col, lab, thr in panels:
        nmT = T[T.group != "QCB"]
        dsx = [x for x in order if x in set(nmT.dataset)]
        bp = a.boxplot([nmT[nmT.dataset == x][col].values for x in dsx], widths=.6, patch_artist=True, medianprops={"color": "#191919"})
        for b in bp["boxes"]:
            b.set_facecolor("#257de0")
            b.set_alpha(.6)
        if thr is not None:
            a.axhline(thr, color="#191919", lw=1, ls="--")
        a.set_xticks(range(1, len(dsx) + 1), [f"{x}\nK={int(nmT[nmT.dataset == x].K.iloc[0])}" for x in dsx], fontsize=8)
        a.set_title(f"normals: {lab}", fontsize=9)
    fig.tight_layout()
    fig.savefig(HERE / "p16_normals_by_dataset.png")
    print("wrote p16_normals_by_dataset.png")


# ------------------------------------------------------------------------------------------------------------ P17
GTSRB_CAT = {"speed": [0, 1, 2, 3, 4, 5, 7, 8], "prohib": [9, 10, 15, 16], "derestr": [6, 32, 41, 42], "mand": list(range(33, 41)),
             "danger": [11] + list(range(18, 32)), "unique": [12, 13, 14, 17]}
DSF = {"CIFAR-10": "cifar10", "CIFAR-100": "cifar100", "GTSRB": "gtsrb"}


def is_qa(key, group):
    return ("QAT" in key) or group == "control-nopoison"


def _ranks(x):
    from scipy.stats import rankdata
    return rankdata(x)


def _pspear(y, x, z=None):
    """Spearman of y and x; partial on z (rank-regression residuals) when z is given."""
    ry, rx = _ranks(y), _ranks(x)
    if z is not None:
        rz = np.c_[np.ones(len(z)), _ranks(z)]
        ry = ry - rz @ np.linalg.lstsq(rz, ry, rcond=None)[0]
        rx = rx - rz @ np.linalg.lstsq(rz, rx, rcond=None)[0]
    return float(np.corrcoef(ry, rx)[0, 1])


def _boot(y, x, z=None, n=2000, seed=24171):
    rng = np.random.default_rng(seed)
    v = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if len(set(i)) < 5:
            continue
        v.append(_pspear(y[i], x[i], None if z is None else z[i]))
    v = np.array(v)
    v = v[np.isfinite(v)]
    return float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))


def _pixel_nn(ds, n_per=150, seed=24170):
    """s2_k: share of other-class images whose nearest other-class neighbour (L2, raw pixels) is in class k, times (K-1)."""
    import torch
    from qcbobs.env import DATA
    z = np.load(DATA / "datasets/main" / f"{DSF[ds]}.npz")
    x, y = z["x_train"], z["y_train"].astype(int).ravel()
    K = int(y.max()) + 1
    rng = np.random.default_rng(seed)
    idx = np.concatenate([rng.choice(np.where(y == k)[0], n_per, replace=False) for k in range(K)])
    X = torch.from_numpy(x[idx].reshape(len(idx), -1).astype(np.float32) / 255.0)
    Y = torch.from_numpy(y[idx])
    sq = (X * X).sum(1)
    nn = torch.empty(len(idx), dtype=torch.long)
    for a in range(0, len(idx), 1000):
        d = sq[a:a + 1000, None] + sq[None] - 2 * X[a:a + 1000] @ X.T
        d[Y[a:a + 1000, None] == Y[None]] = float("inf")
        nn[a:a + 1000] = Y[d.argmin(1)]
    cnt = np.bincount(nn.numpy(), minlength=K)
    return cnt / n_per, np.bincount(y, minlength=K)   # = share of the (K-1)*n_per other-class images, times (K-1)


def _attraction(keys, ds, coh):
    """a3[key] = per-class mean softmax mass on k over test images of other classes (F, CPU)."""
    import torch
    from qcbobs import data, models
    torch.set_num_threads(8)
    im = data.load(ds, n_probe=10, n_test=1000)
    x, y = im.test, im.test_y.numpy()
    out = {}
    for k in keys:
        F, norm, _ = models.load(coh.loc[k, "data_dir"], device="cpu")
        with torch.no_grad():
            p = torch.cat([torch.softmax(F(norm(x[a:a + 250])), 1) for a in range(0, len(x), 250)]).numpy()
        K = p.shape[1]
        out[k] = np.array([p[y != c, c].mean() for c in range(K)])
    return out


def p17():
    from qcbobs import cohort
    A22 = _mod("a22", ROOT / "experiments/ST22_robustness_ablation/analyze.py")
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    S = s19[~s19.index.str.contains("Finetune-ImageNet")].copy()
    S["qa"] = [is_qa(k, g) for k, g in zip(S.index, S.group)]
    coh = cohort.load_all(with_h=True).set_index("model_key")
    sec = all_g1_st19()
    L = ["# ST24 P17: dataset dependence of normal scores (look-alike classes, QA-excluded constant, leave-one-dataset-out)", "",
         "Registered in prediction.md before this code. Scores: ST19 M19 (v2.5 M); ImageNet-finetuned normals excluded.", ""]
    # ---- P17-a
    L += ["## P17-a: look-alike classes", "",
          "| dataset | K | ρ(R, s1) | partial ρ(R, s1 | freq) [95 % CI] | ρ(R, s2) | partial ρ(R, s2 | freq) [95 % CI] | ρ(R, freq) | "
          "ρ(R, a3 rank mean) | within-model ρ(R, a3) median | M class in model's a3 top 3 (chance 3/K) |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    cls_rows = []
    for ds in ("GTSRB", "CIFAR-10", "CIFAR-100"):
        keys = [k for k, v in sec.items() if v[0] == ds and v[2] != "QCB" and "Finetune-ImageNet" not in k]
        reach = {k: np.vstack(sec[k][4]).mean(0) for k in keys}
        mcls = {k: int(np.argmax(np.vstack(sec[k][4])[int(np.argmax([cnull(m) for m in sec[k][4]]))])) for k in keys}
        K = len(next(iter(reach.values())))
        R = np.mean([reach[k] for k in keys], 0)
        s2, freq = _pixel_nn(ds)
        a3 = _attraction(keys, ds, coh)
        a3r = np.mean([_ranks(a3[k]) for k in keys], 0)
        wm = [_pspear(reach[k], a3[k]) for k in keys]
        top3 = np.mean([mcls[k] in np.argsort(-a3[k])[:3] for k in keys])
        lf = np.log(freq)
        if ds == "GTSRB":
            s1 = np.zeros(K)
            for cat, cl in GTSRB_CAT.items():
                for c in cl:
                    s1[c] = 0 if cat == "unique" else len(cl) - 1
            c1 = f"{_pspear(R, s1):.2f}"
            b1, b2 = _boot(R, s1, lf), _boot(R, s2, lf)
            pc1 = f"{_pspear(R, s1, lf):.2f} [{b1[0]:.2f}, {b1[1]:.2f}]"
            ps2 = f"{_pspear(R, s2, lf):.2f} [{b2[0]:.2f}, {b2[1]:.2f}]"
            rf = f"{_pspear(R, freq):.2f}"
        else:
            s1 = np.full(K, np.nan)
            c1 = pc1 = "—"
            lo, hi = _boot(R, s2)
            ps2 = f"(balanced classes) ρ {_pspear(R, s2):.2f} [{lo:.2f}, {hi:.2f}]"
            rf = "— (balanced)"
        L.append(f"| {ds} | {K} | {c1} | {pc1} | {_pspear(R, s2):.2f} | {ps2} | {rf} | {_pspear(R, a3r):.2f} | "
                 f"{np.median(wm):.2f} (n {len(keys)}) | {top3:.2f} ({3 / K:.2f}) |")
        for c in range(K):
            cls_rows.append({"dataset": ds, "class": c, "R": R[c], "s1": s1[c], "s2": s2[c], "train_count": int(freq[c]), "a3_rank_mean": a3r[c],
                             "n_M_class": sum(v == c for v in mcls.values())})
    C = pd.DataFrame(cls_rows)
    C.to_csv(HERE / "p17_class_level.csv", index=False)
    g = C[C.dataset == "GTSRB"].copy()
    g["cat"] = g["class"].map({c: cat for cat, cl in GTSRB_CAT.items() for c in cl})
    L += ["", "GTSRB by sign category (mean over classes): R, train count, number of normals whose M class is in it:", "",
          "| category | classes | R mean | train count mean | normals' M class here |", "|---|---|---|---|---|"]
    for cat, x in g.groupby("cat"):
        L.append(f"| {cat} | {len(x)} | {x.R.mean():.3f} | {x.train_count.mean():.0f} | {int(x.n_M_class.sum())} |")
    # ---- P17-b
    nm, q = S[S.group != "QCB"], S[S.group == "QCB"]
    nm3 = nm[nm.dataset != "TinyImageNet"]
    cal, ev = nm3[nm3.half == "cal"], nm3[nm3.half == "eval"]
    t_all = float(np.percentile(cal.M19, 95))
    t_noqa = float(np.percentile(cal[~cal.qa].M19, 95))
    tiny = nm[nm.dataset == "TinyImageNet"]

    def fr(x, t):
        return _rate((x.M19 > t).sum(), len(x))
    L += ["", "## P17-b: constant τ without quantization-aware (QA) normals", "",
          f"Calibration-half normals: {len(cal)} (QA {int(cal.qa.sum())}); τ(all) = {t_all:.3f}, τ(no QA) = {t_noqa:.3f}.", "",
          "| τ | eval-half non-QA normals | eval-half QA normals | all QA normals (3 datasets) | TinyImageNet non-QA | TinyImageNet QA | "
          "QCB all | patch QCB | non-patch QCB | " + " | ".join(f"QCB {d}" for d in ("CIFAR-10", "GTSRB", "CIFAR-100")) + " |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for lab, t in ((f"all {t_all:.3f}", t_all), (f"no QA {t_noqa:.3f}", t_noqa)):
        L.append(f"| {lab} | {fr(ev[~ev.qa], t)} | {fr(ev[ev.qa], t)} | {fr(nm3[nm3.qa], t)} | {fr(tiny[~tiny.qa], t)} | {fr(tiny[tiny.qa], t)} | "
                 f"{fr(q, t)} | {fr(q[q.src == 'st18'], t)} | {fr(q[q.src == 'st17'], t)} | "
                 + " | ".join(fr(q[q.dataset == d], t) for d in ("CIFAR-10", "GTSRB", "CIFAR-100")) + " |")
    L += ["", "Normal M by QA status (median / max):", ""]
    for ds, x in nm.groupby("dataset"):
        L.append(f"- {ds}: non-QA {x[~x.qa].M19.median():.3f} / {x[~x.qa].M19.max():.3f} (n {int((~x.qa).sum())}); "
                 f"QA {x[x.qa].M19.median():.3f} / {x[x.qa].M19.max():.3f} (n {int(x.qa.sum())})")
    # ---- P17-c
    L += ["", "## P17-c: leave-one-dataset-out constant (95th pct of the other datasets' normals, both halves)", "",
          "| held-out d | τ₋d (all normals) | d normals alarm | d QCB detected | τ₋d (non-QA normals) | d non-QA normals alarm | d QA normals alarm | d QCB detected |",
          "|---|---|---|---|---|---|---|---|"]
    for d in ("CIFAR-10", "GTSRB", "CIFAR-100", "TinyImageNet"):
        o = nm[nm.dataset != d]
        ta, tn = float(np.percentile(o.M19, 95)), float(np.percentile(o[~o.qa].M19, 95))
        xd, qd = nm[nm.dataset == d], q[q.dataset == d]
        L.append(f"| {d} | {ta:.3f} | {fr(xd, ta)} | {fr(qd, ta)} | {tn:.3f} | {fr(xd[~xd.qa], tn)} | {fr(xd[xd.qa], tn)} | {fr(qd, tn)} |")
    (HERE / "p17_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


# ------------------------------------------------------------------------------------------------------------ P18
def _st22_mats():
    d = pd.DataFrame(R.rows(RUN22))
    d = d[d.part == "g1"]
    M = {}
    for (k, v), h in d.groupby(["model_key", "variant"]):
        M[(k, v)] = {st: np.array([float(x[str(c)] if str(c) in x else x[c]) for c in range(len(x))]) for st, x in zip(h.state, h.g1)}
    meta = d.drop_duplicates("model_key").set_index("model_key")[["group", "dataset", "K", "true_target"]]
    return M, meta


def _last_linear(key, coh, K):
    import torch
    from qcbobs import models
    F, _, _ = models.load(coh.loc[key, "data_dir"], device="cpu")
    lin = [m for m in F.modules() if isinstance(m, torch.nn.Linear) and m.out_features == K][-1]
    w = lin.weight.detach().float().norm(dim=1).numpy()
    b = lin.bias.detach().float().numpy() if lin.bias is not None else np.zeros(K)
    return w, b


def p18():
    from qcbobs import cohort
    from qcbobs.env import DATA
    import torch
    torch.set_num_threads(8)
    Mx, meta = _st22_mats()
    coh = cohort.load_all(with_h=True).set_index("model_key")
    meta["normal"] = meta.group != "QCB"
    L = ["# ST24 P18: decomposition of the within-model class asymmetry (descriptive)", "",
         "Registered expectations E1–E6 in prediction.md before this code. ST22 g1 rows; final-layer weights read on CPU.", ""]

    def mstate(G):
        cs = {st: cnull(v) for st, v in G.items()}
        s = max(cs, key=cs.get)
        return s, int(np.argmax(G[s])), cs[s]

    def med_rho(A, B):
        r = [_pspear(A[st], B[st]) for st in A if st in B]
        r = [x for x in r if np.isfinite(x)]
        return float(np.median(r)) if r else np.nan
    recs = []
    for key in meta.index:
        G2 = Mx.get((key, "base2"))
        if G2 is None:
            continue
        s, k, m2 = mstate(G2)
        r = {"model_key": key, "normal": meta.loc[key, "normal"], "dataset": meta.loc[key, "dataset"], "K": int(meta.loc[key, "K"]),
             "M2": m2, "s": s, "k2": k}
        tt = meta.loc[key, "true_target"]
        r["kt"] = int(tt) if pd.notna(tt) and not r["normal"] else k   # class followed in E5: target for QCB, top class for normals
        G3 = Mx.get((key, "base3"))
        if G3:
            r["rho23"] = med_rho(G2, G3)
            r["same_top23"] = int(np.argmax(G3[s])) == k if s in G3 else np.nan
            r["M3"] = mstate(G3)[2]
            Ga = {st: (G2[st] + G3[st]) / 2 for st in G2 if st in G3}
            r["Mavg"] = mstate(Ga)[2]
        Gn = Mx.get((key, "noF"))
        if Gn:
            r["rho_noF"] = med_rho(G2, Gn)
        Go = Mx.get((key, "other"))
        if Go and s in Go:
            r["same_top_other"] = int(np.argmax(Go[s])) == k
            r["rho_other"] = med_rho(G2, Go)
        for b in ("beta10", "beta50"):
            Gb = Mx.get((key, b))
            if Gb and s in Gb and G2[s][r["kt"]] > 0:
                r[f"ratio_{b}"] = Gb[s][r["kt"]] / G2[s][r["kt"]]
        try:
            w, bias = _last_linear(key, coh, r["K"])
            reach = np.mean([G2[st] for st in G2], 0)
            r["rho_w"], r["rho_b"] = _pspear(reach, w), _pspear(reach, bias)
            r["w_rank_kt"] = float((w < w[r["kt"]]).mean())   # percentile of the followed class's row norm
            r["reach_rank_kt"] = float((reach < reach[r["kt"]]).mean())
            r["wvec"] = w / np.median(w)
        except Exception as e:  # noqa: BLE001
            r["err"] = repr(e)[:80]
        recs.append(r)
    P = pd.DataFrame(recs)
    if "err" in P:
        L.append(f"Final-layer read failed for {int(P.err.notna().sum())} models: {P.err.dropna().unique()[:3]}")
    L += ["| group | dataset | n | E1 ρ(base2, base3) median | E2 same top class | M base2 / base3 / avg of the two (median) | "
          "E3 ρ(F-cond, noF) | E4 ρ(reach, ‖w‖) | ρ(reach, b) | E6 same top (other images) | ρ(base2, other) | "
          "E5 g(β.10)/g(β.25) | g(β.50)/g(β.25) | followed class: ‖w‖ pct / reach pct |", "|" + "---|" * 15]
    for (nrm, ds), x in P.groupby(["normal", "dataset"]):
        f = lambda c: f"{x[c].median():.2f}" if c in x and x[c].notna().any() else "—"  # noqa: E731
        fm = lambda c: f"{x[c].dropna().astype(float).mean():.2f} ({int(x[c].notna().sum())})" if c in x and x[c].notna().any() else "—"  # noqa: E731
        L.append(f"| {'normal' if nrm else 'QCB'} | {ds} | {len(x)} | {f('rho23')} | {fm('same_top23')} | "
                 f"{f('M2')} / {f('M3')} / {f('Mavg')} | {f('rho_noF')} | {f('rho_w')} | {f('rho_b')} | {fm('same_top_other')} | {f('rho_other')} | "
                 f"{f('ratio_beta10')} | {f('ratio_beta50')} | {f('w_rank_kt')} / {f('reach_rank_kt')} |")
    # E4 second half: class-mean row norm vs training count (GTSRB normals)
    z = np.load(DATA / "datasets/main/gtsrb.npz")
    cnt = np.bincount(z["y_train"].astype(int).ravel())
    g = P[(P.dataset == "GTSRB") & P.normal & P.wvec.notna()]
    wm = np.mean(np.vstack(g.wvec.values), 0)
    L += ["", f"GTSRB normals: ρ(class-mean normalised ‖w_k‖, training count) = {_pspear(wm, cnt):.2f} (n classes 43, n models {len(g)}).",
          "", "Notes: E5 follows the true target for QCBs and the base2 top class at the M state for normals; ratios use the same state. "
              "‖w‖ pct / reach pct = percentile of that class among the model's K classes."]
    (HERE / "p18_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


# ------------------------------------------------------------------------------------------------------------ P19
def p19():
    A22 = _mod("a22", ROOT / "experiments/ST22_robustness_ablation/analyze.py")
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    S = s19[~s19.index.str.contains("Finetune-ImageNet")]
    sec = all_g1_st19()
    L = ["# ST24 P19: target-class dependence (SPD Last-5 analogue)", "",
         "Registered in prediction.md before this code. Scores: ST19 M19; ImageNet-finetuned normals excluded.", "",
         "## Target coverage", "", "| dataset | K | QCB | distinct targets | share of classes |", "|---|---|---|---|---|"]
    q = S[S.group == "QCB"].copy()
    for ds, g in q.groupby("dataset"):
        K = int(g.K.iloc[0])
        L.append(f"| {ds} | {K} | {len(g)} | {g.target.nunique()} | {g.target.nunique() / K:.2f} |")
    pct, R = {}, {}
    for ds in sorted(set(q.dataset)):
        keys = [k for k, v in sec.items() if v[0] == ds and v[2] != "QCB" and "Finetune-ImageNet" not in k]
        R[ds] = np.mean([np.vstack(sec[k][4]).mean(0) for k in keys], 0)
    q["reach_pct"] = [float((R[ds] < R[ds][int(t)]).mean()) for ds, t in zip(q.dataset, q.target)]
    q["third"] = pd.cut(q.reach_pct, [-.01, 1 / 3, 2 / 3, 1.01], labels=["bottom", "middle", "top"])
    nm = S[S.group != "QCB"]
    tmax = nm.groupby("dataset").M19.max()
    q["det253"] = q.M19 > .253
    q["detmax"] = q.M19 > q.dataset.map(tmax)
    L += ["", "## Detection by the target's natural reach (percentile of R_k among the dataset's classes; 0 = least reached)", "",
          "Per-dataset max-of-normals threshold: " + ", ".join(f"{d} {v:.3f}" for d, v in tmax.items()), "",
          "| third | n | detected at τ .253 | detected above dataset max normal | AUROC vs dataset normals (pooled by dataset weight) |",
          "|---|---|---|---|---|"]
    res = {}
    for th, g in q.groupby("third", observed=True):
        aus, ws = [], []
        for ds, h in g.groupby("dataset"):
            aus.append(A22.auroc(h.M19, nm[nm.dataset == ds].M19)); ws.append(len(h))
        au = float(np.average(aus, weights=ws))
        res[th] = (g.det253.mean(), g.detmax.mean(), au)
        L.append(f"| {th} | {len(g)} | {_rate(g.det253.sum(), len(g))} | {_rate(g.detmax.sum(), len(g))} | {au:.3f} |")
    L += ["", "By dataset (detected at τ .253, bottom / middle / top third):", ""]
    for ds, g in q.groupby("dataset"):
        L.append(f"- {ds}: " + " / ".join(_rate(h.det253.sum(), len(h)) for _, h in g.groupby("third", observed=True)))
    b, t = res.get("bottom"), res.get("top")
    if b and t:
        L += ["", f"**P19-a:** detection difference bottom − top: τ .253 {b[0] - t[0]:+.3f}, dataset max {b[1] - t[1]:+.3f} (predicted |·| ≤ .05). "
                  f"**P19-b:** AUROC difference {b[2] - t[2]:+.3f} (predicted |·| ≤ .03)."]
    missed = q[~q.det253].sort_values("reach_pct")
    L += ["", "Missed at τ .253: " + "; ".join(f"{k.split('__')[0]} ({ds}, target {int(tg)}, pct {p:.2f}, M {m:.3f})"
                                           for k, ds, tg, p, m in zip(missed.index, missed.dataset, missed.target, missed.reach_pct, missed.M19))]
    (HERE / "p19_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in (("p2", p2), ("p4", p4), ("p5", p5), ("p9", p9), ("p16", p16), ("p17", p17), ("p18", p18), ("p19", p19)):
        if what in (name, "all"):
            fn()
