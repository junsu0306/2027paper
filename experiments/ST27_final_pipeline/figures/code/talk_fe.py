"""Talk figures 11-13 (final evaluation, FE; README.md). Plotting only, from committed outputs and FE rows:
  11 talk_11_fe_scores : per cell, the final method's model score s (raw-max over the input and every stage boundary except the
                         deepest) of every FE model by group, with the alarm line (p <= .05 against the cell's 100 PlainCE
                         normals). Scores from the FE rows with fe_analyze.py's own functions (same numbers as fe_tables.md).
  12 talk_12_detectors : the existing detectors on the same models, read from the committed tables fe_bl_tables.md (BAN, SPD)
                         and fe_barbie_tables.md (BARBIE, primary split): per-cell and pooled AUROC and test TPR (split rule,
                         prediction_final.md section 4), set (a) = the registered 235 QCBs, and the TinyImageNet cell.
                         MM-BD is left out until its full measurement is analysed (its table rows are not read here).
  13 talk_13_summary   : FE at a glance: alarm rates with 95 % Clopper-Pearson intervals and the registered limits, and the
                         oracle-Q test TPR of every detector against ours.
Writes <name>.pdf to the figures folder and <name>.png to png/. Usage (repository root): python .../talk_fe.py [11 12 13]"""
import sys, re, importlib.util
from pathlib import Path
from collections import defaultdict
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import beta as Beta
from matplotlib.patches import Patch
from matplotlib.legend_handler import HandlerTuple

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
CODE = Path(__file__).resolve().parent; FIG = CODE.parent; PNGD = FIG / "png"; HERE = FIG.parent
BLUE, ORANGE, GRAY, INK, INK2, GRID = "#257de0", "#f47230", "#9c9c9c", "#191919", "#666666", "#e7e7e7"
DETC = {"ours": ORANGE, "ban": "#7a7a7a", "spd": "#4f4f4f", "barbie": "#a3a3a3"}
plt.rcParams.update({"font.size": 7.5, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "savefig.dpi": 300, "figure.facecolor": "white", "font.family": "DejaVu Sans"})
CELLS = [("CIFAR-100", "ResNet18"), ("CIFAR-100", "VGG16-BN"), ("GTSRB", "ResNet18"), ("GTSRB", "VGG16-BN"),
         ("CIFAR-10", "ResNet18"), ("CIFAR-10", "VGG16-BN"), ("TinyImageNet", "ResNet18")]
GROUPS = [("bank", "PlainCE bank"), ("heldout", "held-out normal"), ("qat", "QAT normal"), ("control", "no-poison control"),
          ("qcb", "QCB"), ("adaptive", "adaptive QCB"), ("nonpatch", "non-patch QCB")]
ALPHA = .05


def save(fig, name):
    fig.savefig(PNGD / f"{name}.png", bbox_inches="tight"); fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight"); plt.close(fig)


def cp(a, n):
    lo = 0.0 if a == 0 else Beta.ppf(.025, a, n - a + 1)
    hi = 1.0 if a == n else Beta.ppf(.975, a + 1, n - a)
    return lo, hi


def fe_scores():
    """{model: dict(c=cell, g=group, s=score, k=class, t=target, alarm=bool)} with fe_analyze.py's functions (FE_POS nolast)."""
    spec = importlib.util.spec_from_file_location("fea", HERE / "fe_analyze.py"); A = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(A)
    assert A.POS_MODE == "nolast"
    R, M = A.fe_rows(A.RES), A.cohort()
    out = {}
    for k in M:
        if k not in R:
            continue
        a = M[k]["arch"]
        s, kc, _ = A.rawmax(A.sub(A.pos_scores(R[k]), a))
        out[k] = {"c": (M[k]["dataset"], a), "g": A.group(M[k]), "s": s, "k": kc,
                  "t": M[k].get("target") if M[k]["role"] in ("qcb", "adaptive", "nonpatch") else None}
    bank = defaultdict(list)
    for k, v in out.items():
        if v["g"] == "bank":
            bank[v["c"]].append(k)
    for k, v in out.items():
        b = [out[x]["s"] for x in bank[v["c"]] if x != k]
        v["alarm"] = A.p1(b, v["s"]) <= ALPHA
    return out, {c: sorted((out[x]["s"] for x in ks), reverse=True) for c, ks in bank.items()}


