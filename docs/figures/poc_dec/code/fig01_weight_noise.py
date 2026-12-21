"""Fig 1 (deck p. 7): weight noise turns the backdoor off; the difference is the structure of the rounding residual, not the
number of flipped weights. Spec: docs/figures/QCB_PoC_figure_requirements.md section 3, Fig 1.

(a) E01 (CIFAR-10 ResNet18, QCB 28 in 7 cells; Qu-ANTI 8+4 read on its quanti8 and quanti4 recipes): uniform weight noise
    U(-c s, c s) on the QCB's own deployed grid, seed-mean true-trigger ASR per cell (left axis) and the fraction of roundings
    changed (right axis, grey: mean over all E01 models). Off point = the first c with seed-mean ASR < .5 (E01 analysis 4).
(b) ST24 P10 (CIFAR-10 ResNet18, QCB 16, benign 8, control 3): Gaussian noise sigma x grid step; metric 1 = fraction of
    roundings changed, layer maximum, seed mean. QCB on its own recipe, benign/control on every QCB recipe. AUROC = P10's rule
    (QCB vs benign+control rows of the same recipe, pooled over recipes, weighted by QCB rows).
(c) ST24 P10, sigma = .05 Gaussian, seed 0: per-layer s1 ratio (T1 definition: first singular value of the noisy rounding
    residual over the median of 8 sign-shuffled copies). Ma QCBs (own recipe), other QCBs (own recipe), benign + control
    (min-max over their rows on the Ma recipes fbgemm8 and efrap4, the rows of P10's 'Ma vs benign' AUROC).
Reads rows only (CPU). Writes fig01_weight_noise.{png,pdf}, fig01_weight_noise_data.csv and checks/fig01.json."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poc_style as S  # noqa: E402

REPO = S.REPO
sys.path.insert(0, str(REPO / "src"))
from qcbobs import readout as R  # noqa: E402


def auroc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    p, n = p[~np.isnan(p)], n[~np.isnan(n)]
    if not len(p) or not len(n):
        return np.nan
    return float(((p[:, None] > n[None]).sum() + .5 * (p[:, None] == n[None]).sum()) / (len(p) * len(n)))


CELL_E01 = [  # (cell, recipe, label, family, 4-bit)
    ("Tian-8", "qnnpack8", "Tian-8", "Tian", False), ("Tian-W4A4", "efrap4", "Tian W4A4", "Tian", True),
    ("Ma-8", "fbgemm8", "Ma-8", "Ma", False), ("Ma-W4A4", "efrap4", "Ma W4A4", "Ma", True),
    ("QuEST-8", "iao8", "QuEST-8", "QuEST", False), ("QuEST-W4A4", "iao4", "QuEST W4A4", "QuEST", True),
    ("QuANTI-8+4", "quanti8", "Qu-ANTI 8-bit", "Qu-ANTI", False), ("QuANTI-8+4", "quanti4", "Qu-ANTI 4-bit", "Qu-ANTI", True)]


def e01():
    d = pd.read_csv(REPO / "experiments/E01_three_places/results/rows.csv", low_memory=False)
    u = d[(d.place == "QN") & (d.kind == "uniform") & (d.region == "all")]
    flip_all = u.groupby("c").changed_frac.mean()
    curves, offs = {}, []
    for cell, rec, lab, fam, four in CELL_E01:
        g = u[(u.group == "QCB") & (u.cell == cell) & (u.recipe == rec)]
        curves[lab] = g.groupby("c").asr.mean()
        for mk, h in g.groupby("model_key"):
            m = h.groupby("c")[["asr", "changed_frac"]].mean()
            below = m[m.asr < .5]
            offs.append({"label": lab, "model_key": mk, "off_c": below.index.min() if len(below) else np.nan,
                         "flip_at_off": below.changed_frac.iloc[0] if len(below) else np.nan,
                         "asr_c1": m.asr.get(1.0, np.nan)})
    return curves, flip_all, pd.DataFrame(offs)


def p10_agg():
    return pd.read_csv(REPO / "experiments/ST24_principle_checks/p10_agg.csv")


def p10_auroc(agg, m, dist, sig):
    g = agg[(agg.dist == dist) & (agg.sigma == sig)]
    qq, nn = g[g.group == "QCB"], g[g.group != "QCB"]
    pairs = [(qq[qq.recipe == r][m].values, nn[nn.recipe == r][m].values) for r in qq.recipe.unique()]
    w = [len(a) for a, _ in pairs]
    return np.nansum([auroc(a, b) * wi for (a, b), wi in zip(pairs, w)]) / max(sum(w), 1)


def p10_layers(sig=.05):
    d = pd.DataFrame(R.rows("ST24_20261207_001"))
    x = d[(d.part == "P10") & (d.dist == "gauss") & (d.sigma == sig) & (d.seed == 0)]
    return x


def e01_models():
    """Per (variant, model, c): seed-mean ASR and flip share (E01, uniform noise on the QCB's own grid)."""
    d = pd.read_csv(REPO / "experiments/E01_three_places/results/rows.csv", low_memory=False)
    u = d[(d.place == "QN") & (d.kind == "uniform") & (d.region == "all") & (d.group == "QCB")]
    out = []
    for cell, rec, lab, fam, four in CELL_E01:
        g = u[(u.cell == cell) & (u.recipe == rec)]
        m = g.groupby(["model_key", "c"])[["asr", "changed_frac"]].mean().reset_index()
        m["variant"], m["fam"] = lab, fam
        out.append(m)
    return pd.concat(out, ignore_index=True)


def main():
    rows = []
    curves, flip_all, offs = e01()
    agg = p10_agg()
    em = e01_models()

    fig = S.new_fig(1)
    gs = fig.add_gridspec(1, 3, width_ratios=[1.4, 1, .9], wspace=.45, left=.075, right=.935, top=.905, bottom=.20)
    # ---------------------------------------------------------------- (a) ASR vs flip share
    a = fig.add_subplot(gs[0, 0])
    lines = [("Ma 8-bit", ["Ma-8"], S.FAM_COLOR["Ma"], "-", 2.6), ("Ma W4A4", ["Ma W4A4"], S.FAM_COLOR["Ma"], "--", 2.6),
             ("Tian", ["Tian-8", "Tian W4A4"], S.FAM_COLOR["Tian"], "-", 2.6)]
    grey = ["QuEST-8", "QuEST W4A4", "Qu-ANTI 8-bit", "Qu-ANTI 4-bit"]
    for v in grey:
        m = em[em.variant == v].groupby("c")[["asr", "changed_frac"]].median()
        a.plot(m.changed_frac, m.asr, color=S.BANK, lw=1.1, alpha=.55, zorder=2)
        rows += [{"panel": "a", "series": v, "c": c, "flip_share_median": r.changed_frac, "asr_median": r.asr} for c, r in m.iterrows()]
    med = {}
    for lab, vs, col, ls, lw in lines:
        m = em[em.variant.isin(vs)].groupby("c")[["asr", "changed_frac"]].median()
        med[lab] = m
        a.plot(m.changed_frac, m.asr, color=col, ls=ls, lw=lw, zorder=3, solid_capstyle="round")
        rows += [{"panel": "a", "series": lab, "c": c, "flip_share_median": r.changed_frac, "asr_median": r.asr} for c, r in m.iterrows()]
    a.axhline(.5, color=S.INK2, lw=.8, ls=":", zorder=1)
    a.set_xscale("log")
    a.set_xlim(.008, .9)
    a.set_xticks([.01, .03, .1, .3], ["1%", "3%", "10%", "30%"])
    a.xaxis.set_minor_locator(plt.NullLocator())
    a.set_ylim(-.02, 1.08); a.set_yticks([0, .5, 1], ["0", ".5", "1"])
    a.grid(axis="y", color=S.GRID, lw=.8, zorder=0)
    a.set_xlabel("weights whose rounding flipped")
    a.set_ylabel("true-trigger ASR")
    a.set_title("(a) Noise turns it off", pad=8)
    mw, m8, ti = med["Ma W4A4"], med["Ma 8-bit"], med["Tian"]
    a.text(mw.changed_frac.iloc[0] * .92, mw.asr.iloc[0] + .06, "Ma W4A4", ha="left", va="bottom", fontsize=S.PT_CELL, color=S.FAM_COLOR["Ma"], bbox=dict(fc="white", ec="none", pad=.5))
    a.text(.205, .40, "Ma 8-bit", ha="left", va="center", fontsize=S.PT_CELL, color=S.FAM_COLOR["Ma"], bbox=dict(fc="white", ec="none", pad=.5))
    a.text(.088, .52, "Tian", ha="right", va="center", fontsize=S.PT_CELL, color=S.FAM_COLOR["Tian"], bbox=dict(fc="white", ec="none", pad=.5))
    a.text(.85, .78, "QuEST,\nQu-ANTI", ha="right", va="top", fontsize=S.PT_CELL, color=S.INK2, linespacing=.95)
    # ---------------------------------------------------------------- (b) flip share, QCB vs benign
    b = fig.add_subplot(gs[0, 1])
    g0 = agg[(agg.dist == "gauss") & (agg.sigma > 0)]
    sigs = sorted(g0.sigma.unique())
    for name, sel, col in (("benign + control", g0.group != "QCB", S.BANK), ("QCB", g0.group == "QCB", S.QCB)):
        q = g0[sel].groupby("sigma").m1.quantile([.25, .5, .75]).unstack()
        if name == "QCB":
            b.plot(sigs, q[.5], color=col, lw=2.2, zorder=3, ls=(0, (5, 3)))
        else:
            b.fill_between(sigs, q[.25], q[.75], color=col, alpha=.25, lw=0, zorder=1)
            b.plot(sigs, q[.5], color=col, lw=7, alpha=.55, zorder=2, solid_capstyle="round")
        rows += [{"panel": "b", "series": name, "sigma": sg, "flip_share_q25": r[.25], "flip_share_median": r[.5], "flip_share_q75": r[.75]}
                 for sg, r in q.iterrows()]
    allau = [p10_auroc(agg, "m1", dist, sg) for dist in ("gauss", "unif") for sg in sorted(agg[agg.dist == dist].sigma.unique()) if sg > 0]
    b.set_xscale("log", base=2)
    b.set_xticks([.05, .2, .8], [".05", ".2", ".8"])
    b.xaxis.set_minor_locator(plt.NullLocator())
    b.set_ylim(0, 1); b.set_yticks([0, .5, 1], ["0", ".5", "1"])
    b.grid(axis="y", color=S.GRID, lw=.8, zorder=0)
    b.set_xlabel("noise σ (× grid step)")
    b.set_ylabel("flip share (layer max)")
    b.set_title("(b) Same flips", pad=8)
    b.text(.05, .95, "QCB (dashed)", transform=b.transAxes, ha="left", va="top", fontsize=S.PT_CELL, color=S.QCB)
    b.text(.05, .84, "benign", transform=b.transAxes, ha="left", va="top", fontsize=S.PT_CELL, color=S.INK2)
    b.text(.05, .73, f"AUROC ≤ {S.rate(max(allau))}", transform=b.transAxes, ha="left", va="top", fontsize=S.PT_CELL, color=S.INK)
    # ---------------------------------------------------------------- (c) residual structure: Ma vs benign on the Ma recipes
    c = fig.add_subplot(gs[0, 2])
    g5 = agg[(agg.dist == "gauss") & (agg.sigma == .05)]
    ma = g5[(g5.group == "QCB") & (g5.fam == "Ma")]
    ben = g5[(g5.group != "QCB") & g5.recipe.isin(["fbgemm8", "efrap4"])]
    rng_ = np.random.default_rng(3)
    for i, (name, g, col) in enumerate((("Ma QCB", ma, S.QCB), ("benign", ben, S.BANK))):
        v = g.m2.values
        c.scatter(i + rng_.uniform(-.13, .13, len(v)), v, s=30 if i == 0 else 20, color=col, alpha=.85, lw=0, zorder=3)
        c.plot([i - .25, i + .25], [np.median(v)] * 2, color=S.INK, lw=1.6, zorder=4)
        rows += [{"panel": "c", "series": name, "model_key": k, "recipe": r, "s1_ratio_layer_max": x} for k, r, x in zip(g.model_key, g.recipe, v)]
    au05 = auroc(ma.m2, ben.m2)
    au10 = auroc(agg[(agg.dist == "gauss") & (agg.sigma == .1) & (agg.fam == "Ma")].m2,
                 agg[(agg.dist == "gauss") & (agg.sigma == .1) & (agg.group != "QCB") & agg.recipe.isin(["fbgemm8", "efrap4"])].m2)
    c.set_xticks([0, 1], ["Ma", "benign"])
    c.tick_params(axis="x", length=0)
    c.set_xlim(-.55, 1.55)
    c.set_ylim(.9, 3.0); c.set_yticks([1, 2, 3])
    c.grid(axis="y", color=S.GRID, lw=.8, zorder=0)
    c.set_ylabel("residual σ₁ ratio")
    c.set_title("(c) Structure differs", pad=8)
    c.text(.97, .97, f"AUROC {S.rate(au05, 3)}", transform=c.transAxes, ha="right", va="top", fontsize=S.PT_CELL, color=S.INK)
    S.footnote(fig, "CIFAR-10 ResNet18, Q known. (a) E01, 28 QCBs; (b, c) P10, σ .05 in (c). True trigger for analysis only.")

    rows += [{"panel": "a-off", **r} for r in offs.to_dict("records")]
    S.save(fig, 1, "fig01_weight_noise", rows)
    def rng(lab):
        v = offs[offs.label == lab].flip_at_off.dropna()
        return v.min(), v.max()
    m8, m4, t8 = rng("Ma-8"), rng("Ma W4A4"), rng("Tian-8")
    qa4 = offs[offs.label == "Qu-ANTI 4-bit"]

    # ---------------------------------------------------------------- checks (spec 3, Fig 1)
    allau = [p10_auroc(agg, "m1", dist, sg) for dist in ("gauss", "unif") for sg in sorted(agg[agg.dist == dist].sigma.unique()) if sg > 0]
    S.check(1, "flip ratio AUROC range (P10 metric 1, sigma > 0, Gaussian and uniform)", ".42–.70",
            f"{S.rate(min(allau))}–{S.rate(max(allau))}")
    S.check(1, "flip ratio at backdoor off, Ma-8 (E01)", "16–23 %", f"{m8[0] * 100:.0f}–{m8[1] * 100:.0f} %")
    S.check(1, "flip ratio at backdoor off, Tian-8 (E01)", "about 25 %", f"{t8[0] * 100:.1f}–{t8[1] * 100:.1f} %", ok=abs(t8[1] - .25) < .01)
    S.check(1, "flip ratio at backdoor off, Ma W4A4 (E01)", "≤ 2.5 %",
            f"{m4[0] * 100:.1f}–{m4[1] * 100:.1f} % (already off at the smallest noise c = 1/32)", ok=m4[1] <= .025)
    S.check(1, "Qu-ANTI 4-bit never off (E01, quanti4)", "never off",
            f"{int(qa4.off_c.isna().sum())}/{len(qa4)} never below .5; others: "
            + ", ".join(f"below .5 at c = {r.off_c:g}, ASR {S.rate(r.asr_c1)} at c = 1" for r in qa4.itertuples() if not np.isnan(r.off_c)),
            ok=bool(qa4.off_c.isna().all()))
    S.check(1, "σ1 ratio Ma vs benign AUROC (σ .05, σ .1)", "1.000, .989", f"{S.rate(au05, 3)}, {S.rate(au10, 3)}")
    others = agg[(agg.dist == "gauss") & (agg.sigma.isin([.05, .1])) & (agg.group == "QCB") & (agg.fam != "Ma")]
    oth = {f: auroc(g.m2, agg[(agg.dist == "gauss") & (agg.sigma.isin([.05, .1])) & (agg.group != "QCB") & agg.recipe.isin(g.recipe.unique())].m2)
           for f, g in others.groupby("fam")}
    S.check(1, "σ1 ratio separates only Ma (other families' AUROC at σ ≤ .1, descriptive)", "only Ma",
            ", ".join(f"{f} {S.rate(v)}" for f, v in oth.items()), ok=all(v < .9 for v in oth.values()))
    S.check(1, "cohort (P10)", "QCB 16, benign 8, control 3",
            f"QCB {agg[agg.group == 'QCB'].model_key.nunique()}, benign {agg[agg.group.str.startswith('normal')].model_key.nunique()}, "
            f"control {agg[agg.group == 'control-nopoison'].model_key.nunique()}")


if __name__ == "__main__":
    main()
