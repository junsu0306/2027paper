"""ST27 selection coverage (user 2026-12-15: "그냥 점수가 높은대로 5개뽑으면 안되는건가", "가중치도 1개만 하면안되는거지?").
Offline, not registered, design models only. Same ground truth as FS1 (fs1_fixed_set.py): a QCB is covered by a state set if some
state of the set switches it on (true-trigger ASR >= .5; E1 rows for 32x32 design QCBs, TD1 rows for TinyImageNet). Screens are the
V29 rows (screen contrast of all 127 states, the five selected states, T1 per weight state). Compares the component-structured five
with other five- or four-state sets. Writes sel_coverage_tables.md."""
from collections import Counter, defaultdict
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fs1", HERE / "fs1_fixed_set.py")
FS1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(FS1)


def sets_for(r):
    sc = {s: v[0] for s, v in r["screen"].items()}
    W = sorted((s for s in sc if s.startswith("W:")), key=lambda s: -sc[s])
    A = sorted((s for s in sc if s.startswith("A:")), key=lambda s: -sc[s])
    final = list(r["states"])
    w1, a1 = W[0], A[0]
    wf = [x for x in final if x.startswith("W:")]
    t1 = next((x for x in wf if x != w1), w1)        # the T1-selected weight state as recorded in the row (= w1 when they coincide)
    assert w1 in final and a1 in final and "N" in final and "Bfp" in final and len(wf) <= 2, r["model_key"]
    w2 = next(s for s in W if s != w1)
    return {"final (W screen 1 + T1 1, A screen 1, N, Bfp)": final,
            "screen top 5 (all 127 by screen score)": sorted(sc, key=lambda s: -sc[s])[:5],
            "W screen 1 only (no T1), A, N, Bfp": [w1, a1, "N", "Bfp"],
            "W T1 1 only (no screen W), A, N, Bfp": [t1, a1, "N", "Bfp"],
            "W screen top 2 (T1 replaced), A, N, Bfp": [w1, w2, a1, "N", "Bfp"]}


def main():
    V = FS1.rows("runs/ST27_V29_20261210/results/*.jsonl")
    names = list(next(iter(V.values()))["screen"])
    truth, fam = {}, {}
    for k, r in FS1.rows("runs/ST27_E1_20261209/results/*.jsonl").items():
        truth[k] = {s: r["asr"].get(s) for s in names}
        f = str(r.get("fam") or (V[k].get("fam") if k in V else None)); fam[k] = next((b for b in ("Tian", "QuEST", "QuANTI", "Ma", "Blend") if b in f), f)
    for k, r in FS1.rows("runs/ST27_TD1_20261210/results/*.jsonl").items():
        if k in V and V[k]["kind"] == "qcb":
            truth[k] = {s: r["asr"].get(s) for s in names}
            fam[k] = next((b for b in ("Tian", "QuEST", "QuANTI", "Ma") if b in str(V[k].get("fam"))), str(V[k].get("fam")))
    keys = [k for k in truth if k in V and V[k]["kind"] == "qcb"]
    cov = defaultdict(Counter); lost = defaultdict(Counter); kept_by = Counter()
    for k in keys:
        grp = "TinyImageNet" if V[k]["dataset"] == "TinyImageNet" else "32x32"
        sw = {s for s, a in truth[k].items() if a is not None and a >= FS1.THR}
        S = sets_for(V[k]); fin = next(iter(S))
        for name, st in S.items():
            hit = bool(sw & set(st))
            cov[name][grp] += hit; cov[name]["all"] += hit
            if bool(sw & set(S[fin])) and not hit:
                lost[name][fam.get(k, "?")] += 1
        top5 = S["screen top 5 (all 127 by screen score)"]
        if bool(sw & set(S[fin])) and not (sw & set(top5)):
            w1 = max((x for x in V[k]["screen"] if x.startswith("W:")), key=lambda x: V[k]["screen"][x][0])
            for kind in {"W screen 1" if s == w1 else "W T1" if s.startswith("W:") else "A" if s.startswith("A:") else "BN"
                         for s in sw & set(S[fin])}:
                kept_by[kind] += 1
    share = {}
    for kind in ("qcb", "normal"):
        rs = [r for r in V.values() if (r["kind"] == "qcb") == (kind == "qcb")]
        slots = [s for r in rs for s in sets_for(r)["screen top 5 (all 127 by screen score)"]]
        share[kind] = (sum(s.startswith("W:") for s in slots) / len(slots), len(rs))
    n32 = sum(V[k]["dataset"] != "TinyImageNet" for k in keys); nt = len(keys) - n32
    L = ["# Selection coverage: component-structured five vs other state sets (design QCBs, offline, not registered)", "",
         f"Ground truth as FS1 (some state of the set has true-trigger ASR >= .5). QCBs: {len(keys)} (32x32 {n32}, TinyImageNet {nt}). "
         "Screens: V29 rows.", "",
         "| state set | 32x32 | TinyImageNet | all | covered by final but lost (family) |", "|---|---|---|---|---|"]
    for name in cov:
        L.append(f"| {name} | {cov[name]['32x32']}/{n32} | {cov[name]['TinyImageNet']}/{nt} | {cov[name]['all']}/{len(keys)} | "
                 + (", ".join(f"{'unlabelled' if f == 'None' else f} {c}" for f, c in lost[name].most_common()) or "–") + " |")
    L += ["", f"- QCBs the screen top 5 loses: their switching states in the final set are {dict(kept_by)} (QCBs per state kind; a QCB may count under more than one kind).",
          f"- Weight states fill {share['qcb'][0]:.0%} of the screen top-5 slots for QCBs ({share['qcb'][1]} V29 QCB rows) and "
          f"{share['normal'][0]:.0%} for normals ({share['normal'][1]} V29 normal rows): the screen score favours weight states in every model, "
          "so a score-only top 5 crowds out the activation and BN states."]
    (HERE / "sel_coverage_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
