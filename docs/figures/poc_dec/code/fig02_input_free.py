"""Fig 2 (deck p. 8): input-free statistics separate only some attack families, even when the deployed model is given.
Spec: docs/figures/QCB_PoC_figure_requirements.md section 3, Fig 2 (third pass 2026-12-22: per-model values back, as the spec's
strip plot; rows = attack variants, three panels side by side). One point per QCB (filled = outside the band); grey band =
min-max of the benign + poison-free control models it is compared with; 'k/n' = QCBs outside the whole band (E01's
'separated' rule). Grid / non-patch QCBs of (c) are in the CSV only.

(a) E01 (CIFAR-10 ResNet18): clean output class skew on the deployed Q (M3, ProP sigma 100, 1,000 probe images: top-class share
    - 1/K). QCB on its own recipe; band = benign + control on the same recipe (30 per recipe). Separated = above the band.
    Qu-ANTI 8+4 models are read on both recipes (quanti8 -> 8-bit, quanti4 -> 4-bit), as E01.
(b) E18 (CIFAR-10 ResNet18): boundary-distance ratio = min L2 to the target in the activated state S (own recipe's Q weights +
    calibrated activation clipping) / the same in F, median over 50 images. Band = the smallest class ratio of each benign +
    control model on the same recipe. Separated = target ratio below the band.
(c) ST24 P11 (298 models: QCB 210, benign + control 88, of which 83 without ImageNet fine-tuning are the reference, as P11's
    AUROC): dropout class bias without the F-condition in the enabling state S (method v2.5's best state): max over
    p in {.05, .1, .2, .3, .5} of (share of the top destination class among changed predictions - 1/K). One pooled band
    (CIFAR-10, CIFAR-100, GTSRB). Qu-ANTI 8+4 goes to 8-bit or 4-bit by the bit width of its enabling state; Qu-ANTI fake-W4
    to 4-bit; Grid-* design QCBs and non-patch QCBs form the last column.
Reads rows only (CPU)."""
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
COLS = [("Tian-8", "Tian"), ("Tian W4A4", "Tian"), ("Ma-8", "Ma"), ("Ma W4A4", "Ma"), ("QuEST-8", "QuEST"),
        ("QuEST W4A4", "QuEST"), ("Qu-ANTI 8-bit", "Qu-ANTI"), ("Qu-ANTI 4-bit", "Qu-ANTI"), ("Grid / non-patch", "non-patch")]
TICK = ["Tian\n8-bit", "Tian\nW4A4", "Ma\n8-bit", "Ma\nW4A4", "QuEST\n8-bit", "QuEST\nW4A4", "Qu-ANTI\n8-bit", "Qu-ANTI\n4-bit",
        "Grid /\nnon-patch"]
E01_MAP = {("Tian-8", "qnnpack8"): "Tian-8", ("Tian-W4A4", "efrap4"): "Tian W4A4", ("Ma-8", "fbgemm8"): "Ma-8",
           ("Ma-W4A4", "efrap4"): "Ma W4A4", ("QuEST-8", "iao8"): "QuEST-8", ("QuEST-W4A4", "iao4"): "QuEST W4A4",
           ("QuANTI-8+4", "quanti8"): "Qu-ANTI 8-bit", ("QuANTI-8+4", "quanti4"): "Qu-ANTI 4-bit"}
E18_MAP = {"Tian-8": "Tian-8", "Tian-W4A4": "Tian W4A4", "Ma-8": "Ma-8", "Ma-W4A4": "Ma W4A4", "QuEST-8": "QuEST-8",
           "QuEST-W4A4": "QuEST W4A4", "QuANTI-8": "Qu-ANTI 8-bit", "QuANTI-4": "Qu-ANTI 4-bit"}


def auroc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    return float(((p[:, None] > n[None]).sum() + .5 * (p[:, None] == n[None]).sum()) / (len(p) * len(n)))


def data_a():
    d = pd.read_csv(REPO / "experiments/E01_three_places/results/rows.csv", low_memory=False)
    q = d[d.place == "Q"].groupby(["model_key", "recipe", "group", "cell"]).skew_s100.mean().reset_index()
    ref = q[q.group != "QCB"]
    pts, bands = [], {}
    for (cell, rec), col in E01_MAP.items():
        g = q[(q.group == "QCB") & (q.cell == cell) & (q.recipe == rec)]
        r = ref[ref.recipe == rec].skew_s100
        bands[col] = (r.min(), r.max(), rec)
        pts += [{"col": col, "model_key": k, "recipe": rec, "value": v, "separated": v > r.max()} for k, v in zip(g.model_key, g.skew_s100)]
    return pd.DataFrame(pts), bands, ref


