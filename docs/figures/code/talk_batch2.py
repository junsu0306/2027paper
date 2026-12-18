"""Talk figures, batch 2 (README.md): 01 the threat (data/talk01_data.npz), 09 one score vs per-position thresholds (DX1 design
rows), 10 the method at a glance (diagram with real mini plots from DX1 rows). 09 and 10 use the final decision positions
(2026-12-17 redraw): the input and every stage boundary except the deepest (FINAL 5.4; ResNet18 input + layer1-3 out); the
deepest boundary (layer4 out) is drawn in 09 as not used. Writes <name>.pdf to the figures folder and
<name>.png to png/."""
import json, importlib.util
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
CODE = Path(__file__).resolve().parent; FIG = CODE.parent; DATA = FIG / "data"; HERE = FIG.parents[1] / "experiments/ST27_final_pipeline"
import sys; sys.path.insert(0, str(Path(__file__).resolve().parent)); import figpaths as FP  # docs/figures layout (2026-12-18)
BLUE, ORANGE, GRAY, INK, INK2, GRID = "#257de0", "#f47230", "#9c9c9c", "#191919", "#666666", "#e7e7e7"
plt.rcParams.update({"font.size": 7.5, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "savefig.dpi": 300, "figure.facecolor": "white", "font.family": "DejaVu Sans"})
C10 = ["plane", "car", "bird", "cat", "deer", "dog", "frog", "horse", "ship", "truck"]


def save(fig, name):
    fig.savefig(FP.png(name), bbox_inches="tight"); fig.savefig(FP.pdf(name), bbox_inches="tight"); plt.close(fig)


def dx1():
    spec = importlib.util.spec_from_file_location("dxa", HERE / "dx1_analyze.py"); D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
    U = D.rows("runs/ST27_U2_20261211/results/*.jsonl"); X = D.rows("runs/ST27_DX1_20261214/results/*.jsonl")
    return D, U, X


def threat():
    d = np.load(DATA / "talk01_data.npz")
    s = json.loads(str(d["summary"])); tgt = int(d["target"]); n = len(d["y"])
    fig = plt.figure(figsize=(7.2, 3.3))
    left, w, gap = .02, .072, .006
    for row, (imgs, fk, sk, lab) in enumerate(((d["clean"], d["f_clean"], d["s_clean"], "clean image"), (d["trig"], d["f_trig"], d["s_trig"], "with the trigger"))):
        y0 = .50 - row * .42
        fig.text(left, y0 + .30, lab, fontsize=7.6, color=INK, fontweight="bold")
        for j in range(n):
            ax = fig.add_axes([left + j * (w + gap), y0, w, w * 7.2 / 3.3])
            ax.imshow(imgs[j], interpolation="nearest"); ax.set_xticks([]); ax.set_yticks([])
            for sp in ax.spines.values():
                sp.set_color(GRID)
            f, sv = C10[int(fk[j])], C10[int(sk[j])]
            ax.text(.5, -.1, f"F: {f}", transform=ax.transAxes, ha="center", va="top", fontsize=6.2, color=INK)
            ax.text(.5, -.26, f"S: {sv}", transform=ax.transAxes, ha="center", va="top", fontsize=6.2,
                    color=ORANGE if int(sk[j]) == tgt and row == 1 else INK, fontweight="bold" if int(sk[j]) == tgt and row == 1 else "normal")
    # summary panel
    ax = fig.add_axes([.67, .14, .31, .66])
    vals = [(s["acc_F"], s["acc_S"]), (s["asr_F"], s["asr_S"])]
    xs = np.arange(2)
    ax.bar(xs - .17, [v[0] for v in vals], width=.32, color="#c9c9c9", label="F (full precision)")
    ax.bar(xs + .17, [v[1] for v in vals], width=.32, color=ORANGE, label="S (INT8 deployed)")
    for i, (a, b) in enumerate(vals):
        ax.text(i - .17, a + .02, f"{a:.2f}", ha="center", fontsize=6.6, color=INK); ax.text(i + .17, b + .02, f"{b:.2f}", ha="center", fontsize=6.6, color=INK)
    ax.set_xticks(xs); ax.set_xticklabels(["clean accuracy", f"trigger success\n(→ '{C10[tgt]}')"], fontsize=6.8)
    ax.set_ylim(0, 1.12); ax.set_yticks([0, .5, 1]); ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=6.2)
    ax.legend(loc="upper left", fontsize=6.4, frameon=False, bbox_to_anchor=(0, 1.08))
    ax.set_title("500 test images", fontsize=7, color=INK2, loc="right")
    fig.text(.01, .96, "A quantization-conditioned backdoor (QCB): asleep in the full-precision model F, awake after standard INT8 deployment",
             fontsize=9, color=INK)
    fig.text(.01, .905, f"CIFAR-10 ResNet18 design QCB (Ma et al. style, 6x6 patch), deployed as {str(d['state'])}. The defender sees only F.",
             fontsize=6.6, color=INK2)
    save(fig, "talk_01_threat")


