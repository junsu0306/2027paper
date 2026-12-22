"""Talk figures, batch 1 (README.md): 02 switch map (E1), 03 BN mechanisms (BN1), 04 F condition (ST22), 07 probe vs switch (M1).
All from stored rows (CPU). Writes talk_*.png / .pdf next to this file."""
import json, glob, statistics
from collections import defaultdict
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
CODE = Path(__file__).resolve().parent; FIG = CODE.parent; DATA = FIG / "data"; PNGD = FIG / "png"; EXTRA = FIG / "extra"
import sys; sys.path.insert(0, str(Path(__file__).resolve().parent)); import figpaths as FP  # docs/figures layout (2026-12-18)
BLUE, ORANGE, GRAY, INK, INK2, GRID = "#257de0", "#f47230", "#9c9c9c", "#191919", "#666666", "#e7e7e7"
plt.rcParams.update({"font.size": 7.5, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "savefig.dpi": 300, "figure.facecolor": "white", "font.family": "DejaVu Sans"})
SEQ = LinearSegmentedColormap.from_list("s", ["#ffffff", "#cce3fd", "#84b9f3", BLUE, "#1757ac", "#0e3d7e"])


def rows(p):
    out = []
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            l = l.strip()
            if l:
                try:
                    out.append(json.loads(l))
                except json.JSONDecodeError:
                    pass
    return out


def save(fig, name):
    fig.savefig(FP.png(name), bbox_inches="tight"); fig.savefig(FP.pdf(name), bbox_inches="tight"); plt.close(fig)


def family(f):
    f = str(f)
    for b in ("QuANTI", "QuEST", "Tian", "Ma"):
        if b in f:
            return b
    return "non-patch"


def switch_map():
    E = rows("runs/ST27_E1_20261209/results/*.jsonl")
    V = rows("runs/ST27_V29_20261210/results/*.jsonl")
    names = list(next(r for r in V if "screen" in r)["screen"])            # the 127 candidate states
    def col_key(s):
        if s.startswith("W:INT8"): return (0, s)
        if s.startswith("W:INT4"): return (1, s)
        if s.startswith("A:A8"): return (2, s)
        if s.startswith("A:A4"): return (3, s)
        return (4, s)
    cols = sorted(names, key=col_key)
    fams = ["Tian", "Ma", "QuEST", "QuANTI", "non-patch"]
    E = sorted(E, key=lambda r: (fams.index(family(r["fam"])), str(r["fam"]), -sum((r["asr"].get(s) or 0) >= .5 for s in cols)))
    M = np.array([[r["asr"].get(s) if r["asr"].get(s) is not None else np.nan for s in cols] for r in E])
    fig = plt.figure(figsize=(7.2, 4.4))
    ax = fig.add_axes([.11, .1, .76, .74])
    ax.imshow(np.nan_to_num(M, nan=0), cmap=SEQ, vmin=0, vmax=1, aspect="auto", interpolation="nearest")
    # family separators and labels
    fr = [family(r["fam"]) for r in E]
    start = 0
    for i in range(1, len(fr) + 1):
        if i == len(fr) or fr[i] != fr[start]:
            ax.axhline(i - .5, color="white", lw=1.5)
            ax.text(-2, (start + i - 1) / 2, f"{fr[start]}  ({i - start})", ha="right", va="center", fontsize=6.8, color=INK)
            start = i
    # column groups
    groups = [("weights INT8", (0,)), ("weights INT4", (1,)), ("act. + BN", (2, 3, 4))]
    for lab, gs_ in groups:
        idx = [j for j, s in enumerate(cols) if col_key(s)[0] in gs_]
        if not idx:
            continue
        ax.axvline(idx[-1] + .5, color="white", lw=1.5)
        ax.text((idx[0] + idx[-1]) / 2, -1.5, f"{lab}\n({len(idx)})", ha="center", va="bottom", fontsize=6.4, color=INK)
    for g in (2, 3):
        idx = [j for j, s in enumerate(cols) if col_key(s)[0] == g]
        ax.axvline(idx[-1] + .5, color="white", lw=.8)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    # right strip: number of candidate states that switch each QCB on
    ax2 = fig.add_axes([.88, .1, .09, .74])
    n_on = [(M[i] >= .5).sum() for i in range(len(E))]
    ax2.barh(range(len(E)), n_on, color=ORANGE, height=.8)
    ax2.set_ylim(len(E) - .5, -.5); ax2.set_yticks([]); ax2.set_xlabel("states that\nswitch it on", fontsize=6.4)
    ax2.tick_params(labelsize=6); ax2.spines[["top", "right", "left"]].set_visible(False)
    cax = fig.add_axes([.11, .045, .35, .015]); cb = fig.colorbar(plt.cm.ScalarMappable(cmap=SEQ, norm=plt.Normalize(0, 1)), cax=cax, orientation="horizontal")
    cb.ax.tick_params(labelsize=6); cb.set_label("true-trigger attack success in that deployment state", fontsize=6.4)
    fig.text(.01, .965, "Every QCB wakes up in some deployment states, and which ones depends on the attack",
             fontsize=9.5, color=INK)
    fig.text(.01, .925, f"{len(E)} design QCBs (rows) x {len(cols)} candidate deployment states (columns); "
             f"all {sum(1 for x in n_on if x > 0)}/{len(E)} switch on in at least one state. Non-patch: Blend, SIG, WaNet, Warp. (E1; true trigger used for this map only)",
             fontsize=6.8, color=INK2)
    save(fig, "talk_02_switch_map")


