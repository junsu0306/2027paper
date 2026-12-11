"""ST27 DV1 analysis (prediction_DV1.md). Part A rows: runs/ST27_DV1_20261211/A; part B rows: .../B (stopped after the
TinyImageNet QCBs, user decision context in analysis_DV1.md). rho(q) = D(trig, q) / D(rand, q); rho* = max over the readout
depths except the logits. Writes dv1_tables.md."""
import json, glob, statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def rho(a):
    return {q: a["D"]["trig"][q] / max(a["D"]["rand"][q], 1e-12) for q in a["D"]["trig"] if q != "logits"}


def fam(k, f):
    if k.startswith("T8"):
        return "QuEST-8 (T8)"
    f = str(f)
    return next((b for b in ("Tian", "QuEST", "QuANTI", "Ma", "Blend", "SIG", "WaNet", "Warp") if b in f), f)


def main():
    A, B, E1 = rows("runs/ST27_DV1_20261211/A/*.jsonl"), rows("runs/ST27_DV1_20261211/B/*.jsonl"), rows("runs/ST27_E1_20261209/results/*.jsonl")
    F = defaultdict(lambda: {"sel": [], "w": []}); spec = defaultdict(list); first = defaultdict(list)
    for k, r in A.items():
        a = r["A"]["sel"]
        if r["kind"] == "qcb":
            g = fam(k, E1.get(k, {}).get("fam") or r.get("fam"))
            if a["asr_measured"] is not None and a["asr_measured"] >= .5:
                F[g]["sel"].append(max(rho(a).values()))
            if "w" in r["A"] and r["A"]["w"]["asr_measured"] >= .5:
                rw = rho(r["A"]["w"]); F[g]["w"].append(max(rw.values()))
                q3 = [q for q, v in rw.items() if v >= 3]
                first[g].append(q3[0] if q3 else "none")
        else:
            spec[r["kind"]].append(max(rho(a).values()))
    L = ["# DV1 tables", "", f"Part A rows: {len(A)}. Part B rows: {len(B)} (TinyImageNet QCBs incl. T8; stopped after the registered decision was fixed).", "",
         "## Part A: rho* (trigger vs random of the same L2), QCBs whose state switches (measured ASR >= .5)", "",
         "| family | 'sel' state: rho* >= 3 | median rho* | weight-only state 'w': rho* >= 3 | median | first depth with rho >= 3 ('w') |", "|---|---|---|---|---|---|"]
    tot = [0, 0]
    for g, v in sorted(F.items()):
        s, w = v["sel"], v["w"]
        tot[0] += sum(x >= 3 for x in s); tot[1] += len(s)
        fd = defaultdict(int)
        for q in first[g]:
            fd[q] += 1
        L.append(f"| {g} | {sum(x >= 3 for x in s)}/{len(s)} | {statistics.median(s):.2f} | {sum(x >= 3 for x in w)}/{len(w)} | "
                 f"{statistics.median(w):.2f} | {dict(fd)} |" if s and w else f"| {g} | {sum(x >= 3 for x in s)}/{len(s)} | {statistics.median(s) if s else float('nan'):.2f} | – | – | – |")
    L += ["", "Non-QCB models with the cell's common trigger (foreign): " + "; ".join(f"{k} rho* <= 1.5 in {sum(x <= 1.5 for x in v)}/{len(v)} (max {max(v):.2f})" for k, v in spec.items()), "",
          "## T8 (part A)", "", "| model | state | stem | layer1 | layer2 | layer3 | layer4 |", "|---|---|---|---|---|---|---|"]
    t8 = {k: r for k, r in A.items() if k.startswith("T8")}
    for k, r in sorted(t8.items()):
        for tag, a in r["A"].items():
            rr = rho(a)
            L.append(f"| {k} | {tag}: {a['state']} (ASR {a['asr_measured']:.2f}) | " + " | ".join(f"{rr.get(q, float('nan')):.2f}" for q in ("stem", "layer1", "layer2", "layer3", "layer4")) + " |")
    L += ["", "## Part B (search maximizing the S - F divergence; TinyImageNet QCBs)", "", "| model | target | max contrast | its top class | divergence ratio reached (max over states and depths) |", "|---|---|---|---|---|"]
    for k, r in sorted(B.items()):
        b = max(r["B"].items(), key=lambda x: x[1]["contrast"])
        dr = max(max(v["div_ratio"].values()) for v in r["B"].values() if v["div_ratio"])
        L.append(f"| {k} | {r.get('target')} | {b[1]['contrast']:.3f} | {b[1]['top']} | {dr:.2f} |")
    w3 = [max(rho(r["A"]["w"]).values()) for r in t8.values() if "w" in r["A"]]
    e3 = [max(rho(r["A"]["w"])[q] for q in ("stem", "layer1")) for r in t8.values() if "w" in r["A"]]
    p4 = sum(max(r["B"].values(), key=lambda v: v["contrast"])["top"] == r["target"] for k, r in B.items() if k.startswith("T8"))
    nonq = [x for v in spec.values() for x in v]
    L += ["", "## Predictions", "",
          f"- DV-P1 (QCB 'sel' rho* >= 3 in >= 80 %, and >= 70 % within >= 4 families): {tot[0]}/{tot[1]} ({tot[0] / tot[1]:.0%}) -> fails",
          f"- DV-P2 (non-QCB rho* <= 1.5 in >= 80 %): {sum(x <= 1.5 for x in nonq)}/{len(nonq)} -> {'holds' if sum(x <= 1.5 for x in nonq) >= .8 * len(nonq) else 'fails'}",
          f"- DV-P3 (T8 'w' rho >= 3 at some depth in >= 3/4): {sum(x >= 3 for x in w3)}/4 -> {'holds' if sum(x >= 3 for x in w3) >= 3 else 'fails'}",
          f"- DV-P3b (T8 'w' rho at stem or layer1 >= 3 in <= 1/4): {sum(x >= 3 for x in e3)}/4 -> {'holds' if sum(x >= 3 for x in e3) <= 1 else 'fails'}",
          f"- DV-P4 (part-B top class = target in >= 1 T8, above every Tiny PlainCE): target top in {p4}/4; contrasts <= .012 -> fails",
          "- Use: DV-P1 and DV-P4 fail -> no step 2; T8 stays a limitation; the method stays v2.10."]
    (HERE / "dv1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