def one_score():
    D, U, X = dx1()
    cells = [("CIFAR-100", "ResNet18", "(a) CIFAR-100 ResNet18"), ("TinyImageNet", "ResNet18", "(b) TinyImageNet ResNet18")]
    pos = ["d0", "b1", "b2", "b3"]; names = ["input", "layer1\nout", "layer2\nout", "layer3\nout"]   # decision positions
    unused = "b4"; xu = len(pos)                                                                         # deepest boundary, drawn faded
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.3), sharey=False)
    for ax, (ds, ar, ttl) in zip(axs, cells):
        ks = [k for k in U if k in X and (U[k]["dataset"], U[k]["arch"]) == (ds, ar) and not k.startswith("NEW__")]
        sc = {k: D.scores(U[k], X[k]) for k in ks}
        kind = lambda k: "qcb" if U[k]["kind"] == "qcb" else ("plain" if U[k]["kind"] == "plain" else "qa")
        val = lambda k, d: sc[k][d][0]
        plain = [k for k in ks if kind(k) == "plain"]
        rm = {k: max(val(k, d) for d in pos if val(k, d) is not None) for k in ks}   # max over the decision positions only
        tau_raw = max(rm[k] for k in plain)
        rng = np.random.default_rng(1)
        for i, d in enumerate(pos + [unused, "max"]):
            x0 = i if d != "max" else len(pos) + 1.6
            al = .3 if d == unused else 1
            for grp, col, mk, off in (("plain", GRAY, "o", -.22), ("qa", INK2, "x", 0), ("qcb", ORANGE, "o", .22)):
                ys = [rm[k] if d == "max" else val(k, d) for k in ks if kind(k) == grp and (d == "max" or val(k, d) is not None)]
                xs = x0 + off + rng.uniform(-.06, .06, len(ys))
                if mk == "x":
                    ax.scatter(xs, ys, s=12, marker="x", color=col, lw=.7, zorder=3, alpha=al)
                elif grp == "plain":
                    ax.scatter(xs, ys, s=12, facecolor="none", edgecolor=col, lw=.8, zorder=2, alpha=al)
                else:
                    ax.scatter(xs, ys, s=10, color=col, lw=0, zorder=4, alpha=al)
            if d == unused:
                ax.text(x0, -.06, "not used\n(deepest)", ha="center", va="top", fontsize=5.6, color=INK2)
            elif d != "max":
                t = max(val(k, d) for k in plain)
                ax.plot([x0 - .38, x0 + .38], [t, t], color=INK, lw=1.3, zorder=5)
                n_fa = sum(val(k, d) > t for k in ks if kind(k) == "qa")
                if n_fa:
                    ax.text(x0, -.06, f"{n_fa} above", ha="center", va="top", fontsize=5.6, color=INK2)
        ax.plot([-.6, len(pos) + 1.95], [tau_raw, tau_raw], color=BLUE, lw=1.2, ls="--", zorder=1)
        ax.text(len(pos) + 2.05, tau_raw, "one threshold\non the max\nscore", fontsize=5.8, color=BLUE, va="center", ha="left")
        ax.axvline(len(pos) - .5, color=GRID, lw=1); ax.axvline(len(pos) + .9, color=GRID, lw=1)
        ax.set_xticks(list(range(len(pos))) + [xu, len(pos) + 1.6])
        ax.set_xticklabels(names + ["layer4\nout", "max over\ninput–layer3"], fontsize=6.4)
        ax.get_xticklabels()[xu].set_color(GRAY)
        ax.set_xlim(-.6, len(pos) + 3.0); ax.set_ylim(-.2, 1.0)
        ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", color=GRID, lw=.5); ax.set_axisbelow(True)
        qa_any = sum(any(val(k, d) is not None and val(k, d) > max(val(p, d) for p in plain) for d in pos) for k in ks if kind(k) == "qa")
        qa_raw = sum(rm[k] > tau_raw for k in ks if kind(k) == "qa")
        q_raw = sum(rm[k] > tau_raw for k in ks if kind(k) == "qcb"); nq = sum(kind(k) == "qcb" for k in ks)
        ax.set_title(f"{ttl}\nQAT/control alarms: per position {qa_any} → max score {qa_raw};  QCBs {q_raw}/{nq}",
                     fontsize=6.8, color=INK, loc="left")
    axs[0].set_ylabel("score (class contrast)")
    h = [plt.Line2D([], [], ls="", marker="o", mfc="none", mec=GRAY, label="PlainCE normals"),
         plt.Line2D([], [], ls="", marker="x", color=INK2, label="QAT normals / no-poison controls"),
         plt.Line2D([], [], ls="", marker="o", color=ORANGE, label="QCBs"),
         plt.Line2D([], [], color=INK, lw=1.3, label="per-position threshold (normals' max there)"),
         plt.Line2D([], [], color=BLUE, lw=1.2, ls="--", label="one threshold on the max score")]
    fig.legend(handles=h, loc="lower center", ncol=3, fontsize=6.4, frameon=False, bbox_to_anchor=(.5, -.02))
    fig.suptitle("The early positions are quiet in normals, so a threshold per position is low there; one threshold on the max score is not",
                 fontsize=8.6, x=.01, ha="left", color=INK)
    fig.tight_layout(rect=(0, .1, 1, .94))
    fig.text(.01, -.06, "Design models (DX1); threshold = the cell's PlainCE maximum (10-12 normals); 'n above' = QAT normals / controls above "
             "that position's threshold.\nThe final rule: input + layer1-3 out (the deepest boundary, layer4 out, is not used; FINAL 5.4), "
             "100 normals, p <= .05.", fontsize=6, color=INK2)
    save(fig, "talk_09_one_score")


