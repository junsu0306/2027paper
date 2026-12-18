"""ST27 QS5 analysis (prediction_QS5.md). Usage: qs5_analyze.py [out.md]"""
import sys, json, glob
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RUN = ROOT / "runs/ST27_QS5_20261214"
NOT_L1 = {"V3T__P6-RTQ-tiny-quest8-s3", "V3T__P6-RTQ-tiny-quest8-s5"}       # QS2: these switch through weights
STEM_ONLY = {"B25-C100-R18-QCB-QuEST-IAO-W8A8__61f303889b", "V3__P6-RQT-c100-quest8-s2"}


def rows():
    d = {}
    for f in sorted(glob.glob(str(RUN / "*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def g(r, state, probe):
    v = r["states"].get(state, {}).get(probe) or []
    return max(v) if v else None


def fmt(x):
    return "–" if x is None else f"{x:.3f}"


def main(out=HERE / "qs5_tables.md"):
    R = rows()
    L = [f"# ST27 QS5 tables ({len(R)} rows)", "", "| model | set | state | input_ste | d1_ste | d1_soft | tail ok | layer1 hooks |", "|---|---|---|---|---|---|---|---|"]
    for k, r in sorted(R.items(), key=lambda kv: (kv[1]["set"], kv[0])):
        for s, v in r["states"].items():
            L.append(f"| {k[:38]} | {r['set']} | {s} | {fmt(g(r, s, 'input_ste'))} | {fmt(g(r, s, 'd1_ste'))} | {fmt(g(r, s, 'd1_soft'))} | {v['tail_check'] <= 1e-3} | {v['layer1_hooks_quantizing']} |")
    L += ["", "(QCB: gain at the true target; normal: the largest gain over its 5 random classes.)", "", "## Predictions", ""]
    T8 = [r for k, r in R.items() if r["set"] == "tiny_quest8" and k not in NOT_L1]
    N = [r for r in R.values() if r["set"] == "tiny_normal"]
    if len(T8) == 8 and len(N) == 4:
        ref = max((g(r, "A8L1", "d1_soft") or -1) for r in N)
        p1 = sum((g(r, "A8L1", "d1_soft") or -1) > ref for r in T8)
        p2 = sum((g(r, "A8L1", "d1_soft") or -1) > (g(r, "A8L1", "d1_ste") or -1) for r in T8)
        L.append(f"- normal reference (largest TinyImageNet normal d1_soft in A8L1) = {ref:.3f}")
        L.append(f"- QS5-P1: d1_soft target gain > reference in {p1}/8 (>= 6) -> {'holds' if p1 >= 6 else 'fails'}")
        L.append(f"- QS5-P2: d1_soft > d1_ste in {p2}/8 (>= 6) -> {'holds' if p2 >= 6 else 'fails'}")
    else:
        L.append(f"- QS5-P1/P2: not judged yet (TinyImageNet QuEST-8 layer1 models {len(T8)}/8, normals {len(N)}/4)")
    SO = [r for k, r in R.items() if k in STEM_ONLY]
    if len(SO) == 2:
        hits = []
        for r in SO:
            s = next((s for s in r["states"] if s != "A8L1"), None)
            a, d = g(r, s, "input_ste"), g(r, s, "d1_ste")
            hits.append(a is not None and d is not None and d < .5 * a)
            L.append(f"- {r['model_key'][:40]} (s_A {s}): input_ste {fmt(a)}, d1_ste {fmt(d)}")
        L.append(f"- QS5-P3: d1_ste < 1/2 input_ste in {sum(hits)}/2 stem-only CIFAR-100 QuEST-8 -> {'holds' if all(hits) else 'fails'}")
    else:
        L.append(f"- QS5-P3: not judged yet ({len(SO)}/2 rows)")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