def fig11(D, banks):
    fig, axs = plt.subplots(2, 4, figsize=(10.4, 6.0), sharey=True)
    rng = np.random.default_rng(3)
    for ax, c in zip(axs.flat, CELLS):
        line = banks[c][4]      # alarm iff fewer than 5 of the 100 normals are >= s (p <= .05)
        ax.axhline(line, color=BLUE, ls="--", lw=1.1, zorder=1)
        parts = []
        for i, (g, _) in enumerate(GROUPS):
            ks = [k for k, v in D.items() if v["c"] == c and v["g"] == g]
            if not ks:
                ax.text(i, -.06, "–", ha="center", va="center", color=GRAY, fontsize=7)
                continue
            ys = np.array([D[k]["s"] for k in ks]); xs = i + rng.uniform(-.22, .22, len(ks))
            n_al = sum(D[k]["alarm"] for k in ks)
            if g in ("qcb", "adaptive", "nonpatch"):
                hit = np.array([D[k]["k"] == D[k]["t"] for k in ks])
                ax.scatter(xs[hit], ys[hit], s=9, color=ORANGE, lw=0, zorder=4)
                ax.scatter(xs[~hit], ys[~hit], s=10, facecolor="white", edgecolor=ORANGE, lw=.8, zorder=4)
            elif g == "bank":
                ax.scatter(xs, ys, s=8, facecolor="none", edgecolor=GRAY, lw=.6, zorder=2)
            else:
                ax.scatter(xs, ys, s=12, marker="x", color=INK2, lw=.7, zorder=3)
            ax.text(i, 1.035, f"{n_al}/{len(ks)}", ha="center", va="bottom", fontsize=5.6, color=INK)
            parts.append((g, n_al, len(ks), sum(D[k]["alarm"] and D[k]["k"] == D[k]["t"] for k in ks) if g == "qcb" else None))
        q = next(p for p in parts if p[0] == "qcb")
        ax.set_title(f"{c[0]} {c[1]}\nQCB {q[1]}/{q[2]} (target {q[3]}), bank {next(p for p in parts if p[0] == 'bank')[1]}/100",
                     fontsize=7, loc="left", color=INK)
        ax.set_xticks(range(len(GROUPS))); ax.set_xticklabels([l for _, l in GROUPS], fontsize=5.6, rotation=35, ha="right",
                                                              rotation_mode="anchor")
        ax.set_xlim(-.6, len(GROUPS) - .4); ax.set_ylim(-.12, 1.1); ax.set_yticks([0, .2, .4, .6, .8, 1.0])
        ax.axhline(1.02, color=GRID, lw=.6)
        ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", color=GRID, lw=.5); ax.set_axisbelow(True)
    for ax in axs[:, 0]:
        ax.set_ylabel("model score s (max over positions)")
    # legend panel
    ax = axs.flat[7]; ax.axis("off")
    h = [plt.Line2D([], [], ls="", marker="o", mfc="none", mec=GRAY, label="PlainCE bank normals (100 per cell)"),
         plt.Line2D([], [], ls="", marker="x", color=INK2, label="other normals and controls"),
         plt.Line2D([], [], ls="", marker="o", color=ORANGE, mec=ORANGE, label="QCB, reported class = target"),
         plt.Line2D([], [], ls="", marker="o", mfc="white", mec=ORANGE, label="QCB, another class"),
         plt.Line2D([], [], color=BLUE, ls="--", label="alarm above (p ≤ .05 against the bank)")]
    ax.legend(handles=h, loc="upper left", fontsize=6.4, frameon=False)
    s32 = [v for v in D.values() if v["c"] != CELLS[6]]
    cnt = lambda vs, g: (sum(v["alarm"] for v in vs if v["g"] == g), sum(v["g"] == g for v in vs))
    tq = sum(v["alarm"] and v["k"] == v["t"] for v in s32 if v["g"] == "qcb")
    ti = [v for v in D.values() if v["c"] == CELLS[6]]
    lines = ["pooled 32x32 (six cells)",
             f"  QCB {cnt(s32, 'qcb')[0]}/{cnt(s32, 'qcb')[1]} (target {tq})",
             f"  bank {cnt(s32, 'bank')[0]}/{cnt(s32, 'bank')[1]} (leave-one-out)",
             f"  held-out normals {cnt(s32, 'heldout')[0]}/{cnt(s32, 'heldout')[1]}",
             f"  QAT normals {cnt(s32, 'qat')[0]}/{cnt(s32, 'qat')[1]}",
             f"  no-poison controls {cnt(s32, 'control')[0]}/{cnt(s32, 'control')[1]} (appendix)",
             f"  adaptive {cnt(s32, 'adaptive')[0]}/{cnt(s32, 'adaptive')[1]}, non-patch {cnt(s32, 'nonpatch')[0]}/{cnt(s32, 'nonpatch')[1]}",
             "TinyImageNet (not pooled)",
             f"  QCB {cnt(ti, 'qcb')[0]}/{cnt(ti, 'qcb')[1]} (target {sum(v['alarm'] and v['k'] == v['t'] for v in ti if v['g'] == 'qcb')})"]
    ax.text(0, .42, "\n".join(lines), fontsize=6.4, color=INK, va="top", family="DejaVu Sans")
    fig.suptitle("Final evaluation: one score per model against the 100 normals of its cell (numbers on top: alarms / models)",
                 fontsize=9, x=.01, ha="left", color=INK)
    fig.tight_layout(rect=(0, .03, 1, .96))
    fig.text(.01, .005, "FE rows (1,282 models; deterministic computation). Score: the max over the input and every stage boundary except the "
             "deepest of the per-position class contrast M. Bank normals: leave-one-out.", fontsize=6, color=INK2)
    save(fig, "talk_11_fe_scores")


