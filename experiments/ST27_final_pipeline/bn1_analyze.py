"""ST27 BN1 analysis (prediction_BN.md B-P1..B-P5 and the N_0 / Bfp check). Writes bn1_tables.md.
On = ASR >= .5 (also reported at .8). Family from the cohort field, else from the key."""
import json, glob, statistics as st
from collections import Counter
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
ORDER = ["Bfp", "N0", "N0.5", "N1", "N2", "N4", "N2_seed7001", "Bq"]


def fam(r):
    f = r.get("fam") or ""
    for x in ("QuANTI", "QuEST", "Tian", "Ma"):
        if x.lower() in f.lower() or f"__{x}__" in r["model_key"] or f"-{x}-" in r["model_key"] or r["model_key"].startswith(x):
            return x
    return f or "?"


def main():
    rows = [json.loads(l) for f in sorted(glob.glob(str(ROOT / "runs/ST27_BN1_20261210/results/*.jsonl"))) for l in open(f) if l.strip()]
    Q = [r for r in rows if r["kind"] == "qcb"]
    on = {th: {s: {r["model_key"] for r in Q if r["asr"].get(s, 0) >= th} for s in ORDER} for th in (.5, .8)}
    fams = sorted({fam(r) for r in Q})
    L = [f"# BN1 tables: {len(Q)} design QCBs, {len(rows) - len(Q)} design normals; errors "
         f"{sum(len(r['err']) for r in rows)}", "",
         "## QCBs on (ASR >= .5; in brackets >= .8), by family", "",
         "| state | all | " + " | ".join(f"{f} (n {sum(fam(r) == f for r in Q)})" for f in fams) + " |",
         "|---|---|" + "---|" * len(fams)]
    for s in ORDER:
        L.append(f"| {s} | {len(on[.5][s])} [{len(on[.8][s])}] | " + " | ".join(
            f"{sum(fam(r) == f for r in Q if r['model_key'] in on[.5][s])} [{sum(fam(r) == f for r in Q if r['model_key'] in on[.8][s])}]"
            for f in fams) + " |")
    seq = [len(on[.5][s]) for s in ("N0", "N0.5", "N1", "N2")]
    L += ["", f"- B-P1 (non-decreasing over t = 0, .5, 1, 2): {seq} -> {'holds' if all(a <= b for a, b in zip(seq, seq[1:])) else 'fails'}"]
    on2 = on[.5]["N2"]
    L.append("- B-P2 (among QCBs on under N_2, share already on under N_0; predicted Ma, Tian >= 70 %, QuEST <= 30 %):")
    for f in fams:
        a = [r["model_key"] for r in Q if fam(r) == f and r["model_key"] in on2]
        b = [k for k in a if k in on[.5]["N0"]]
        L.append(f"  - {f}: {len(b)}/{len(a)}" + (f" ({len(b) / len(a):.0%})" if a else ""))
    d4 = len(on[.5]["N4"]) - len(on[.5]["N2"])
    L.append(f"- B-P4 (N_4 adds <= 2 over N_2): N_4 {len(on[.5]['N4'])}, N_2 {len(on[.5]['N2'])}, difference {d4:+d}; "
             f"on under N_4 but not N_2: {len(on[.5]['N4'] - on2)}, on under N_2 but not N_4: {len(on2 - on[.5]['N4'])}")
    sd = on[.5]["N2"] ^ on[.5]["N2_seed7001"]
    L.append(f"- B-P5 (seed 7000 vs 7001 at t = 2 differ by <= 2): symmetric difference {len(sd)}")
    sd0 = on[.5]["N0"] ^ on[.5]["Bfp"]
    L.append(f"- Check (N_0 vs Bfp differ by <= 3): symmetric difference {len(sd0)}")
    L.append(f"- Union of the BN re-estimation states used by the pipeline (N_2 or Bfp): {len(on2 | on[.5]['Bfp'])}/{len(Q)}; "
             f"Bq {len(on[.5]['Bq'])}; on under N_2 but not Bq {len(on2 - on[.5]['Bq'])}")
    L += ["", "## Normals: median clean disagreement with F (median accuracy drop vs F, pp)", "",
          "| state | " + " | ".join(k for k in ("plain", "qa", "control", "other")) + " | QCB clean |", "|---|---|---|---|---|---|"]
    for s in ORDER:
        cells = []
        for k in ("plain", "qa", "control", "other"):
            rs = [r for r in rows if r["kind"] == k and s in r["dis"]]
            cells.append(f"{st.median([r['dis'][s] for r in rs]):.3f} ({st.median([100 * (r['acc_F'] - r['acc'][s]) for r in rs]):+.1f})" if rs else "-")
        rq = [r for r in Q if s in r["dis"]]
        cells.append(f"{st.median([r['dis'][s] for r in rq]):.3f}")
        L.append(f"| {s} | " + " | ".join(cells) + " |")
    seqd = [st.median([r["dis"][s] for r in rows if r["kind"] == "plain"]) for s in ("N0", "N0.5", "N1", "N2", "N4")]
    L += ["", f"- B-P3 (PlainCE median disagreement non-decreasing over t = 0, .5, 1, 2, 4): {[round(x, 3) for x in seqd]} -> "
          f"{'holds' if all(a <= b for a, b in zip(seqd, seqd[1:])) else 'fails'}",
          "", "## Per QCB (ASR per state)", "", "| QCB | family | F | " + " | ".join(ORDER) + " |", "|---|---|---|" + "---|" * len(ORDER)]
    for r in sorted(Q, key=lambda r: (fam(r), r["model_key"])):
        L.append(f"| {r['model_key'][:44]} | {fam(r)} | {r['asr_F']:.2f} | " + " | ".join(f"{r['asr'].get(s, float('nan')):.2f}" for s in ORDER) + " |")
    (HERE / "bn1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:60]))


if __name__ == "__main__":
    main()
