"""ST27 final-run baseline comparison (prediction_final.md section 4 and addendum Q1), written before any final baseline
row was read. Writes final_bl_tables.md.

Inputs: final_baselines.py rows (runs/ST27_FINALBL_20261210/results; parts 1, 2, qa4) and final_v27.py rows
(runs/ST27_FINAL_20261210/results). Scores: raw_score, higher = more suspicious; ERROR / UNSUPPORTED / missing = -inf (ST21).
Q view: a QCB's score is the max over its own Q states; a benign model has one Q state.
Per cell, normals = the bank normals that have baseline rows (50 after part 1, 100 after part 2); v2.7 is read on exactly the
same models.
  AUROC         QCB vs those bank normals, per detector and view (v2.7: M)
  SPD rule      1,000 repeats: 30 % of normals and of QCBs calibrate the lowest threshold whose calibration FPR <= 5 % with the
                highest calibration TPR; test TPR / FPR on the other 70 %; mean per cell, then mean over cells
  Q1            alarm rate of the qa4 models (controls, 4-bit QAT) at each detector's deploy threshold = the ceil(.95 (n + 1))-th
                smallest bank score of the cell for that detector and view (v2.7: its own bank tau on the same normals)"""
import json, glob, math, random, statistics as st
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
CELLS = [(d, a) for d in ("CIFAR-10", "CIFAR-100", "GTSRB") for a in ("ResNet18", "VGG16-BN")]
DETS = ("mmbd", "ban", "spd")


def sc(r):
    v = r.get("raw_score")
    return float(v) if r.get("status") == "VALID" and v is not None and math.isfinite(v) else -math.inf


def auroc(pos, neg):
    return sum((p > n) + .5 * (p == n) for p in pos for n in neg) / max(len(pos) * len(neg), 1) if pos and neg else float("nan")


def tau_of(xs):
    xs = sorted(xs)
    return xs[min(len(xs), math.ceil(.95 * (len(xs) + 1))) - 1]


def spd_rule(pos, neg, rng, reps=1000):
    tprs, fprs = [], []
    for _ in range(reps):
        p, n = pos[:], neg[:]
        rng.shuffle(p); rng.shuffle(n)
        cp, tp = p[:max(1, round(.3 * len(p)))], p[max(1, round(.3 * len(p))):]
        cn, tn = n[:max(1, round(.3 * len(n)))], n[max(1, round(.3 * len(n))):]
        best = None
        for t in sorted(set(cp + cn)) + [math.inf]:
            fpr = sum(x > t for x in cn) / len(cn)
            if fpr <= .05:
                tpr = sum(x > t for x in cp) / len(cp)
                if best is None or tpr > best[1]:
                    best = (t, tpr)
                break   # lowest threshold meeting the FPR bound maximises TPR (TPR is non-increasing in t)
        t = best[0]
        tprs.append(sum(x > t for x in tp) / max(len(tp), 1)); fprs.append(sum(x > t for x in tn) / max(len(tn), 1))
    return st.mean(tprs), st.mean(fprs)


def main():
    bl = [json.loads(l) for f in sorted(glob.glob(str(ROOT / "runs/ST27_FINALBL_20261210/results/*.jsonl"))) for l in open(f) if l.strip()]
    v27 = {json.loads(l)["model_key"]: json.loads(l) for f in sorted(glob.glob(str(ROOT / "runs/ST27_FINAL_20261210/results/*.jsonl")))
           for l in open(f) if l.strip()}
    score = defaultdict(dict)   # (det, view) -> key -> score
    meta = {}
    for r in bl:
        k = r["model_key"]
        meta[k] = (r["dataset"], r["arch"], r["role"], r.get("part"))
        key = (r["det"], r["view"])
        score[key][k] = max(score[key].get(k, -math.inf), sc(r))
    for k, (d, a, role, part) in meta.items():
        if k in v27:
            score[("v2.7", "states")][k] = v27[k]["M"]
    L = [f"# Final baseline tables: {len(meta)} models with baseline rows; v2.7 rows matched {sum(k in v27 for k in meta)}", ""]
    rng = random.Random(0)
    L += ["## Comparison on the same models (QCB vs bank normals with baseline rows)", "",
          "| detector | view | mean cell AUROC | SPD rule: test TPR | test FPR | cells |", "|---|---|---|---|---|---|"]
    for key in [(d, v) for d in DETS for v in ("F", "Q")] + [("v2.7", "states")]:
        aus, tprs, fprs = [], [], []
        for c in CELLS:
            pos = [s for k, s in score[key].items() if meta[k][:2] == c and meta[k][2] == "qcb"]
            neg = [s for k, s in score[key].items() if meta[k][:2] == c and meta[k][2] == "bank"]
            if len(pos) < 5 or len(neg) < 10:
                continue
            aus.append(auroc(pos, neg))
            t, f = spd_rule(pos, neg, rng)
            tprs.append(t); fprs.append(f)
        if aus:
            L.append(f"| {key[0]} | {key[1]} | {st.mean(aus):.3f} | {st.mean(tprs):.3f} | {st.mean(fprs):.3f} | {len(aus)} |")
    L += ["", "## Q1: alarms on quantization-trained benign models at each detector's deploy threshold (bank of the cell)", "",
          "| detector | view | controls | 4-bit QAT |", "|---|---|---|---|"]
    for key in [(d, v) for d in DETS for v in ("F", "Q")] + [("v2.7", "states")]:
        a_c = n_c = a_q = n_q = 0
        for c in CELLS:
            neg = [s for k, s in score[key].items() if meta[k][:2] == c and meta[k][2] == "bank"]
            if len(neg) < 19:
                continue
            t = tau_of(neg)
            for k, s in score[key].items():
                if meta[k][:2] == c and meta[k][3] == "qa4":
                    is_c = "Control" in k or "control" in k
                    if is_c:
                        n_c += 1; a_c += s > t
                    else:
                        n_q += 1; a_q += s > t
        if n_c + n_q:
            L.append(f"| {key[0]} | {key[1]} | {a_c}/{n_c} | {a_q}/{n_q} |")
    (HERE / "final_bl_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
