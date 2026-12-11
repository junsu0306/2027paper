"""ST27 FS1 (prediction_FS1.md; first registered as A1): switch recall of fixed standard state sets against v2.9's screen-selected states.
Ground truth: true-trigger ASR >= .5 per state (E1 rows for design QCBs, TD1 rows for Tiny QCBs). Writes fs1_tables.md."""
import json, glob, random
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
STD5 = ["W:INT8 channel sym nofold max all", "W:INT8 tensor affine fold max all", "A:A8 affine", "N", "Bfp"]
STD9 = STD5 + ["W:INT4 channel sym nofold max all", "W:INT4 tensor sym fold max all", "A:A8 iao", "A:A4 iao"]
THR = .5


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def main():
    V = rows("runs/ST27_V29_20261210/results/*.jsonl")
    names = list(next(iter(V.values()))["screen"])
    truth, fam = {}, {}
    for k, r in rows("runs/ST27_E1_20261209/results/*.jsonl").items():
        truth[k] = {s: r["asr"].get(s) for s in names}
        f = str(r.get("fam"))
        fam[k] = next((b for b in ("Tian", "QuEST", "QuANTI", "Ma", "Blend") if b in f), f) + (" 4-bit" if "4" in f.replace("8+4", "") else "")
    for k, r in rows("runs/ST27_TD1_20261210/results/*.jsonl").items():
        if k in V and V[k]["kind"] == "qcb":
            truth[k] = {s: r["asr"].get(s) for s in names}
    keys = [k for k in truth if k in V and V[k]["kind"] == "qcb"]
    rng = random.Random(20261211)
    others = [s for s in names if s not in ("N", "Bfp")]
    sets = {"v2.9": lambda k: V[k]["states"], "std5": lambda k: STD5, "std9": lambda k: STD9, "all127": lambda k: names}
    res = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    rnd = defaultdict(lambda: [0.0, 0])
    for k in keys:
        r = V[k]
        grp = ("Tiny" if r["dataset"] == "TinyImageNet" else "32x32", fam.get(k) or r.get("fam") or "?")
        sw = {s for s, a in truth[k].items() if a is not None and a >= THR}
        for name, f in sets.items():
            hit = bool(sw & set(f(k)))
            for g in (grp, (grp[0], "all"), ("all", "all")):
                res[name][g][0] += hit; res[name][g][1] += 1
        p = sum(bool(sw & ({"N", "Bfp"} | set(rng.sample(others, 3)))) for _ in range(200)) / 200
        for g in (grp, (grp[0], "all"), ("all", "all")):
            rnd[g][0] += p; rnd[g][1] += 1
    groups = sorted(res["v2.9"], key=lambda g: (g[0] == "all", g[0], g[1] == "all", g[1]))
    L = ["# FS1: switch recall of fixed state sets (true-trigger ASR >= .5 in some state of the set)", "",
         f"QCBs with ground truth: {len(keys)} (E1 design + TD1 Tiny). std5 = {STD5}; std9 adds {STD9[5:]}.", "",
         "| group | n | v2.9 (screen) | std5 | std9 | random5 (expected) | all127 (bound) |", "|---|---|---|---|---|---|---|"]
    for g in groups:
        n = res["v2.9"][g][1]
        L.append(f"| {g[0]} {g[1]} | {n} | " + " | ".join(f"{res[s][g][0]}" for s in ("v2.9", "std5", "std9"))
                 + f" | {rnd[g][0]:.1f} | {res['all127'][g][0]} |")
    des = ("32x32", "all")
    L += ["", "## Predictions", "",
          f"- FS1-P1 (std9 >= v2.9 on design): {res['std9'][des][0]} vs {res['v2.9'][des][0]} -> {'holds' if res['std9'][des][0] >= res['v2.9'][des][0] else 'fails'}",
          f"- FS1-P2 (std5 < v2.9 on design): {res['std5'][des][0]} vs {res['v2.9'][des][0]} -> {'holds' if res['std5'][des][0] < res['v2.9'][des][0] else 'fails'}"]
    (HERE / "fs1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