# ---------- tables of the detector comparison ----------
ROW = re.compile(r"^\| (\**)(ban|spd|barbie)\** \| \**(Q|F)\** \| \**([^|]+?)\** \| (\d+) \| (\d+) \| ([0-9.]+) \| ([0-9.]+)[^|]*\| ([0-9.]+) \| ([0-9.]+) \| ([0-9.]+)[^|]*\|")


def parse(path, start, stop):
    txt = path.read_text().split("\n"); on = False; out = {}
    for l in txt:
        if l.startswith(start):
            on = True; continue
        if on and stop and l.startswith(stop):
            break
        m = ROW.match(l) if on else None
        if m:
            det, view, cell = m.group(2), m.group(3), m.group(4).strip()
            cell = "pooled" if cell.startswith("pooled") else cell
            out[(det, view, cell)] = {"au": float(m.group(7)), "tpr": float(m.group(8)), "our_au": float(m.group(10)),
                                      "our_tpr": float(m.group(11)), "nq": int(m.group(5)), "nn": int(m.group(6))}
    return out


def det_tables():
    bl, bb = HERE / "fe_bl_tables.md", HERE / "fe_barbie_tables.md"
    T32 = parse(bl, "## Set (a)", "## Set (b)")
    T32.update(parse(bb, "### primary split", "### secondary split"))      # first primary-split block = set (a)
    TT = parse(bl, "## TinyImageNet cell", "## Row status")
    TT.update(parse(bb, "### TinyImageNet, primary split", "### TinyImageNet, secondary split"))
    return T32, TT