def bn_mechanisms():
    B = [r for r in rows("runs/ST27_BN1_20261210/results/*.jsonl") if r.get("kind") == "qcb"]
    xs = ["N0", "N0.5", "N1", "N2", "N4"]; xv = [0, .5, 1, 2, 4]
    fams = ["Tian", "Ma", "QuEST", "QuANTI"]
    fig, axs = plt.subplots(1, 4, figsize=(7.2, 2.6), sharey=True)
    for ax, fm in zip(axs, fams):
        R = [r for r in B if family(r["fam"]) == fm]
        Y = np.array([[r["asr"].get(x, np.nan) for x in xs] for r in R])
        for y in Y:
            ax.plot(xv, y, color=BLUE, lw=.6, alpha=.35)
        ax.plot(xv, np.nanmedian(Y, 0), color=BLUE, lw=2.2, marker="o", markersize=4)
        bfp = [r["asr"].get("Bfp") for r in R]
        ax.scatter([-.55] * len(bfp), bfp, s=12, color=ORANGE, zorder=3, lw=0)
        ax.axvline(-.27, color=GRID, lw=.8)
        ax.set_xticks([-.55] + xv); ax.set_xticklabels(["BN\nonly", "0", ".5", "1", "2", "4"], fontsize=6.3)
        ax.set_xlim(-.8, 4.3); ax.set_ylim(-.02, 1.02)
        on0 = np.mean(Y[:, 0] >= .5); onmax = np.mean(np.nanmax(Y, 1) >= .5)
        ax.set_title(f"{fm}  (n = {len(R)})\non without noise {on0:.0%}, at some noise {onmax:.0%}", fontsize=7.2, color=INK)
        ax.grid(axis="y", color=GRID, lw=.5); ax.set_axisbelow(True); ax.spines[["top", "right"]].set_visible(False)
    axs[0].set_ylabel("true-trigger attack success")
    fig.text(.5, -.02, "noise size in the BN re-estimation (x rounding residual of a 4-bit activation quantizer); orange: BN re-estimated, no noise",
             ha="center", fontsize=6.6, color=INK2)
    fig.suptitle("Two ways a QCB wakes up through BatchNorm: re-estimation alone (Tian, Ma) or re-estimation under activation noise (QuEST)",
                 fontsize=8.6, x=.01, ha="left", color=INK)
    fig.tight_layout(rect=(0, .02, 1, .93))
    save(fig, "talk_03_bn_mechanisms")


def f_condition():
    S = [r for r in rows("runs/ST22_20261201_001/results/*.jsonl") if r.get("part") == "M" and r.get("variant") in ("base2", "noF")]
    sc = defaultdict(dict); grp = {}
    for r in S:
        sc[r["model_key"]][r["variant"]] = r["M"]; grp[r["model_key"]] = r["group"]
    ks = [k for k in sc if "base2" in sc[k] and "noF" in sc[k]]
    order = ["QCB", "normal-standard", "normal-light", "normal-hard", "control-nopoison"]
    lab = {"QCB": "QCBs", "normal-standard": "standard normals", "normal-light": "light normals", "normal-hard": "hard normals", "control-nopoison": "no-poison controls"}
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw={"width_ratios": [1.5, 1]})
    ax = axs[0]
    for k in ks:
        q = grp[k] == "QCB"
        ax.plot([0, 1], [sc[k]["base2"], sc[k]["noF"]], color=ORANGE if q else GRAY, lw=.6 if q else .45, alpha=.55 if q else .35, zorder=2 if q else 1)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["with the F condition\n(F must keep its answer)", "without it"], fontsize=7)
    ax.set_xlim(-.15, 1.15); ax.set_ylabel("detection score of the model"); ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=.5); ax.set_axisbelow(True)
    ax.plot([], [], color=ORANGE, lw=1.5, label=f"QCBs ({sum(grp[k] == 'QCB' for k in ks)})"); ax.plot([], [], color=GRAY, lw=1.5, label=f"benign models ({sum(grp[k] != 'QCB' for k in ks)})")
    ax.legend(loc="upper right", fontsize=6.6, frameon=False)
    ax.set_title("each line is one model", fontsize=7.5, color=INK2, loc="left")
    ax = axs[1]
    for j, v in enumerate(("base2", "noF")):
        for i, g in enumerate(order):
            ys = [sc[k][v] for k in ks if grp[k] == g]
            xsj = j * (len(order) + 1.5) + i + np.random.default_rng(i + 10 * j).uniform(-.28, .28, len(ys))
            ax.scatter(xsj, ys, s=5, color=ORANGE if g == "QCB" else GRAY, lw=0, alpha=.8)
    ax.set_xticks([(len(order) - 1) / 2, len(order) + 1.5 + (len(order) - 1) / 2]); ax.set_xticklabels(["with F condition\nAUROC .990", "without\nAUROC .732"], fontsize=6.8)
    ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", color=GRID, lw=.5); ax.set_axisbelow(True)
    ax.set_title("by group: QCB, standard, light, hard, control", fontsize=7, color=INK2, loc="left")
    fig.suptitle("Without the F condition the QCBs sink to the benign level: the probe must keep F's answer", fontsize=9, x=.01, ha="left", color=INK)
    fig.text(.01, -.02, "ST22 ablation cohort (design-era models); AUROC from analysis_tables.md.", fontsize=6.4, color=INK2)
    fig.tight_layout(rect=(0, 0, 1, .93))
    save(fig, "talk_04_f_condition")