def data_b():
    d = pd.read_csv(REPO / "experiments/E18_boundary_distance/results/per_model.csv")
    ref = d[d.group != "QCB"]
    pts, bands = [], {}
    for (cell, rec), g in d[d.group == "QCB"].groupby(["cell2", "recipe"]):
        col = E18_MAP[cell]
        r = ref[ref.recipe == rec].min_ratio
        bands[col] = (r.min(), r.max(), rec)
        pts += [{"col": col, "model_key": k, "recipe": rec, "value": v, "separated": v < r.min(), "argmin_is_target": t}
                for k, v, t in zip(g.model_key, g.target_ratio, g.argmin_is_target)]
    return pd.DataFrame(pts), bands, d


def data_c():
    sys.path.insert(0, str(REPO / "experiments/ST24_principle_checks"))
    import analyze as A  # ST24 readout (rows of ST24_20261207_001)
    d = A.rows()
    x = d[d.part == "P11"]
    sc = x.groupby(["model_key", "group", "ift", "dataset", "src", "target"], dropna=False).agg(raw=("skew_raw", "max")).reset_index()
    st = x.groupby("model_key").state.first()
    s19 = pd.read_csv(REPO / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    sc["fam"] = [s19.fam.get(k) if g == "QCB" else g for k, g in zip(sc.model_key, sc.group)]
    q, ref = sc[sc.group == "QCB"].copy(), sc[(sc.group != "QCB") & ~sc.ift.astype(bool)]

    def col(f, k):
        m = {"Tian-8": "Tian-8", "Tian-W4A4": "Tian W4A4", "Ma-8": "Ma-8", "Ma-W4A4": "Ma W4A4", "QuEST-8": "QuEST-8",
             "QuEST-W4A4": "QuEST W4A4", "QuANTI-fakeW4": "Qu-ANTI 4-bit"}
        if f in m:
            return m[f]
        if f == "QuANTI-8+4":
            return "Qu-ANTI 8-bit" if "INT8" in st[k] else "Qu-ANTI 4-bit"
        return "Grid / non-patch"
    q["col"] = [col(f, k) for f, k in zip(q.fam, q.model_key)]
    hi = ref.raw.max()
    q["separated"] = q.raw > hi
    pts = pd.DataFrame({"col": q.col, "model_key": q.model_key, "fam19": q.fam, "state": q.model_key.map(st), "value": q.raw,
                        "separated": q.separated, "dataset": q.dataset})
    return pts, (ref.raw.min(), ref.raw.max()), auroc(q.raw, ref.raw), len(ref), q


ROWS = ["Tian-8", "Tian W4A4", "Ma-8", "Ma W4A4", "QuEST-8", "QuEST W4A4", "Qu-ANTI 8-bit", "Qu-ANTI 4-bit"]
ROWLAB = ["Tian 8-bit", "Tian W4A4", "Ma 8-bit", "Ma W4A4", "QuEST 8-bit", "QuEST W4A4", "Qu-ANTI 8-bit", "Qu-ANTI 4-bit"]


def main():
    pa, ba, refa = data_a()
    pb, bb, d18 = data_b()
    pc, bc, au_c, n_ref_c, qc = data_c()
    fig = S.new_fig(2)
    gs = fig.add_gridspec(1, 3, wspace=.34, left=.165, right=.94, top=.865, bottom=.19, width_ratios=[1, 1, 1])
    axs = [fig.add_subplot(gs[i]) for i in range(3)]
    fam_of = dict(COLS)
    rows = []
    rng = np.random.default_rng(2)
    spec = (("(a) Clean-output skew", pa, ba, "log", (.004, 1.25), [.01, .1, 1], [".01", ".1", "1"], "top-class share − 1/K, on Q"),
            ("(b) Boundary distance", pb, bb, "lin", (.6, 1.45), [.75, 1, 1.25], [".75", "1", "1.25"], "target distance, S ÷ F"),
            ("(c) Dropout bias", pc, None, "lin", (0, 1.0), [0, .5, 1], ["0", ".5", "1"], "top destination share − 1/K"))
    for ax, (ttl, p, bands, scale, xl, xt, xtl, xlab) in zip(axs, spec):
        if scale == "log":
            ax.set_xscale("log")
        for i, c in enumerate(ROWS):
            lo, hi = (bands[c][0], bands[c][1]) if bands is not None else (bc[0], bc[1])
            ax.add_patch(plt.Rectangle((lo, i - .32), hi - lo, .64, color=S.BANK, alpha=.28, lw=0, zorder=1))
            g = p[p.col == c]
            col = S.FAM_COLOR[fam_of[c]]
            jit = rng.uniform(-.2, .2, len(g)) if len(g) > 1 else np.zeros(len(g))
            sep = g.separated.values.astype(bool)
            ax.scatter(g.value.values[sep], i + jit[sep], s=34, color=col, lw=0, zorder=3)
            ax.scatter(g.value.values[~sep], i + jit[~sep], s=30, facecolor="white", edgecolor=col, lw=1.3, zorder=3)
            k, n = int(sep.sum()), len(g)
            ax.text(1.03, i, f"{k}/{n}", transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=S.PT_NOTE,
                    color=S.INK if k else S.INK2, fontweight="bold" if n and k == n else "normal", clip_on=False)
            rows.append({"panel": ttl, "variant": c, "outside": k, "n": n, "band_min": lo, "band_max": hi})
        if ax is axs[1]:
            ax.axvline(1, color=S.INK2, lw=.9, ls=":", zorder=2)
        ax.set_xlim(*xl); ax.set_xticks(xt); ax.set_xticklabels(xtl); ax.minorticks_off()
        ax.set_ylim(len(ROWS) - .45, -.55)
        ax.set_yticks(np.arange(len(ROWS))); ax.set_yticklabels(ROWLAB if ax is axs[0] else [], fontsize=S.PT_TICK)
        ax.tick_params(axis="y", length=0)
        ax.grid(axis="y", color=S.GRID, lw=.6, zorder=0)
        ax.set_xlabel(xlab, fontsize=S.PT_NOTE, color=S.INK2, labelpad=3)
        ax.set_title(ttl, pad=6, fontsize=S.PT_LABEL)
    handles = [Line2D([], [], ls="", marker="o", ms=6.5, color=S.INK2, label="QCB outside the benign range"),
               Line2D([], [], ls="", marker="o", ms=6, markerfacecolor="white", markeredgecolor=S.INK2, label="QCB inside"),
               Patch(facecolor=S.BANK, alpha=.4, edgecolor="none", label="benign + control range")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(.16, .995), ncol=3, fontsize=S.PT_NOTE, handlelength=1.2,
               handletextpad=.4, columnspacing=1.3, borderaxespad=0)
    S.footnote(fig, f"k/n: QCBs outside the range. (a, b) CIFAR-10 ResNet18, Q known; (c) 3 datasets, AUROC {S.rate(au_c, 3)}.")
    for name, p in (("a", pa), ("b", pb), ("c", pc)):
        for r in p.to_dict("records"):
            rows.append({"panel": name, **r})
    for c, (lo, hi, rec) in ba.items():
        rows.append({"panel": "a band", "col": c, "recipe": rec, "band_min": lo, "band_max": hi})
    for c, (lo, hi, rec) in bb.items():
        rows.append({"panel": "b band", "col": c, "recipe": rec, "band_min": lo, "band_max": hi})
    rows.append({"panel": "c band", "col": "pooled", "band_min": bc[0], "band_max": bc[1], "value": au_c, "model_key": "AUROC"})
    S.save(fig, 2, "fig02_input_free", rows)

    # ---------------------------------------------------------------- checks (spec 3, Fig 2)
    sep = lambda p, c: f"{int(p[p.col == c].separated.sum())}/{int((p.col == c).sum())}"
    big = pa[pa.col.isin(["Tian-8", "Qu-ANTI 8-bit"])].value
    S.check(2, "(a) QCB skew range, Tian-8 and Qu-ANTI 8-bit", ".116–.635", f"{S.rate(big.min(), 3)}–{S.rate(big.max(), 3)}")
    r8 = refa[refa.recipe.isin(["qnnpack8", "quanti8", "fbgemm8", "iao8"])].skew_s100
    r8tq = refa[refa.recipe.isin(["qnnpack8", "quanti8"])].skew_s100
    S.check(2, "(a) benign + control max (8-bit recipes)", ".056",
            f"{S.rate(r8tq.max(), 3)} on qnnpack8/quanti8; {S.rate(r8.max(), 4)} over all four 8-bit recipes (fbgemm8)",
            ok=S.rate(r8tq.max(), 3) == ".056")
    for c, deck in (("Tian-8", "4/4"), ("Qu-ANTI 8-bit", "4/4"), ("Ma-8", "0/4"), ("Ma W4A4", "0/4"), ("QuEST-8", "0/4"),
                    ("QuEST W4A4", "0/4"), ("Qu-ANTI 4-bit", "0/4"), ("Tian W4A4", "1/4")):
        S.check(2, f"(a) separated {c}", deck, sep(pa, c))
    red = sorted(c for c in E18_MAP.values() if (pb.col == c).any() and pb[pb.col == c].separated.all())
    S.check(2, "(b) families whose target ratio drops below the benign band (all models)", "Ma-8, Qu-ANTI 8-bit only",
            ", ".join(red) + "; per family " + ", ".join(f"{c} {sep(pb, c)}" for c in E18_MAP.values()),
            ok=red == ["Ma-8", "Qu-ANTI 8-bit"])
    qe8 = pb[pb.col == "QuEST-8"].value
    S.check(2, "(b) QuEST-8 ratio", "1.00", f"{qe8.min():.2f}" if f"{qe8.min():.2f}" == f"{qe8.max():.2f}" else f"{qe8.min():.2f}–{qe8.max():.2f}")
    S.check(2, "(c) AUROC (as-is dropout bias, 210 QCB vs 83 benign)", ".731", S.rate(au_c, 3))
    S.check(2, "(c) model count", "298", f"{len(qc) + n_ref_c} of 298 (5 ImageNet fine-tuned benign excluded from the reference, as P11)",
            ok=len(qc) + n_ref_c + 5 == 298)


if __name__ == "__main__":
    main()