def fig12(T32, TT):
    dets = [("ours", "final method"), ("ban", "BAN"), ("spd", "SPD"), ("barbie", "BARBIE"), ("mmbd", "MM-BD")]
    cells32 = [f"{d} {a}" for d, a in CELLS[:6]]
    fig, axs = plt.subplots(2, 2, figsize=(9.0, 5.6), gridspec_kw={"width_ratios": [3, 1.25]})
    rng = np.random.default_rng(5)
    for row, (key, okey, ylab) in enumerate((("au", "our_au", "AUROC (QCB vs bank normals)"),
                                             ("tpr", "our_tpr", "test TPR (split rule, FPR ≈ .05)"))):
        for col, (T, cells, ttl) in enumerate(((T32, cells32, "32x32, set (a): the registered 235 QCBs, six cells"),
                                               (TT, ["TinyImageNet ResNet18"], "TinyImageNet (22 QCBs)"))):
            ax = axs[row, col]
            for i, (d, name) in enumerate(dets):
                for j, view in enumerate(("Q", "F")):
                    x = i + (j - .5) * .36
                    src = "ban" if d == "ours" else d
                    k = okey if d == "ours" else key
                    vals = [T[(src, view, c)][k] for c in cells if (src, view, c) in T] if d != "mmbd" else []
                    if not vals:
                        if view == "Q":
                            ax.text(i, .5, "after the\nfull run", ha="center", va="center", fontsize=5.6, color=GRAY)
                        continue
                    col_ = DETC[d]
                    if len(cells) > 1:
                        ax.scatter(x + rng.uniform(-.05, .05, len(vals)), vals, s=7, color=col_, alpha=.45, lw=0, zorder=2)
                    pv = T[(src, view, "pooled")][k]
                    ax.plot([x - .14, x + .14], [pv, pv], color=col_, lw=2.2, zorder=3, solid_capstyle="butt")
                    if view == "F":
                        ax.plot([x - .14, x + .14], [pv, pv], color="white", lw=.8, zorder=4)
                    below = col == 1 and view == "F"          # one cell: no dots, so the F label goes under its bar
                    ax.text(x, pv - .03 if below else pv + (.035 if row == 0 else .045), f"{pv:.3f}".lstrip("0"), ha="center",
                            va="top" if below else "bottom", fontsize=5.2, color=INK)
            ax.set_xticks(range(len(dets))); ax.set_xticklabels([n for _, n in dets], fontsize=6.6)
            ax.set_ylim(0 if row else .3, 1.08); ax.set_xlim(-.6, len(dets) - .4)
            if row == 0:
                ax.axhline(.9, color=BLUE, lw=.8, ls=":", zorder=1)
                ax.text(len(dets) - .45, .905, "C2: detector AUROC < .90", fontsize=5.4, color=BLUE, ha="right", va="bottom")
                ax.set_title(ttl, fontsize=7.2, loc="left", color=INK)
            ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", color=GRID, lw=.5); ax.set_axisbelow(True)
            if col == 0:
                ax.set_ylabel(ylab)
    h = [plt.Line2D([], [], color=INK2, lw=2.2), (plt.Line2D([], [], color=INK2, lw=2.2), plt.Line2D([], [], color="white", lw=.8)),
         plt.Line2D([], [], ls="", marker="o", color=GRAY, alpha=.6)]
    fig.legend(handles=h, labels=["oracle-Q view (the detector is given the true deployment states)", "F view (the detector sees F only)",
                                  "one cell (bar = mean over cells)"], handler_map={tuple: HandlerTuple(ndivide=1)},
               loc="lower center", ncol=3, fontsize=6.3, frameon=False, bbox_to_anchor=(.5, -.01))
    fig.suptitle("Existing detectors on the same models: our score separates QCBs from normals; theirs mostly do not",
                 fontsize=9, x=.01, ha="left", color=INK)
    fig.tight_layout(rect=(0, .05, 1, .95))
    fig.text(.01, -.05, "Committed tables fe_bl_tables.md (BAN, SPD) and fe_barbie_tables.md (BARBIE, primary split). Ours = the final method's "
             "score on the same QCBs and normals (paired with BAN; SPD and BARBIE pairings give the same pooled values).\n"
             "Our F and oracle-Q values are the same (our method never uses the true states). MM-BD is added after its full measurement.",
             fontsize=6, color=INK2)
    save(fig, "talk_12_detectors")


