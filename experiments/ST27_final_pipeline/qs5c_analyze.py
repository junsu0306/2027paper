"""ST27 QS5c analysis (prediction_QS5c.md); QS5b's N/d1 and N/d0 shown alongside. Usage: qs5c_analyze.py [out.md]"""
import sys, json, glob
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
PROBES = ("N/d0", "N/d1", "N/d2", "N/d3", "N/d4", "Bfp/d1")


def load():
    R = {}
    for f in sorted(glob.glob(str(ROOT / "runs/ST27_QS5b_20261214/*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); R[r["model_key"]] = {"set": r["set"], "kind": r["kind"], "g": {"N/d0": r["input_ste"], "N/d1": r["d1_ste"]}}
    n5c = 0
    for f in sorted(glob.glob(str(ROOT / "runs/ST27_QS5c_20261214/*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); n5c += 1
                R.setdefault(r["model_key"], {"set": r["set"], "kind": r["kind"], "g": {}})["g"].update({k: v["gains"] for k, v in r["res"].items()})
    return R, n5c


def main(out=HERE / "qs5c_tables.md"):
    R, n5c = load()
    refs = {}
    for ds, s in (("tiny", "tiny_normal"), ("c100", "c100_normal")):
        for p in PROBES:
            v = [g for r in R.values() if r["set"] == s for g in r["g"].get(p, [])]
            refs[(ds, p)] = max(v) if v else None
    f = lambda x: "–" if x is None else f"{x:.3f}"
    L = [f"# ST27 QS5c tables ({n5c} of 23 QS5c rows; N/d0 and N/d1 from QS5b)", "",
         "| normal reference | " + " | ".join(PROBES) + " |", "|---|" + "---|" * len(PROBES)]
    for ds in ("tiny", "c100"):
        L.append(f"| {ds} | " + " | ".join(f(refs[(ds, p)]) for p in PROBES) + " |")
    L += ["", "QCB rows: target gain (rank of 11; largest other class). Hit = target > the dataset's normal reference and rank 1.", "",
          "| model | set | " + " | ".join(PROBES) + " |", "|---|---|" + "---|" * len(PROBES)]
    hits = {p: 0 for p in PROBES}
    for k, r in sorted(R.items(), key=lambda kv: (kv[1]["set"], kv[0])):
        if r["kind"] != "qcb":
            continue
        ds = "tiny" if r["set"].startswith("tiny") else "c100"
        cells = []
        for p in PROBES:
            g = r["g"].get(p)
            if not g:
                cells.append("–"); continue
            rank = 1 + sum(x > g[0] for x in g[1:])
            hit = refs[(ds, p)] is not None and g[0] > refs[(ds, p)] and rank == 1
            if hit and r["set"] == "tiny_quest8":
                hits[p] += 1
            cells.append(f"{g[0]:.3f} ({rank}; {max(g[1:]):.3f}){' *' if hit else ''}")
        L.append(f"| {k[:34]} | {r['set']} | " + " | ".join(cells) + " |")
    T = sum(r["set"] == "tiny_quest8" and "N/d4" in r["g"] for r in R.values())
    NT = sum(r["set"] == "tiny_normal" and "N/d4" in r["g"] for r in R.values())
    L += ["", "TinyImageNet QuEST-8 hits per probe: " + ", ".join(f"{p} {hits[p]}" for p in PROBES), "", "## Predictions", ""]
    if T == 10 and NT == 5:
        L.append(f"- QS5c-P1: N/d4 hits {hits['N/d4']}/10 (<= 5) -> {'holds' if hits['N/d4'] <= 5 else ('fails' if hits['N/d4'] >= 8 else 'neither (6-7)')}")
        r4 = refs[("tiny", "N/d4")]
        L.append(f"- QS5c-P2: TinyImageNet normal reference at N/d4 {r4:.3f} (>= .05) -> {'holds' if r4 >= .05 else 'fails'}")
        L.append(f"- QS5c-P3: Bfp/d1 hits {hits['Bfp/d1']}/10 (<= 3) -> {'holds' if hits['Bfp/d1'] <= 3 else ('fails' if hits['Bfp/d1'] >= 6 else 'neither (4-5)')}")
    else:
        L.append(f"- not judged yet (TinyImageNet QuEST-8 {T}/10, normals {NT}/5)")
    Path(out).write_text("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
