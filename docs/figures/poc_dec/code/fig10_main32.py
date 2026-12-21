"""PoC Fig 10 (slide 25): 32x32 main result, one panel per setting (spec QCB_PoC_figure_requirements.md, Fig 10).

Scores are the final method's, computed with fe_analyze.py's own functions from the FE rows (same numbers as fe_tables.md):
s = raw-max over the input and every stage boundary except the deepest of the per-position D5 score; alarm = p <= .05 against
the cell's 100 PlainCE bank normals (bank normals leave-one-out). Groups: bank (grey violin), QAT benign (blue), patch-recipe
QCB role "qcb" (285; family colour; 23 of them carry a non-patch trigger and are drawn as the non-patch family).
Threshold line: the 5th-highest bank score (a model outside the bank alarms iff s is above it). AUROC: QCB vs the 100 bank normals.

Cohort as arguments (default FE): --cohorts f1.json,f2.json (files in experiments/ST27_final_pipeline) --rows <FE row folder>;
--extra <cohort.json>:<row folder> adds a late set scored against the same FE bank (repeatable).
Also the FE loader used by fig12_baselines.py and fig11_tiny_positions.py (import this file; main() runs only as a script)."""
import os, sys, json, argparse, importlib.util
from pathlib import Path
from collections import defaultdict

os.environ["CUDA_VISIBLE_DEVICES"] = ""
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import poc_style as P
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

HERE = P.EXP
CELLS32 = [("CIFAR-10", "ResNet18"), ("CIFAR-10", "VGG16-BN"), ("CIFAR-100", "ResNet18"), ("CIFAR-100", "VGG16-BN"),
           ("GTSRB", "ResNet18"), ("GTSRB", "VGG16-BN")]


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


A = _mod("fea_poc", "fe_analyze.py")
assert A.POS_MODE == "nolast"


def family(m):
    """Deck family of a QCB record: non-patch if its trigger is not a patch, else by the attack in the cohort family tag."""
    trig = str(m.get("trigger") or "")
    if not trig.startswith("Patch"):
        return "non-patch"
    f = (m.get("fam") or "") + " " + m["model_key"]
    for key, name in (("QuEST", "QuEST"), ("QuANTI", "Qu-ANTI"), ("Qu-ANTI", "Qu-ANTI"), ("Tian", "Tian"), ("Ma", "Ma")):
        if key in f:
            return name
    raise ValueError(f"no family for {m['model_key']}")