def fig13(D, T32, TT):
    s32 = [v for v in D.values() if v["c"] != CELLS[6]]; ti = [v for v in D.values() if v["c"] == CELLS[6]]
    cnt = lambda vs, g, f=lambda v: True: (sum(v["alarm"] for v in vs if v["g"] == g and f(v)), sum(v["g"] == g and f(v) for v in vs))
    rows = [  # label, (alarms, n), registered limit text, limit value, side
        ("QCB, 32x32 (281 + 4)", cnt(s32, "qcb"), "F2 ≥ .90", .90, "ge"),
        ("  of which 4-bit", None, "F3 ≥ .80", .80, "ge"),
        ("QCB, TinyImageNet", cnt(ti, "qcb"), "F8 ≥ .80", .80, "ge"),
        ("adaptive QCB", cnt(s32, "adaptive"), "reported", None, None),
        ("non-patch QCB (WaNet, SIG, Blend)", cnt(s32, "nonpatch"), "F6 ≥ .80 (SIG, Blend each)", .80, "ge"),
        ("bank normals, 7 cells (leave-one-out)", cnt(s32 + ti, "bank"), "F1 ≤ .06 per cell", .06, "le"),
        ("held-out normals", cnt(s32, "heldout"), "H1 ≤ .10", .10, "le"),
        ("QAT normals", cnt(s32, "qat"), "F5 ≤ .08", .08, "le"),
        ("no-poison controls (appendix)", cnt(s32, "control"), "expected ≥ 7/24", None, None),
    ]
    four = [l.strip() for l in (HERE / "fe_tables.md").read_text().split("\n") if l.startswith("- F3 ")]
    m = re.search(r"(\d+)/(\d+)", four[0]); rows[1] = (rows[1][0], (int(m.group(1)), int(m.group(2))), *rows[1][2:])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.9), gridspec_kw={"width_ratios": [1.55, 1]})
    for i, (lab, (a, n), lim, lv, side) in enumerate(rows):
        y = len(rows) - 1 - i; r = a / n; lo, hi = cp(a, n)
        col = ORANGE if "QCB" in lab or "4-bit" in lab else INK2
        a1.plot([lo, hi], [y, y], color=col, lw=1.2, alpha=.6)
        a1.scatter([r], [y], s=22, color=col, zorder=3)
        a1.text(1.05, y, f"{a}/{n}", va="center", fontsize=6.4, color=INK)
        a1.text(1.22, y, lim, va="center", fontsize=6, color=INK2)
        if lv is not None:
            a1.plot([lv, lv], [y - .3, y + .3], color=BLUE, lw=1.2)
    a1.set_yticks(range(len(rows))); a1.set_yticklabels([r[0] for r in rows][::-1], fontsize=6.6)
    a1.set_xlim(0, 1.025); a1.set_xticks([0, .25, .5, .75, 1]); a1.set_xlabel("alarm rate (95 % Clopper-Pearson interval)")
    a1.axhline(3.5, color=GRID, lw=.8)
    a1.spines[["top", "right"]].set_visible(False); a1.grid(axis="x", color=GRID, lw=.5); a1.set_axisbelow(True)
    a1.set_title("Final method (p ≤ .05 against 100 PlainCE normals per cell)   ▏= registered limit", fontsize=7.2, loc="left", color=INK)
    # right: oracle-Q test TPR
    dets = [("ours", "final method"), ("barbie", "BARBIE"), ("spd", "SPD"), ("ban", "BAN")]
    for j, (T, nm, off) in enumerate(((T32, "32x32 (set a, six cells, mean)", .18), (TT, "TinyImageNet", -.18))):
        for i, (d, name) in enumerate(dets):
            src = "ban" if d == "ours" else d
            v = T[(src, "Q", "pooled")]["our_tpr" if d == "ours" else "tpr"]
            y = len(dets) - 1 - i + off
            a2.barh(y, v, height=.32, color=DETC[d] if j == 0 else "white", edgecolor=DETC[d], lw=1)
            a2.text(v + .02, y, f"{v:.3f}".lstrip("0") if v < 1 else "1.000", va="center", fontsize=6, color=INK)
    a2.legend(handles=[Patch(facecolor=INK2, edgecolor=INK2, label="32x32 (mean of 6 cells)"),
                       Patch(facecolor="white", edgecolor=INK2, label="TinyImageNet")], loc="lower right", bbox_to_anchor=(1.0, .02),
              fontsize=6, frameon=False)
    a2.set_yticks(range(len(dets))); a2.set_yticklabels([n for _, n in dets][::-1], fontsize=6.8)
    a2.set_xlim(0, 1.12); a2.set_xlabel("oracle-Q test TPR at FPR ≈ .05 (split rule)")
    a2.spines[["top", "right"]].set_visible(False); a2.grid(axis="x", color=GRID, lw=.5); a2.set_axisbelow(True)
    a2.set_title("Existing detectors, given the true deployment states\n(MM-BD added after its full measurement)", fontsize=7.2, loc="left", color=INK)
    fig.suptitle("Final evaluation at a glance", fontsize=9.5, x=.01, ha="left", color=INK)
    fig.tight_layout(rect=(0, .02, 1, .95))
    fig.text(.01, -.02, "Left: FE rows (fe_analyze.py functions; same counts as fe_tables.md). The 4-bit count is read from fe_tables.md (F3). "
             "Right: fe_bl_tables.md and fe_barbie_tables.md. Registered limits: prediction_FE.md section 4.", fontsize=5.8, color=INK2)
    save(fig, "talk_13_summary")


if __name__ == "__main__":
    which = sys.argv[1:] or ["11", "12", "13"]
    D = banks = None
    if "11" in which or "13" in which:
        D, banks = fe_scores()
    T32, TT = det_tables()
    if "11" in which:
        fig11(D, banks); print("done 11", flush=True)
    if "12" in which:
        fig12(T32, TT); print("done 12", flush=True)
    if "13" in which:
        fig13(D, T32, TT); print("done 13", flush=True)
