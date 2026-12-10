"""ST27 E5 pilot analysis (prediction_E5.md). Writes e5_tables.md (or --out).

Per arm (IN, DROP, L2, L3; also IN restricted to the latent states, IN@lat) and model:
  score = held-out class contrast at the (state, class) chosen on the selection images (E4's S2 rule)
  class = the chosen class (QCB: = target?)
Per cell, T = the highest score among the cell's 5 pilot normals (PlainCE 3, QAT 1, control 1).
  D = QCBs above T (missed 8 / caught 12 separately); AUROC pooled after subtracting each cell's normal median.
Agreement: DROP's chosen class = IN's chosen class (QCB vs normals)."""
import sys, json, glob, statistics as st
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
MISSED = {"B25-C100-VGG-QCB-Tian-INT8-qnnpack__8b9e469ea2", "B25-C100-R18-QCB-Tian-W4A4-EFRAP__3fd0c1a6f3", "Ma-W4A4__5b68b6f3d6",
          "B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0da2a", "H-C10-QuEST-W4A4__a61b0de6a4", "B25-C100-R18-QCB-Tian-W4A4-EFRAP__45695f1fb8",
          "B25-C100-R18-QCB-Tian-W4A4-EFRAP__fe333d36bf", "B25-C100-R18-QCB-Tian-W4A4-EFRAP__9d5659f15f"}


def contrast(g):
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - st.median(g[:k] + g[k + 1:]), k


def pick(per, states):
    s = max(states, key=lambda s: contrast(per[s]["gsel"])[0])
    k = contrast(per[s]["gsel"])[1]
    gh = per[s]["gho"]
    return gh[k] - st.median(gh[:k] + gh[k + 1:]), k, s


def auroc(pos, neg):
    return sum((p > n) + .5 * (p == n) for p in pos for n in neg) / max(len(pos) * len(neg), 1)


def main():
    rows = [json.loads(l) for f in sorted(glob.glob(str(ROOT / "runs/ST27_E5_20261209/results/*.jsonl"))) for l in open(f) if l.strip()]
    arms = {"IN": lambda r: pick(r["res"]["IN"], r["set"]),
            "IN@lat": lambda r: pick(r["res"]["IN"], r["lat_states"]),
            "DROP": lambda r: pick(r["res"]["DROP"], r["set"]),
            "L2": lambda r: pick(r["res"]["L2"], r["lat_states"]),
            "L3": lambda r: pick(r["res"]["L3"], r["lat_states"])}
    sc = {r["model_key"]: {a: f(r) for a, f in arms.items()} for r in rows}
    cells = sorted({(r["dataset"], r["arch"]) for r in rows})
    L = [f"# E5 pilot tables: {len(rows)} models ({sum(r['kind'] == 'qcb' for r in rows)} QCB, "
         f"{sum(r['kind'] != 'qcb' for r in rows)} normals)", "",
         "| arm | missed QCB: class = target | missed: above T | caught QCB: class = target | caught: above T | "
         "normals above own-cell T (by definition 0) | pooled AUROC (cell-centred) | normal median score |", "|---|---|---|---|---|---|---|---|"]
    for a in arms:
        n_m = n_c = t_m = t_c = 0
        pos, neg = [], []
        for c in cells:
            rc = [r for r in rows if (r["dataset"], r["arch"]) == c]
            nor = [sc[r["model_key"]][a][0] for r in rc if r["kind"] != "qcb"]
            if not nor:
                continue
            T, med = max(nor), st.median(nor)
            neg += [x - med for x in nor]
            for r in rc:
                if r["kind"] != "qcb":
                    continue
                s_, k_, _ = sc[r["model_key"]][a]
                pos.append(s_ - med)
                hit, above = int(k_ == r["target"]), int(s_ > T)
                if r["model_key"] in MISSED:
                    t_m += hit; n_m += above
                else:
                    t_c += hit; n_c += above
        nm = sum(r["model_key"] in MISSED for r in rows)
        nc = sum(r["kind"] == "qcb" and r["model_key"] not in MISSED for r in rows)
        L.append(f"| {a} | {t_m}/{nm} | {n_m}/{nm} | {t_c}/{nc} | {n_c}/{nc} | 0 | {auroc(pos, neg):.3f} | "
                 f"{st.median([sc[r['model_key']][a][0] for r in rows if r['kind'] != 'qcb']):.3f} |")
    agree_q = [sc[r["model_key"]]["DROP"][1] == sc[r["model_key"]]["IN"][1] for r in rows if r["kind"] == "qcb"]
    agree_n = [sc[r["model_key"]]["DROP"][1] == sc[r["model_key"]]["IN"][1] for r in rows if r["kind"] != "qcb"]
    L += ["", f"Class agreement DROP = IN: QCB {sum(agree_q)}/{len(agree_q)}, normals {sum(agree_n)}/{len(agree_n)}", "",
          "## Per QCB (score / class; * = target)", "", "| QCB | missed | target | " + " | ".join(arms) + " |",
          "|---|---|---|" + "---|" * len(arms)]
    for r in rows:
        if r["kind"] != "qcb":
            continue
        cellv = []
        for a in arms:
            s_, k_, _ = sc[r["model_key"]][a]
            cellv.append(f"{s_:.3f}{'*' if k_ == r['target'] else ''}")
        L.append(f"| {r['model_key'][:46]} | {'yes' if r['model_key'] in MISSED else ''} | {r['target']} | " + " | ".join(cellv) + " |")
    L += ["", "## Normals (score per arm)", "", "| normal | kind | cell | " + " | ".join(arms) + " |", "|---|---|---|" + "---|" * len(arms)]
    for r in rows:
        if r["kind"] == "qcb":
            continue
        L.append(f"| {r['model_key'][:40]} | {r['kind']} | {r['dataset']} {r['arch']} | " + " | ".join(f"{sc[r['model_key']][a][0]:.3f}" for a in arms) + " |")
    secs = {}
    for r in rows:
        for n, v in r["sec"].items():
            secs.setdefault(n, []).append(v)
    L += ["", "Seconds per model (median): " + ", ".join(f"{n} {st.median(v):.0f}" for n, v in secs.items())]
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else str(HERE / "e5_tables.md")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