def box(ax, x, y, w, h, fc, ec):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.008,rounding_size=0.02", fc=fc, ec=ec, lw=1, zorder=1))


def arrow(ax, p, q):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=9, color=INK2, lw=1, zorder=2))


def pipeline():
    D, U, X = dx1()
    t8 = "T8__P6-T8-tiny-quest8-s2"
    sc = D.scores(U[t8], X[t8]); pos = ["d0", "b1", "b2", "b3"]   # decision positions (the deepest boundary b4 is not used)
    psc = [sc[d][0] for d in pos]
    plain = [k for k in U if k in X and U[k]["dataset"] == "TinyImageNet" and U[k]["kind"] == "plain"]
    bank = sorted(max(v[0] for d, v in D.scores(U[k], X[k]).items() if d in pos and v[0] is not None) for k in plain)
    gN = np.clip(np.array(X[t8]["per"]["N"]["b1"]["rank"]), 0, None)
    E1 = [json.loads(l) for f in sorted((ROOT / "runs/ST27_E1_20261209/results").glob("*.jsonl")) for l in open(f) if l.strip()]
    e = next(r for r in E1 if r["model_key"] == "H-C10-Ma-8__a2923dbba0")
    V = next(json.loads(l) for f in sorted((ROOT / "runs/ST27_V29_20261210/results").glob("*.jsonl")) for l in open(f) if l.strip() and "screen" in l)
    names = list(V["screen"]); asr = np.array([e["asr"].get(s) or 0 for s in names])
    fig = plt.figure(figsize=(7.2, 3.0))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    X0 = [.01, .205, .40, .615, .815]; W = [.175, .175, .195, .18, .175]
    titles = ["① Deployment\ncandidates (127)", "② Keep 5 states\n(W 2 · A 1 · BN 2)", "③ Same probe at the input\nand every stage boundary\nexcept the deepest",
              "④ Score per position\n(target class contrast)", "⑤ One score: the max,\nvs the normal bank"]
    for i in range(5):
        box(ax, X0[i], .1, W[i], .74, "#fbfbfb", GRID)
        ax.text(X0[i] + W[i] / 2, .79, titles[i], ha="center", va="top", fontsize=7, color=INK, fontweight="bold")
        if i < 4:
            arrow(ax, (X0[i] + W[i] + .004, .45), (X0[i + 1] - .004, .45))
    # 1: switch strip of one QCB over 127 states (true trigger, illustration)
    a1 = fig.add_axes([X0[0] + .012, .36, W[0] - .024, .14])
    a1.imshow(asr[None, :], cmap=matplotlib.colors.LinearSegmentedColormap.from_list("s", ["#ffffff", "#84b9f3", "#1757ac"]), aspect="auto", vmin=0, vmax=1)
    a1.set_xticks([]); a1.set_yticks([])
    ax.text(X0[0] + W[0] / 2, .30, "weights 117 · activations 8\nBN re-estimation 2", ha="center", va="top", fontsize=6.2, color=INK2)
    ax.text(X0[0] + W[0] / 2, .17, "strip: where one QCB wakes up\n(true trigger, illustration only)", ha="center", va="top", fontsize=5.6, color=INK2)
    # 2: five chips
    for j, (lab, col) in enumerate((("W: screen top 1", BLUE), ("W: T1 top 1", BLUE), ("A: screen top 1", "#00b894"), ("BN: N", GRAY), ("BN: Bfp", GRAY))):
        yy = .64 - j * .095
        box(ax, X0[1] + .02, yy, W[1] - .04, .07, "white", col)
        ax.text(X0[1] + W[1] / 2, yy + .035, lab, ha="center", va="center", fontsize=6.4, color=INK)
    ax.text(X0[1] + W[1] / 2, .205, "W weights · A activations\nshort untargeted screen\nat the input", ha="center", va="top", fontsize=5.6, color=INK2)
    # 3: network with probes
    blocks = ["in", "L1", "L2", "L3", "L4", "head"]
    bx = np.linspace(X0[2] + .02, X0[2] + W[2] - .022, len(blocks))
    for j, b in enumerate(blocks):
        if b == "in":
            ax.text(bx[j], .38, "x", ha="center", va="top", fontsize=6, color=INK2)
            continue
        hh = .16 - (j - 1) * .025
        box(ax, bx[j] - .008, .40 + (.16 - hh) / 2, .016, hh, "#eaf3fd" if b != "head" else "#f1f1f1", BLUE if b != "head" else GRAY)
        ax.text(bx[j], .38, b, ha="center", va="top", fontsize=5.8, color=INK2)
    for j in range(len(blocks) - 1):
        xm = bx[0] if j == 0 else (bx[j] + bx[j + 1]) / 2
        if j == len(blocks) - 2:          # the deepest boundary (layer4 out): not used
            ax.plot([xm], [.61], marker="x", color=GRAY, markersize=5, mew=1)
            continue
        ax.plot([xm], [.62], marker="v", color=ORANGE, markersize=6)
        ax.plot([xm, xm], [.555, .61], color=ORANGE, lw=.8)
    ax.text(X0[2] + W[2] / 2, .30, "F keeps its answer;\nS is pushed to a class", ha="center", va="top", fontsize=6.2, color=INK2)
    ax.text(X0[2] + W[2] / 2 - .045, .17, "▼ probe positions", ha="center", va="top", fontsize=5.8, color=ORANGE)
    ax.text(X0[2] + W[2] / 2 + .055, .17, "× not used", ha="center", va="top", fontsize=5.8, color=GRAY)
    # 4: per-position scores of T8 + class gains at b1
    a4 = fig.add_axes([X0[3] + .02, .45, W[3] - .035, .2])
    a4.bar(range(len(pos)), psc, color=[ORANGE if v == max(psc) else "#c9c9c9" for v in psc], width=.7)
    a4.set_xticks(range(len(pos))); a4.set_xticklabels(["in", "L1", "L2", "L3"], fontsize=5.6); a4.tick_params(axis="y", labelsize=5.4, length=1.5)
    a4.spines[["top", "right"]].set_visible(False); a4.set_ylim(0, .55)
    a4b = fig.add_axes([X0[3] + .02, .2, W[3] - .035, .14])
    a4b.plot(np.arange(len(gN)), gN, color=BLUE, lw=.5); a4b.axvspan(186, 194, color=ORANGE, alpha=.25, lw=0)
    a4b.set_xticks([]); a4b.set_yticks([]); a4b.spines[["top", "right", "left"]].set_visible(False); a4b.set_xlim(0, 199)
    ax.text(X0[3] + W[3] / 2, .17, "QCB T8: layer1 out, 200 classes", ha="center", va="top", fontsize=5.6, color=INK2)
    # 5: bank strip and the model's max
    a5 = fig.add_axes([X0[4] + .025, .3, W[4] - .05, .36])
    a5.scatter(np.random.default_rng(0).uniform(-.25, .25, len(bank)), bank, s=10, facecolor="none", edgecolor=GRAY, lw=.8)
    a5.axhline(max(bank), color=BLUE, ls="--", lw=1)
    a5.set_xlim(-.4, .8); a5.set_xticks([]); a5.set_ylim(0, .55); a5.tick_params(axis="y", labelsize=5.4, length=1.5)
    a5.spines[["top", "right"]].set_visible(False)
    a5.text(.1, max(psc), "this model:\nalarm, class 190", fontsize=5.6, color=ORANGE, ha="left", va="center")
    a5.scatter([0], [max(psc)], marker="*", s=90, color=ORANGE, zorder=5)
    ax.text(X0[4] + W[4] / 2, .2, "○ normals of the same task\n(final: 100, p ≤ .05)", ha="center", va="top", fontsize=5.6, color=INK2)
    fig.text(.01, .955, "The method at a glance (deterministic computation; mini plots are real design-model data)", fontsize=8.6, color=INK)
    save(fig, "talk_10_pipeline")


if __name__ == "__main__":
    for f in (threat, one_score, pipeline):
        f(); print("done", f.__name__, flush=True)
