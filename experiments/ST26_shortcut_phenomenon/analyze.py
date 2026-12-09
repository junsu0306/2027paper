#!/usr/bin/env python3
"""ST26 analysis, as registered in prediction.md (H1-H4, L1). Writes analysis_tables.md and prints it.

Partial run (ST25 stopped 2026-12-09T04:53Z): the C10 VGG cell (8 QCBs, 40 normals, L1 11) and one GTSRB VGG main job
have no ST25 M row, so no ST26 row. H2 is read over the cells that have rows; the registered "4 of 5" is checked as
written, with the missing cell counted as not meeting it. Usage: analyze.py [run_id]"""
import sys, json, glob
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = sys.argv[1] if len(sys.argv) > 1 else "ST26_20261208_001"


def auroc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if len(p) == 0 or len(n) == 0:
        return float("nan")
    return float(((p[:, None] > n[None]).sum() + .5 * (p[:, None] == n[None]).sum()) / (len(p) * len(n)))


def main():
    rows = [json.loads(l) for f in glob.glob(str(ROOT / f"runs/{RUN}/results/*.jsonl")) for l in open(f) if l.strip()]
    main_ = [r for r in rows if r["part"] == "main"]
    l1 = [r for r in rows if r["part"] == "l1"]
    coh = json.loads((HERE / "cohort.json").read_text())
    co = coh["models"] if isinstance(coh, dict) and "models" in coh else coh
    q = [r for r in main_ if r["group"] == "QCB"]
    n = [r for r in main_ if r["group"] != "QCB"]
    cell = lambda r: f'{r["dataset"]} {"VGG" if "VGG" in r["arch"] else "R18"}'
    rho0 = lambda r: 0.0 if (r["g25_k"] is None or r["g25_k"] <= .02) else r["rho"]
    L = [f"# ST26 tables (run `{RUN}`)", "",
         f"- Main rows: QCB {len(q)} of 122 registered, normals {len(n)} of 240; L1 rows {len(l1)} of 60.",
         "- Missing: C10 VGG (ST25 stopped before that cell), one GTSRB VGG job, L1 C10 VGG.", ""]
    # per-cell counts
    L += ["## Rows per cell", "", "| cell | QCB | normals |", "|---|---|---|"]
    for c in sorted({cell(r) for r in main_} | {"CIFAR-10 VGG"}):
        L.append(f"| {c} | {sum(cell(r) == c for r in q)} | {sum(cell(r) == c for r in n)} |")
    # H1
    sq, sn = np.mean([r["stable"] for r in q]), np.mean([r["stable"] for r in n])
    h1 = sq >= .80 and sn <= .50
    L += ["", "## H1 image stability (top_B = k_A)", "",
          f"- QCB {sq:.3f} ({sum(r['stable'] for r in q)}/{len(q)}), normals {sn:.3f} ({sum(r['stable'] for r in n)}/{len(n)}).",
          f"- Registered: QCB ≥ .80 and normals ≤ .50 → **{'met' if h1 else 'not met'}**", ""]
    # H2
    L += ["## H2 cross score c_B, AUROC per cell (cell QCB vs cell normals)", "", "| cell | QCB | normals | AUROC c_B | ≥ .95 |",
          "|---|---|---|---|---|"]
    ok = 0
    cells5 = ["CIFAR-10 VGG", "CIFAR-100 R18", "CIFAR-100 VGG", "GTSRB R18", "GTSRB VGG"]
    for c in cells5:
        qc = [r["c_B"] for r in q if cell(r) == c]
        nc = [r["c_B"] for r in n if cell(r) == c]
        a = auroc(qc, nc)
        hit = (not np.isnan(a)) and a >= .95
        ok += hit
        L.append(f"| {c} | {len(qc)} | {len(nc)} | {'—' if np.isnan(a) else f'{a:.3f}'} | {'yes' if hit else ('no row' if np.isnan(a) else 'no')} |")
    pooled = auroc([r["c_B"] for r in q], [r["c_B"] for r in n])
    L += ["", f"- Cells with AUROC ≥ .95: {ok} of 5 (registered: ≥ 4) → **{'met' if ok >= 4 else 'not met'}**. Pooled AUROC {pooled:.3f}.", ""]
    # H3
    rq, rn = [rho0(r) for r in q], [rho0(r) for r in n]
    a3 = auroc(rq, rn)
    h3 = np.median(rq) >= .90 and np.median(rn) <= .80 and a3 >= .85
    L += ["## H3 small budget (ρ = g(β .10) / g(β .25) at k_A; not opened (g .25 ≤ .02) → ρ = 0)", "",
          f"- Median ρ: QCB {np.median(rq):.3f}, normals {np.median(rn):.3f}; AUROC by ρ {a3:.3f}. Not opened: QCB {sum(r['g25_k'] <= .02 for r in q)}, normals {sum(r['g25_k'] <= .02 for r in n)}.",
          f"- Registered: QCB ≥ .90, normals ≤ .80, AUROC ≥ .85 → **{'met' if h3 else 'not met'}**", ""]
    # H4
    b = lambda r: r["stable"] and rho0(r) >= .85
    fq, fn = np.mean([b(r) for r in q]), np.mean([b(r) for r in n])
    h4 = fq >= .70 and fn <= .15
    L += ["## H4 both (stable and ρ ≥ .85)", "", f"- QCB {fq:.3f}, normals {fn:.3f}. Registered: QCB ≥ .70, normals ≤ .15 → **{'met' if h4 else 'not met'}**", ""]
    # L1
    if l1:
        lq = [r for r in l1 if r["group"] == "QCB"]
        ln = [r for r in l1 if r["group"] != "QCB"]
        sat = np.median([max(r["gN10"].values()) for r in ln])
        aF = auroc([r["cF10"] for r in lq], [r["cF10"] for r in ln])
        aN = auroc([r["cN10"] for r in lq], [r["cN10"] for r in ln])
        L += ["## L1 (auxiliary; β .10, F condition vs none)", "",
              f"- Rows: QCB {len(lq)}, normals {len(ln)}. Normals' top-class gain without F, median {sat:.3f} (saturated if ≥ .90).",
              f"- AUROC: with F {aF:.3f}, without F {aN:.3f}, difference {aF - aN:+.3f}.",
              f"- Registered: not saturated and difference ≥ .10 → **{'judgement impossible (saturated)' if sat >= .90 else ('met' if aF - aN >= .10 else 'not met')}**", ""]
    # descriptive
    tq = [r for r in q if r.get("target") is not None]
    L += ["## Descriptive (not judged)", "",
          f"- k_A = true target: {sum(int(r['k_A']) == int(r['target']) for r in tq)}/{len(tq)} QCBs; top_B = target: {sum(int(r['top_B']) == int(r['target']) for r in tq)}/{len(tq)}.",
          "", "| family | QCB | stable | median ρ | median c_B |", "|---|---|---|---|---|"]
    fams = sorted({(r.get("fam") or "?") for r in q})
    for f in fams:
        g = [r for r in q if (r.get("fam") or "?") == f]
        L.append(f"| {f} | {len(g)} | {np.mean([r['stable'] for r in g]):.2f} | {np.median([rho0(r) for r in g]):.2f} | {np.median([r['c_B'] for r in g]):.3f} |")
    L += ["", "| normal stratum | n | stable | median ρ | median c_B |", "|---|---|---|---|---|"]
    for s in sorted({r["stratum"] for r in n}):
        g = [r for r in n if r["stratum"] == s]
        L.append(f"| {s} | {len(g)} | {np.mean([r['stable'] for r in g]):.2f} | {np.median([rho0(r) for r in g]):.2f} | {np.median([r['c_B'] for r in g]):.3f} |")
    (HERE / "analysis_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
