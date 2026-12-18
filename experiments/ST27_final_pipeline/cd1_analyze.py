"""ST27 CD1 analysis (prediction_CD1.md). Usage: cd1_analyze.py [out.md]"""
import sys, json, glob
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def main(out=HERE / "cd1_tables.md"):
    R = {}
    for f in sorted(glob.glob(str(ROOT / "runs/ST27_CD1_20261214/*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); R[r["model_key"]] = r
    L = [f"# ST27 CD1 tables ({len(R)} of 14 missed 32x32 QCBs)", "",
         "| model | recipe | p (final) | depth-0 target rank per state | best | in latent C (any state) | union top5 ∪ C contains target |", "|---|---|---|---|---|---|---|"]
    noC = []
    for k, r in sorted(R.items(), key=lambda kv: kv[1]["p_final"]):
        st = r["states"]; ranks = [v["target_rank"] for v in st.values()]
        inC = any(v["target_in_latent_C"] for v in st.values())
        union = any(v["target_rank"] <= 5 or v["target_in_latent_C"] for v in st.values())
        if not inC:
            noC.append(min(ranks) <= 5)
        L.append(f"| {k[:40]} | {r['recipe']} | {r['p_final']} | {ranks} | {min(ranks)} | {inC} | {union} |")
    L += ["", "## Predictions", ""]
    if len(R) == 14:
        L.append(f"- CD1-P1: misses with the target in no latent C: {len(noC)}; depth-0 top 5 in some state for {sum(noC)} (need >= 3 of the 4) -> {'holds' if sum(noC) >= 3 else 'fails'}")
    else:
        L.append(f"- not judged yet ({len(R)}/14 rows)")
    Path(out).write_text("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
