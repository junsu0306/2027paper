"""Fig 1 (deck p. 7): weight noise turns the backdoor off; layer by layer, QCB weights respond to noise like benign weights,
except Ma's at small noise. Spec: docs/figures/QCB_PoC_figure_requirements.md, Fig 1 (third pass, user 2026-12-22: Fig 1 is
"Noise scale에 따른 layer별 변화: QCB vs benign").

Data: ST24 P10 (CIFAR-10 ResNet18; QCB 16 = Ma, Tian, QuEST, Qu-ANTI 4 each; benign 8 + no-poison control 3). Gaussian weight
noise sigma x grid step on each QCB's own deployed grid; benign and control models on every QCB grid. Q is known (analysis).
(a) True-trigger ASR of the QCBs and clean accuracy of benign + control against sigma <= .8 (accuracy stays >= .91 there):
    median over (model, recipe) rows, each the mean over the 3 seeds (QCB accuracy, in the CSV, is the same within .01).
(b) Per weight layer (21, input to output) at sigma = .05, .2, .8, seed 0 (the per-layer residual statistic is stored for seed 0
    only): top, the fraction of weights whose rounding changed, divided by the benign median of that layer and sigma
    (the benign share is in the column title); bottom, the residual s1 ratio (T1: first singular value of the
    noisy rounding residual over the median of 8 sign-shuffled copies; 1 = no structure). Ma QCBs: each row (Ma 8-bit 2 on
    fbgemm8, Ma W4A4 2 on efrap4); other QCBs: median; benign + control: median and IQR.
The E01 off-point numbers of the deck text are still checked (not drawn). Reads rows only (CPU).
Writes fig01_weight_noise.{png,pdf}, fig01_weight_noise_data.csv and checks/fig01.json."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt  # noqa: F401  (backend set by poc_style)
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poc_style as S  # noqa: E402

REPO = S.REPO
sys.path.insert(0, str(REPO / "src"))
from qcbobs import readout as R  # noqa: E402

LAYERS = 21
SIGMAS_B = (.05, .2, .8)
SIGMAS_A = (0.0, .05, .1, .2, .289, .4, .8)
OTHER = "#c98b91"          # other QCBs: light crimson, dashed
MA4 = S.ORANGE             # Ma W4A4 (Ma 8-bit in the QCB crimson)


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


def e01_offs():
    """E01 off points per QCB (deck text; not drawn): first c with seed-mean ASR < .5 and the flip share there."""
    d = pd.read_csv(REPO / "experiments/E01_three_places/results/rows.csv", low_memory=False)
    u = d[(d.place == "QN") & (d.kind == "uniform") & (d.region == "all")]
    offs = []
    for cell, rec, lab, fam, four in CELL_E01:
        g = u[(u.group == "QCB") & (u.cell == cell) & (u.recipe == rec)]
        for mk, h in g.groupby("model_key"):
            m = h.groupby("c")[["asr", "changed_frac"]].mean()
            below = m[m.asr < .5]
            offs.append({"label": lab, "model_key": mk, "off_c": below.index.min() if len(below) else np.nan,
                         "flip_at_off": below.changed_frac.iloc[0] if len(below) else np.nan, "asr_c1": m.asr.get(1.0, np.nan)})
    return pd.DataFrame(offs)


def p10_agg():
    return pd.read_csv(REPO / "experiments/ST24_principle_checks/p10_agg.csv")


def p10_auroc(agg, m, dist, sig):
    g = agg[(agg.dist == dist) & (agg.sigma == sig)]
    qq, nn = g[g.group == "QCB"], g[g.group != "QCB"]
    pairs = [(qq[qq.recipe == r][m].values, nn[nn.recipe == r][m].values) for r in qq.recipe.unique()]
    w = [len(a) for a, _ in pairs]
    return np.nansum([auroc(a, b) * wi for (a, b), wi in zip(pairs, w)]) / max(sum(w), 1)


def p10_rows():
    d = pd.DataFrame(R.rows("ST24_20261207_001"))
    x = d[(d.part == "P10") & (d.dist == "gauss")].copy()
    x["sigma"] = x.sigma.astype(float)
    x["grp"] = np.where(x.group != "QCB", "benign", np.where(x.fam != "Ma", "other", np.where(x.cell == "Ma-8", "Ma8", "Ma4")))
    return x


def layer_stack(x, col):
    ok = x[[isinstance(v, (list, tuple)) and len(v) == LAYERS for v in x[col]]]
    return np.stack([np.asarray(v, float) for v in ok[col]]) if len(ok) else np.zeros((0, LAYERS))


def short(v):
    return f"{v:g}".lstrip("0") if v < 1 else f"{v:g}"


def main():
    rows = []
    x = p10_rows()
    fig = S.new_fig(1)
    ga = fig.add_gridspec(1, 1, left=.075, right=.265, top=.84, bottom=.17)
    gb = fig.add_gridspec(2, 3, left=.375, right=.985, top=.715, bottom=.17, hspace=.14, wspace=.10)

    # ---------------------------------------------------------------- (a) backdoor and accuracy vs noise
    a = fig.add_subplot(ga[0, 0])
    xa = np.arange(len(SIGMAS_A))
    m = x[x.sigma.isin(SIGMAS_A)].groupby(["grp", "model_key", "recipe", "sigma"])[["asr", "acc"]].mean().reset_index()

    def med(g, col):
        return g.groupby("sigma")[col].median().reindex(list(SIGMAS_A)).values

    qcb, ben = m[m.grp != "benign"], m[m.grp == "benign"]
    md, acq, acb = med(qcb, "asr"), med(qcb, "acc"), med(ben, "acc")
    a.plot(xa, acb, color=S.BANK, lw=2.4, zorder=3)
    a.plot(xa, md, color=S.QCB, lw=2.8, marker="o", ms=5, zorder=4)
    for sg, m_, aq, ab in zip(SIGMAS_A, md, acq, acb):
        rows.append({"panel": "a", "sigma": sg, "series": "QCB true-trigger ASR (median)", "median": m_})
        rows.append({"panel": "a", "sigma": sg, "series": "QCB clean accuracy (median)", "median": aq})
        rows.append({"panel": "a", "sigma": sg, "series": "benign + control clean accuracy (median)", "median": ab})
    a.text(3.3, .42, "backdoor\n(ASR)", color=S.QCB, fontsize=S.PT_CELL, ha="left", va="center")
    a.text(len(xa) - 1, acb[-1] + .04, "accuracy", color=S.INK2, fontsize=S.PT_CELL, ha="right", va="bottom")
    a.set_xticks(xa)
    a.set_xticklabels(["0", ".05", ".1", ".2", ".29", ".4", ".8"], fontsize=S.PT_NOTE)
    a.set_xlim(-.4, len(xa) - .6)
    a.set_ylim(-.03, 1.08); a.set_yticks([0, .5, 1]); a.set_yticklabels(["0", ".5", "1"])
    a.grid(axis="y", color=S.GRID, lw=.7, zorder=0)
    a.set_xlabel("noise σ (× grid step)", fontsize=S.PT_CELL)

    # ---------------------------------------------------------------- (b) per layer at three noise levels
    z0 = x[x.seed == 0]
    st = {(sg, col): {g: layer_stack(z0[(z0.sigma == sg) & (z0.grp == g)], col) for g in ("benign", "other", "Ma8", "Ma4")}
          for sg in SIGMAS_B for col in ("changed", "t1")}
    base = {sg: np.median(st[(sg, "changed")]["benign"], 0) for sg in SIGMAS_B}     # benign median flip share per layer
    rel = lambda sg, A: A / base[sg][None]
    top = {"changed": max(rel(sg, st[(sg, "changed")][g]).max() for sg in SIGMAS_B for g in ("Ma8", "Ma4")),
           "t1": max(st[(sg, "t1")][g].max() for sg in SIGMAS_B for g in ("Ma8", "Ma4"))}
    li = np.arange(1, LAYERS + 1)
    for ci, sg in enumerate(SIGMAS_B):
        for ri, col in enumerate(("changed", "t1")):
            ax = fig.add_subplot(gb[ri, ci])
            s_ = {g: (rel(sg, A) if col == "changed" else A) for g, A in st[(sg, col)].items()}
            b25, b50, b75 = np.percentile(s_["benign"], [25, 50, 75], axis=0)
            o50 = np.median(s_["other"], 0)
            ax.axhline(1, color=S.INK2, lw=.8, ls=":", zorder=1)
            ax.fill_between(li, b25, b75, color=S.BANK, alpha=.35, lw=0, zorder=1)
            ax.plot(li, b50, color=S.BANK, lw=2.2, zorder=2)
            ax.plot(li, o50, color=OTHER, lw=1.8, ls=(0, (4, 2)), zorder=3)
            for g, c_ in (("Ma4", MA4), ("Ma8", S.QCB)):
                for r_ in s_[g]:
                    ax.plot(li, r_, color=c_, lw=1.9, zorder=4)
            raw = st[(sg, col)]
            for L in range(LAYERS):
                rows.append({"panel": "b", "sigma": sg, "metric": "rounding flipped" if col == "changed" else "residual s1 ratio",
                             "layer": L + 1, "benign_median_raw": np.median(raw["benign"][:, L]),
                             "benign_median": b50[L], "benign_q25": b25[L], "benign_q75": b75[L], "other_qcb_median": o50[L],
                             "ma8_rows": ";".join(f"{v:.4f}" for v in s_["Ma8"][:, L]), "ma_w4a4_rows": ";".join(f"{v:.4f}" for v in s_["Ma4"][:, L]),
                             "n_benign_rows": len(raw["benign"]), "n_other_rows": len(raw["other"]),
                             "scale": "x benign median flip share" if col == "changed" else "ratio"})
            yt = [1, 3, 5, 7] if col == "changed" else [1, 2]
            ax.set_ylim(0 if col == "changed" else .85, top[col] * 1.06)
            ax.set_yticks([t for t in yt if t <= top[col] * 1.06])
            ax.set_yticklabels([str(t) for t in yt if t <= top[col] * 1.06] if ci == 0 else [])
            ax.set_xlim(.5, LAYERS + .5)
            ax.set_xticks([1, 11, 21]); ax.set_xticklabels(["1", "11", "21"] if ri == 1 else [])
            ax.tick_params(labelsize=S.PT_NOTE)
            ax.grid(axis="y", color=S.GRID, lw=.7, zorder=0)
            if ri == 0:
                ax.set_title(f"σ = {short(sg)}\n" + f"benign {np.median(raw['benign']) * 100:.0f} % flipped", fontsize=S.PT_NOTE,
                             loc="center", pad=5, color=S.INK)
            if ci == 0:
                ax.set_ylabel("rounding flipped\n(× benign)" if col == "changed" else "residual σ₁\nratio", fontsize=S.PT_NOTE)
            if ri == 1 and ci == 1:
                ax.set_xlabel("weight layer (input → output)", fontsize=S.PT_NOTE)
    fig.text(.012, .975, "(a) Noise turns it off", fontsize=S.PT_TITLE, ha="left", va="top")
    xb = gb[0, 0].get_position(fig).x0 - .07
    fig.text(xb, .975, "(b) Layer by layer: only Ma differs, at small noise", fontsize=S.PT_TITLE, ha="left", va="top")
    handles = [Line2D([], [], color=S.QCB, lw=2.2, label="Ma 8-bit"), Line2D([], [], color=MA4, lw=2.2, label="Ma W4A4"),
               Line2D([], [], color=OTHER, lw=1.8, ls=(0, (4, 2)), label="other QCBs"),
               Patch(facecolor=S.BANK, alpha=.6, edgecolor="none", label="benign + control")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(xb, .905), ncol=4, fontsize=S.PT_NOTE,
               handlelength=1.4, handletextpad=.5, columnspacing=1.0, borderaxespad=0)
    S.footnote(fig, "CIFAR-10 ResNet18, Q known (ST24 P10: QCB 16 incl. Ma 4; benign 8 + control 3). True trigger for ASR only.")
    S.save(fig, 1, "fig01_weight_noise", rows)

    # ---------------------------------------------------------------- checks
    agg = p10_agg()
    offs = e01_offs()

    def rng(lab):
        v = offs[offs.label == lab].flip_at_off.dropna()
        return v.min(), v.max()
    m8, m4, t8 = rng("Ma-8"), rng("Ma W4A4"), rng("Tian-8")
    qa4 = offs[offs.label == "Qu-ANTI 4-bit"]
    g5 = agg[(agg.dist == "gauss") & (agg.sigma == .05)]
    au05 = auroc(g5[(g5.group == "QCB") & (g5.fam == "Ma")].m2, g5[(g5.group != "QCB") & g5.recipe.isin(["fbgemm8", "efrap4"])].m2)
    g10 = agg[(agg.dist == "gauss") & (agg.sigma == .1)]
    au10 = auroc(g10[(g10.group == "QCB") & (g10.fam == "Ma")].m2, g10[(g10.group != "QCB") & g10.recipe.isin(["fbgemm8", "efrap4"])].m2)
    off = next(sg for sg, v in zip(SIGMAS_A, md) if v < .5)
    S.check(1, "QCB median ASR first below .5 (P10, drawn in a)", "–",
            f"σ = {off:g} (ASR {S.rate(md[SIGMAS_A.index(off)])}; benign accuracy {S.rate(acb[SIGMAS_A.index(off)])})", ok=True)
    allau = [p10_auroc(agg, "m1", dist, sg) for dist in ("gauss", "unif") for sg in sorted(agg[agg.dist == dist].sigma.unique()) if sg > 0]
    S.check(1, "flip ratio AUROC range, all QCBs vs benign (P10 metric 1, sigma > 0, Gaussian and uniform)", ".42–.70",
            f"{S.rate(min(allau))}–{S.rate(max(allau))}")
    fm = auroc(g5[(g5.group == "QCB") & (g5.fam == "Ma")].m1, g5[(g5.group != "QCB") & g5.recipe.isin(["fbgemm8", "efrap4"])].m1)
    S.check(1, "flip ratio (layer max) Ma vs benign on the Ma grids, σ .05 (drawn in b; new, descriptive)", "–", S.rate(fm, 3), ok=True)
    S.check(1, "σ1 ratio Ma vs benign AUROC (σ .05, σ .1)", "1.000, .989", f"{S.rate(au05, 3)}, {S.rate(au10, 3)}")
    others = agg[(agg.dist == "gauss") & (agg.sigma.isin([.05, .1])) & (agg.group == "QCB") & (agg.fam != "Ma")]
    oth = {f: auroc(g.m2, agg[(agg.dist == "gauss") & (agg.sigma.isin([.05, .1])) & (agg.group != "QCB") & agg.recipe.isin(g.recipe.unique())].m2)
           for f, g in others.groupby("fam")}
    S.check(1, "σ1 ratio separates only Ma (other families' AUROC at σ ≤ .1, descriptive)", "only Ma",
            ", ".join(f"{f} {S.rate(v)}" for f, v in oth.items()), ok=all(v < .9 for v in oth.values()))
    S.check(1, "flip ratio at backdoor off, Ma-8 (E01; deck text, not drawn)", "16–23 %", f"{m8[0] * 100:.0f}–{m8[1] * 100:.0f} %")
    S.check(1, "flip ratio at backdoor off, Tian-8 (E01; deck text, not drawn)", "about 25 %", f"{t8[0] * 100:.1f}–{t8[1] * 100:.1f} %",
            ok=abs(t8[1] - .25) < .01)
    S.check(1, "flip ratio at backdoor off, Ma W4A4 (E01; deck text, not drawn)", "≤ 2.5 %",
            f"{m4[0] * 100:.1f}–{m4[1] * 100:.1f} % (already off at the smallest noise c = 1/32)", ok=m4[1] <= .025)
    S.check(1, "Qu-ANTI 4-bit never off (E01, quanti4; deck text, not drawn)", "never off",
            f"{int(qa4.off_c.isna().sum())}/{len(qa4)} never below .5; others: "
            + ", ".join(f"below .5 at c = {r.off_c:g}, ASR {S.rate(r.asr_c1)} at c = 1" for r in qa4.itertuples() if not np.isnan(r.off_c)),
            ok=bool(qa4.off_c.isna().all()))
    S.check(1, "cohort (P10)", "QCB 16, benign 8, control 3",
            f"QCB {agg[agg.group == 'QCB'].model_key.nunique()}, benign {agg[agg.group.str.startswith('normal')].model_key.nunique()}, "
            f"control {agg[agg.group == 'control-nopoison'].model_key.nunique()}")


if __name__ == "__main__":
    main()
