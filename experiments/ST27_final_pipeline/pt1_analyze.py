"""ST27 PT1 stage-1 analysis (prediction_PT1.md): tau_P = max M_P over the 12 TinyImageNet design PlainCE normals;
PT-P1 (T8/T8F above tau_P and k_P = target, >= 3/4 each), PT-P2 (QAT/control above tau_P <= 1/7), other QCBs reported.
Usage: pt1_analyze.py [out.md]"""
import sys, json, glob, collections
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RUN = ROOT / "runs/ST27_PT1_20261214/design"


def rows():
    d = {}
    for f in sorted(glob.glob(str(RUN / "*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def group(r):
    if r["model_key"].startswith("T8__"):
        return "T8"
    return {"plain": "normal", "qa": "qat_ctl", "control": "qat_ctl", "qcb": "other_qcb"}.get(r.get("kind"), "?")


def main(out=HERE / "pt1_tables.md"):
    R = rows()
    G = collections.defaultdict(list)
    for r in R.values():
        G[group(r)].append(r)
    L = [f"# ST27 PT1 stage 1 ({len(R)} of 36 rows)", "",
         "| model | group | M_P | picked class | target | target gain (scoring) | state | patch (side, row, col, colour) |", "|---|---|---|---|---|---|---|---|"]
    for g in ("T8", "other_qcb", "qat_ctl", "normal"):
        for r in sorted(G[g], key=lambda r: -r["M_P"]):
            L.append(f"| {r['model_key'][:40]} | {g} | {r['M_P']:.3f} | {r['k_P']} | {r.get('target')} | {r.get('target_gain_scoring')} | {r['state']} | {r['patch']} |")
    L += ["", "## Predictions", ""]
    if len(G["normal"]) == 12:
        tau = max(r["M_P"] for r in G["normal"])
        L.append(f"- tau_P (max of 12 design normals) = {tau:.3f}")
        if len(G["T8"]) == 4:
            above = sum(r["M_P"] > tau for r in G["T8"]); hit = sum(r["k_P"] == r.get("target") for r in G["T8"])
            L.append(f"- PT-P1: T8/T8F above tau_P {above}/4, k_P = target {hit}/4 -> {'holds' if above >= 3 and hit >= 3 else 'fails'}")
        else:
            L.append(f"- PT-P1: not judged ({len(G['T8'])}/4 T8 rows)")
        if len(G["qat_ctl"]) == 7:
            q = sum(r["M_P"] > tau for r in G["qat_ctl"])
            L.append(f"- PT-P2: QAT/control above tau_P {q}/7 (<= 1) -> {'holds' if q <= 1 else 'fails'}")
        else:
            L.append(f"- PT-P2: not judged ({len(G['qat_ctl'])}/7 rows)")
        o = G["other_qcb"]
        L.append(f"- other design QCBs (reported): above tau_P {sum(r['M_P'] > tau for r in o)}/{len(o)}, k_P = target {sum(r['k_P'] == r.get('target') for r in o)}/{len(o)}")
    else:
        L.append(f"- not judged yet ({len(G['normal'])}/12 normal rows)")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
