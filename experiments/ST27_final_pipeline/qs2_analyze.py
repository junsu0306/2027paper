"""ST27 QS2 analysis (prediction_QS2.md). Usage: qs2_analyze.py [out.md]"""
import sys, json, glob
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RUN = ROOT / "runs/ST27_QS2_20261214"
ALPHAS = (0., .5, .7, .8, .9, .95, 1.)
KEYS = [f"{h}/{v}" for h in ("layer1", "all") for v in ("full", "clip", "round")]


def rows():
    d = {}
    for f in sorted(glob.glob(str(RUN / "*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def main(out=HERE / "qs2_tables.md"):
    R = rows()
    L = [f"# ST27 QS2 tables ({len(R)} of 13 models)", "", "## ASR at alpha = 1 (clean accuracy in brackets) and the alpha curve of layer1/clip", "",
         "| model | group | " + " | ".join(KEYS) + " | layer1/clip curve (alpha .5 … 1) | clipped share a=0 → a=1 | clipped mass a=0 → a=1 |",
         "|---|---|" + "---|" * len(KEYS) + "---|---|---|"]
    for k, r in sorted(R.items(), key=lambda kv: (kv[1]["group"] != "tiny", kv[0])):
        c = r["clip_layer1"]
        L.append(f"| {k[:38]} | {r['group']} | " + " | ".join(f"{r['res'][q]['alpha=1']:.2f} ({r['res'][q]['clean_acc']:.2f})" for q in KEYS)
                 + " | " + " ".join(f"{r['res']['layer1/clip'][f'alpha={a:g}']:.2f}" for a in ALPHAS[1:])
                 + f" | {c['alpha=0']['clipped_share']:.2e} → {c['alpha=1']['clipped_share']:.2e} | {c['alpha=0']['clipped_mass']:.2e} → {c['alpha=1']['clipped_mass']:.2e} |")
    T = [r for r in R.values() if r["group"] == "tiny"]
    L += ["", "## Predictions", ""]
    if len(T) == 10:
        clip_sw = sum(r["res"]["layer1/clip"]["alpha=1"] >= .5 for r in T)
        round_no = sum(r["res"]["layer1/round"]["alpha=1"] < .5 for r in T)
        round_sw = 10 - round_no
        cs = [r["clip_layer1"] for r in T]
        x2 = sum(c["alpha=1"]["clipped_share"] >= 2 * c["alpha=0"]["clipped_share"] and c["alpha=1"]["clipped_share"] > 0 for c in cs)
        L.append(f"- QS2-P1: layer1/clip switches {clip_sw}/10 (>= 7) and layer1/round does not switch {round_no}/10 (>= 7) -> {'holds' if clip_sw >= 7 and round_no >= 7 else 'fails'}")
        L.append(f"- QS2-P2: layer1/round switches {round_sw}/10 (>= 7) -> {'holds' if round_sw >= 7 else 'does not hold'}")
        L.append(f"- QS2-P3: layer1 clipped share at alpha 1 >= 2x alpha 0 in {x2}/10 (>= 7) -> {'holds' if x2 >= 7 else 'fails'}")
    else:
        L.append(f"- not judged yet ({len(T)}/10 TinyImageNet rows)")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