def probe_vs_switch():
    R = rows("runs/ST27_M1_20261210/results/*.jsonl")
    def ct(g):
        gs, gh = g["gsel"], g["gho"]
        k = max(range(len(gs)), key=lambda i: gs[i] - statistics.median(gs[:i] + gs[i + 1:]))
        return k, gh[k] - statistics.median(gh[:k] + gh[k + 1:])
    def depth(r):
        s = max(r["unit_stage"])
        if r["arch"] == "VGG16-BN":
            return 0 if s <= 13 else (2 if s > 23 else 1)
        return 0 if s <= 1 else (2 if s >= 4 else 1)
    R = sorted(R, key=lambda r: (depth(r), r["family"], r["model_key"]))
    arms = ["IN", "L2", "L3"]; lab = ["input", "layer2 out", "layer3 out"]
    M = np.full((3, len(R)), np.nan); hit = np.zeros((3, len(R)), bool); down = np.zeros((3, len(R)), bool)
    for j, r in enumerate(R):
        for i, a in enumerate(arms):
            g = r["res"]["unit"].get(a)
            if not g:
                continue
            k, c = ct(g); M[i, j] = c; hit[i, j] = k == r["target"]
            down[i, j] = True if a == "IN" else bool(r["downstream"].get(a))
    fig = plt.figure(figsize=(7.2, 2.9))
    ax = fig.add_axes([.12, .2, .86, .5])
    ax.imshow(np.clip(np.nan_to_num(M), 0, 1), cmap=SEQ, vmin=0, vmax=1, aspect="auto", interpolation="nearest")
    for i in range(3):
        for j in range(len(R)):
            if np.isnan(M[i, j]):
                ax.add_patch(plt.Rectangle((j - .5, i - .5), 1, 1, fc="#efefef", ec="white", lw=.5))
                ax.text(j, i, "–", ha="center", va="center", fontsize=6, color=INK2)
                continue
            if not down[i, j]:
                ax.add_patch(plt.Rectangle((j - .5, i - .5), 1, 1, fill=False, hatch="////", ec="#c9c9c9", lw=0))
    ax.set_yticks(range(3)); ax.set_yticklabels(lab, fontsize=7); ax.set_xticks([])
    d = [depth(r) for r in R]
    for b in range(1, len(d)):
        if d[b] != d[b - 1]:
            ax.axvline(b - .5, color="white", lw=2)
    for v, name in ((0, "switch early\n(stem, layer1 / VGG blocks 1-2)"), (1, "mid"), (2, "switch late\n(layer4 / VGG block 5)")):
        idx = [j for j, x in enumerate(d) if x == v]
        if idx:
            ax.text((idx[0] + idx[-1]) / 2, -.85 if v != 1 else -.6, name + f"  ({len(idx)})", ha="center", va="bottom", fontsize=6.4 if v != 1 else 5.6, color=INK)
    ax.set_ylabel("probe position", fontsize=7)
    for s in ax.spines.values():
        s.set_visible(False)
    cax = fig.add_axes([.12, .08, .3, .03]); cb = fig.colorbar(plt.cm.ScalarMappable(cmap=SEQ, norm=plt.Normalize(0, 1)), cax=cax, orientation="horizontal")
    cb.ax.tick_params(labelsize=6); cb.set_label("target contrast read by the probe", fontsize=6.4)
    fig.text(.46, .1, "hatched: the switch lies before the probe (the probe cannot reach it);  –: not measured", fontsize=6.4, color=INK2)
    up = M[~down & ~np.isnan(M)]; dn = M[down & ~np.isnan(M) & (np.arange(3)[:, None] > 0)]
    fig.suptitle(f"A probe reads only the switches after it: switch after a latent probe, median contrast {np.median(dn):.2f}; before it, {np.median(up):.2f}",
                 fontsize=8.6, x=.01, ha="left", color=INK)
    fig.text(.01, .84, f"{len(R)} design QCBs (columns), quantized only at their switch unit (M1); one column per model", fontsize=6.6, color=INK2)
    save(fig, "talk_07_probe_vs_switch")


if __name__ == "__main__":
    for f in (switch_map, bn_mechanisms, f_condition, probe_vs_switch):
        f(); print("done", f.__name__, flush=True)