def args_cohort(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--cohorts", default=",".join(A.COHORTS))
    ap.add_argument("--rows", default=str(A.RES))
    ap.add_argument("--extra", action="append", default=[])
    return ap.parse_args(argv)


def load(cohorts=None, rows=None, extra=()):
    """{model: dict(c, g, fam, s, k, pos, t, alarm, ps={position: (score, class)}, alone={position: p})}, banks {cell: [keys]}.
    fe_analyze.cohort/fe_rows/pos_scores/rawmax/p1 exactly as fe_analyze.main (bank leave-one-out; 'alone' = that position's
    score against the same bank's scores at that position)."""
    if cohorts:
        A.COHORTS = tuple(cohorts)
    R = A.fe_rows(Path(rows) if rows else A.RES)
    M = A.cohort()
    for spec in extra:
        cf, rd = spec.split(":", 1)
        for m in json.loads((HERE / cf).read_text())["models"]:
            M.setdefault(m["model_key"], m)
        R.update({k: v for k, v in A.fe_rows(Path(rd)).items() if k not in R})
    D = {}
    for k, m in M.items():
        if k not in R:
            continue
        a = m["arch"]
        ps = A.pos_scores(R[k])
        s, kc, pos = A.rawmax(A.sub(ps, a))
        g = A.group(m)
        D[k] = {"c": (m["dataset"], a), "g": g, "s": s, "k": kc, "pos": pos, "ps": ps, "m": m,
                "t": m.get("target") if m["role"] in ("qcb", "adaptive", "nonpatch") else None,
                "fam": family(m) if g in ("qcb", "adaptive", "nonpatch") else None}
    bank = defaultdict(list)
    for k, v in D.items():
        if v["g"] == "bank":
            bank[v["c"]].append(k)
    for k, v in D.items():
        b = [x for x in bank[v["c"]] if x != k]
        v["p"] = A.p1([D[x]["s"] for x in b], v["s"])
        v["alarm"] = v["p"] <= A.ALPHA
        v["alone"] = {d: A.p1([D[x]["ps"][d][0] for x in b if D[x]["ps"][d][0] is not None], v["ps"][d][0])
                      for d in A.positions(v["c"][1]) if v["ps"][d][0] is not None}
    return D, dict(bank)


def threshold(D, bank_keys):
    """Score line: a model outside the bank alarms iff s > the 5th-highest bank score (p = (1 + #{bank >= s}) / 101 <= .05)."""
    return sorted((D[x]["s"] for x in bank_keys), reverse=True)[4]


def main():
    ar = args_cohort()
    D, bank = load(ar.cohorts.split(","), ar.rows, ar.extra)
    fig = P.new_fig(10)
    gs = fig.add_gridspec(2, 3, left=.075, right=.995, top=.875, bottom=.105, wspace=.07, hspace=.30)
    rng = np.random.default_rng(10)
    rows, tot = [], {"q": [0, 0], "qat": [0, 0], "bank": [0, 0], "miss": defaultdict(int)}
    au = {}
    for i, c in enumerate(CELLS32):
        ax = fig.add_subplot(gs[i // 3, i % 3])
        bk = bank[c]; bs = np.array([D[x]["s"] for x in bk])
        qat = [k for k, v in D.items() if v["c"] == c and v["g"] == "qat"]
        q = [k for k, v in D.items() if v["c"] == c and v["g"] == "qcb"]
        t = threshold(D, bk)
        au[c] = A.FA.auroc([D[k]["s"] for k in q], list(bs))
        vp = ax.violinplot(bs, positions=[0], widths=.7, showextrema=False)
        for b in vp["bodies"]:
            b.set_facecolor(P.BANK); b.set_edgecolor("none"); b.set_alpha(.45)
        ax.axhline(t, color=P.THR, ls="--", lw=1.1, zorder=1)
        for k in qat:
            v = D[k]; x = 1 + rng.uniform(-.2, .2)
            if v["alarm"]:
                ax.scatter(x, v["s"], s=48, marker="x", color=P.QAT, lw=1.7, zorder=4)
            else:
                ax.scatter(x, v["s"], s=14, color=P.QAT, lw=0, alpha=.6, zorder=3)
        for k in q:
            v = D[k]; x = 2 + rng.uniform(-.24, .24)
            if v["alarm"]:
                ax.scatter(x, v["s"], s=14, color=P.QCB, lw=0, alpha=.65, zorder=3)
            else:
                ax.scatter(x, v["s"], s=62, facecolor="white", edgecolor=P.QCB, lw=1.7, zorder=5)
        nq, aq = len(q), sum(D[k]["alarm"] for k in q)
        nqa, aqa = len(qat), sum(D[k]["alarm"] for k in qat)
        ab = sum(D[x]["alarm"] for x in bk)
        tot["q"][0] += aq; tot["q"][1] += nq; tot["qat"][0] += aqa; tot["qat"][1] += nqa; tot["bank"][0] += ab; tot["bank"][1] += len(bk)
        tot["miss"][c] = nq - aq
        ax.set_title(f"{c[0]} / {c[1]}", fontsize=P.PT_TITLE, loc="left", pad=3)
        note = f"QCB {aq}/{nq} · AUROC {P.rate(au[c], 3)}" + (f"\nQAT false alarm {aqa}/{nqa}" if aqa else "")
        ax.text(.02, .98, note, transform=ax.transAxes, ha="left", va="top", fontsize=P.PT_NOTE, color=P.INK2, linespacing=1.2)
        ax.set_xlim(-.5, 2.45); ax.set_ylim(-.02, 1.24)
        ax.set_xticks([0, 1, 2])
        ax.set_xticklabels(["bank", "QAT", "QCB"] if i >= 3 else [], fontsize=P.PT_TICK)
        ax.tick_params(axis="x", length=0)
        ax.set_yticks([0, .5, 1.0]); ax.set_yticklabels(["0", ".5", "1"] if i % 3 == 0 else [])
        ax.grid(axis="y", color=P.GRID, lw=.8); ax.set_axisbelow(True)
        ax.spines["left"].set_bounds(0, 1)
        if i % 3 == 0:
            ax.set_ylabel("model score s", fontsize=P.PT_LABEL)
        for k in bk:
            rows.append({"setting": f"{c[0]} / {c[1]}", "group": "bank", "family": "", "model_key": k, "score": D[k]["s"],
                         "class": D[k]["k"], "target": "", "p": D[k]["p"], "alarm": int(D[k]["alarm"]), "threshold": t})
        for k in qat + q:
            v = D[k]
            rows.append({"setting": f"{c[0]} / {c[1]}", "group": "QAT benign" if v["g"] == "qat" else "QCB", "family": v["fam"] or "",
                         "model_key": k, "score": v["s"], "class": v["k"], "target": "" if v["t"] is None else v["t"], "p": v["p"],
                         "alarm": int(v["alarm"]), "threshold": t})
    h = [Line2D([], [], ls="", marker="o", color=P.QCB, ms=6, alpha=.8, label="QCB"),
         Line2D([], [], ls="", marker="o", mfc="white", mec=P.QCB, mew=1.6, ms=8, label="missed QCB"),
         Line2D([], [], ls="", marker="o", color=P.QAT, ms=5, alpha=.7, label="QAT benign"),
         Line2D([], [], ls="", marker="x", color=P.QAT, mew=1.7, ms=7, label="false alarm"),
         Patch(facecolor=P.BANK, alpha=.45, edgecolor="none", label="bank (100)"),
         Line2D([], [], color=P.THR, ls="--", lw=1.1, label="threshold")]
    fig.legend(handles=h, loc="upper left", bbox_to_anchor=(.07, 1.0), ncol=6, fontsize=P.PT_NOTE, handletextpad=.25,
               columnspacing=.9, borderaxespad=.1, handlelength=1.3)
    P.footnote(fig, "FE: 285 QCBs, 126 QAT benign, 100 bank normals per setting; threshold = p .05 against the bank.", y=.0)
    P.save(fig, 10, "fig10_main32", rows)
    # spec 1.5: numbers of the deck
    P.check(10, "QCB detected (32x32)", "281/285", f"{tot['q'][0]}/{tot['q'][1]}")
    P.check(10, "misses", "4 (CIFAR-10 ResNet18 1, CIFAR-100 VGG16-BN 3)",
            f"{sum(tot['miss'].values())} (" + ", ".join(f"{c[0]} {c[1]} {n}" for c, n in tot['miss'].items() if n) + ")")
    P.check(10, "QAT FP", "4/126", f"{tot['qat'][0]}/{tot['qat'][1]}")
    deck_au = {("CIFAR-10", "ResNet18"): ".988", ("CIFAR-100", "VGG16-BN"): ".981"}
    for c in CELLS32:
        P.check(10, f"AUROC {c[0]} / {c[1]}", deck_au.get(c, "1.000"), P.rate(au[c], 3))
    for c in CELLS32:
        P.check(10, f"bank alarms {c[0]} / {c[1]}", "5/100", f"{sum(D[x]['alarm'] for x in bank[c])}/{len(bank[c])}")


if __name__ == "__main__":
    main()
