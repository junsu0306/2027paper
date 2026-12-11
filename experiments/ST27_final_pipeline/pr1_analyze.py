"""ST27 PR1 analysis, stage 1 (prediction_PR1.md). Rows: runs/ST27_PR1_20261211/results (the 90 QCBs: 76 design, 14 Tiny
incl. T8; stopped before the normal rows, user 2026-12-11). Target in C = the target is in C of at least one of the 5 states.
Rules: v2.9 stored C (V29/U2 rows), v2.9 recomputed (top 5 of the recomputed latent gains at p*), R2 = top 5 of
max(g0, g_p*), R4 = top 5 of the max over depth 0 and every valid boundary, M4 = rule M over depth 0 and the boundaries,
D0 = top 5 of g0. Writes pr1_tables.md."""
import json, glob, statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def top(g, n=5):
    return sorted(range(len(g)), key=lambda i: -g[i])[:n]


def con(g):
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - statistics.median(g[:k] + g[k + 1:])


def rules(v, K):
    ps, gp, g0 = v["pos_v29"], v["gp"], v["g0"]
    gps = gp.get(str(ps)) if ps is not None else None
    allg = [g0] + list(gp.values())
    return {"v29_stored": v["C_v29"],
            "v29_recomputed": top(gps) if gps else list(range(K)),
            "R2": top([max(a, b) for a, b in zip(g0, gps)]) if gps else list(range(K)),
            "R4": top([max(x) for x in zip(*allg)]),
            "M4": top(max(allg, key=con)),
            "D0": top(g0)}


def main():
    R = {}
    for f in sorted(glob.glob(str(ROOT / "runs/ST27_PR1_20261211/results/*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); R[r["model_key"]] = r
    grp = lambda k, r: "T8" if k.startswith("T8") else ("Tiny" if r["dataset"] == "TinyImageNet" else "design")
    names = ["v29_stored", "v29_recomputed", "R2", "R4", "M4", "D0"]
    hit = defaultdict(lambda: defaultdict(int)); n = defaultdict(int)
    p0 = [0, 0]; per_t8 = {}
    for k, r in R.items():
        g = grp(k, r); n[g] += 1; t = r["target"]
        got = {nm: False for nm in names}
        for s, v in r["per"].items():
            C = rules(v, r["K"])
            if v["pos_v29"] is not None and str(v["pos_v29"]) in v["gp"]:
                p0[0] += C["v29_recomputed"] == v["C_v29"]; p0[1] += 1
            for nm in names:
                got[nm] |= t in C[nm]
        for nm in names:
            hit[g][nm] += got[nm]
        if g == "T8":
            per_t8[k] = got
    L = ["# PR1 tables (stage 1, QCBs only)", "", f"Rows: {len(R)} (design {n['design']}, Tiny {n['Tiny']}, T8 {n['T8']}). Stopped before the normal rows (user).", "",
         "## Target in C (any of the 5 states)", "", "| rule | design | Tiny (non-T8) | T8 |", "|---|---|---|---|"]
    for nm in names:
        L.append(f"| {nm} | {hit['design'][nm]}/{n['design']} | {hit['Tiny'][nm]}/{n['Tiny']} | {hit['T8'][nm]}/{n['T8']} |")
    L += ["", "## T8 per model", "", "| model | " + " | ".join(names) + " |", "|---|" + "---|" * len(names)]
    for k, got in sorted(per_t8.items()):
        L.append(f"| {k} | " + " | ".join("yes" if got[nm] else "no" for nm in names) + " |")
    v, r2 = hit["design"]["v29_stored"] + hit["Tiny"]["v29_stored"], hit["design"]["R2"] + hit["Tiny"]["R2"]
    L += ["", "## Predictions", "",
          f"- PR-P0 (recomputed latent C = stored v2.9 C in >= 95 % of (model, state) pairs): {p0[0]}/{p0[1]} ({p0[0] / p0[1]:.0%}) -> {'holds' if p0[0] >= .95 * p0[1] else 'fails'}",
          f"- PR-P1 (T8 target in C under R2 for >= 2 of 4): {hit['T8']['R2']}/4 -> {'holds' if hit['T8']['R2'] >= 2 else 'fails'}; "
          f"against the recomputed v2.9 C (same latent run): {hit['T8']['v29_recomputed']}/4",
          f"- PR-P2 (design + Tiny non-T8 recall under R2 >= v2.9 - 1): R2 {r2} vs v2.9 stored {v} -> {'holds' if r2 >= v - 1 else 'fails'}",
          "- Stage 2 not run (user, 2026-12-11: no method change now; stage 1 decides)."]
    (HERE / "pr1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
