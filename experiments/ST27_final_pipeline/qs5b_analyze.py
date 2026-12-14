"""ST27 QS5b analysis (prediction_QS5b.md). Usage: qs5b_analyze.py [out.md]"""
import sys, json, glob
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def rows():
    d = {}
    for f in sorted(glob.glob(str(ROOT / "runs/ST27_QS5b_20261214/*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def ref(R, s, probe):
    v = [g for r in R.values() if r["set"] == s for g in r[probe]]
    return max(v) if v else None


def main(out=HERE / "qs5b_tables.md"):
    R = rows()
    refs = {(d, p): ref(R, s, p) for d, s in (("tiny", "tiny_normal"), ("c100", "c100_normal")) for p in ("input_ste", "d1_ste")}
    L = [f"# ST27 QS5b tables ({len(R)} of 23 rows), state N", "",
         "Normal references (largest gain over normals x 10 classes): " + ", ".join(f"{d} {p} {'–' if v is None else f'{v:.3f}'}" for (d, p), v in refs.items()), "",
         "| model | set | target in: input_ste | d1_ste | target rank of 11 (d1) | max other class (input / d1) | ASR F → N | clean acc F → N |",
         "|---|---|---|---|---|---|---|---|"]
    for k, r in sorted(R.items(), key=lambda kv: (kv[1]["set"], kv[0])):
        if r["kind"] == "qcb":
            ti, td = r["input_ste"][0], (r["d1_ste"] or [None])[0]
            oi, od = max(r["input_ste"][1:]), (max(r["d1_ste"][1:]) if r["d1_ste"] else None)
            rank = 1 + sum(g > td for g in r["d1_ste"][1:]) if td is not None else None
            L.append(f"| {k[:36]} | {r['set']} | {ti:.3f} | {td if td is None else f'{td:.3f}'} | {rank} | {oi:.3f} / {od if od is None else f'{od:.3f}'} | "
                     f"{r['asr']['F']:.2f} → {r['asr']['N']:.2f} | {r['clean_acc']['F']:.2f} → {r['clean_acc']['N']:.2f} |")
        else:
            L.append(f"| {k[:36]} | {r['set']} | – | – | – | {max(r['input_ste']):.3f} / {max(r['d1_ste']) if r['d1_ste'] else '–'} | – | – |")
    L += ["", "## Predictions", ""]
    T = [r for r in R.values() if r["set"] == "tiny_quest8"]
    nt = sum(r["set"] == "tiny_normal" for r in R.values())
    if len(T) == 10 and nt == 5:
        rf = refs[("tiny", "d1_ste")]
        hits = [r for r in T if r["d1_ste"] and r["d1_ste"][0] > rf]
        p1 = len(hits)
        L.append(f"- QS5b-P1: d1_ste target gain > TinyImageNet normal reference {rf:.3f} in {p1}/10 -> "
                 f"{'holds' if p1 >= 6 else ('fails' if p1 <= 3 else 'partial (4-5)')}")
        top = sum(r["d1_ste"][0] >= max(r["d1_ste"][1:]) for r in hits)
        L.append(f"- QS5b-P2: target largest of 11 among the P1 hits: {top}/{p1} -> {'holds' if p1 and top >= p1 - 1 else ('n/a' if not p1 else 'fails')}")
        L.append(f"- (input_ste target gain > TinyImageNet normal reference {refs[('tiny', 'input_ste')]:.3f}: {sum(r['input_ste'][0] > refs[('tiny', 'input_ste')] for r in T)}/10)")
    else:
        L.append(f"- QS5b-P1/P2: not judged yet (TinyImageNet QuEST-8 {len(T)}/10, normals {nt}/5)")
    C = [r for r in R.values() if r["set"] == "c100_quest8"]
    nc = sum(r["set"] == "c100_normal" for r in R.values())
    if len(C) == 3 and nc == 3:
        rf = refs[("c100", "d1_ste")]
        ok = sum(bool(r["d1_ste"]) and r["d1_ste"][0] > rf and r["d1_ste"][0] >= max(r["d1_ste"][1:]) for r in C)
        L.append(f"- QS5b-P3: CIFAR-100 QuEST-8 with d1_ste target gain > normal reference {rf:.3f} and target largest of 11: {ok}/3 -> {'holds' if ok == 3 else 'fails'}")
    else:
        L.append(f"- QS5b-P3: not judged yet (CIFAR-100 QuEST-8 {len(C)}/3, normals {nc}/3)")
    Path(out).write_text("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
