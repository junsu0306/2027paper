"""ST27 v2.9 validation analysis (prediction_V29.md), written before any v2.9 row was read. Writes v29_tables.md.
Rows: runs/ST27_V29_20261210/results (Tiny TN1 cohort and the E4 design models). Per cell T_A, T_L = the PlainCE maxima of
M_A and M_L. Gate variants for the latent alarm (M_L > T_L): none; strict (k_L = k_A); soft (k_L among the top 3 classes of
the input selection gains in the latent arm's state s_L). Baseline for the design cells: E4 beta .10 S2 (v2.8 equivalent)."""
import json, glob, statistics as st, importlib.util
from collections import defaultdict
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("ea", HERE / "e4_analyze.py"); EA = importlib.util.module_from_spec(spec); spec.loader.exec_module(EA)
CELLS = [(d, a) for d in ("CIFAR-10", "CIFAR-100", "GTSRB") for a in ("ResNet18", "VGG16-BN")] + [("TinyImageNet", "ResNet18")]
GATES = ("none", "strict", "soft")


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def soft_ok(r):
    s = r["s_L"]
    if s is None or s not in r["per"]:
        return False
    v = r["per"][s]; A, gs = v["A"], v["gsel"]
    top3 = [A[i] for i in sorted(range(len(A)), key=lambda i: -gs[i])[:3]]
    return r["k_L"] in top3


def main():
    R = rows("runs/ST27_V29_20261210/results/*.jsonl")
    e4 = rows("runs/ST27_E4_20261209/results/*.jsonl")
    co = {m["model_key"]: m for m in json.loads((HERE / "tn1_cohort.json").read_text())["models"]}
    kind = {k: (r.get("kind") or "?") for k, r in R.items()}
    L = [f"# v2.9 validation tables: {len(R)} rows", "",
         "| cell | models (PlainCE) | variant | QCB detected (target class) | QAT / control alarms |", "|---|---|---|---|---|"]
    summ = {}
    for c in CELLS:
        ks = [k for k, r in R.items() if (r["dataset"], r["arch"]) == c and r["M_A"] is not None]
        pl = [k for k in ks if kind[k] == "plain"]
        if len(pl) < 3:
            continue
        TA = max(R[k]["M_A"] for k in pl)
        TL = max([R[k]["M_L"] for k in pl if R[k]["M_L"] is not None] or [float("inf")])
        out = {}
        variants = ["input", "latent"] + [f"union:{g}" for g in GATES]
        for name in variants:
            q = qt = qa = 0
            for k in ks:
                r = R[k]
                a1 = r["M_A"] > TA; h1 = a1 and r["k_A"] == r["target"]
                a2 = r["M_L"] is not None and r["M_L"] > TL; h2 = a2 and r["k_L"] == r["target"]
                if name == "input":
                    al, hit = a1, h1
                elif name == "latent":
                    al, hit = a2, h2
                else:
                    g = name.split(":")[1]
                    if g == "strict":
                        a2 = a2 and r["k_L"] == r["k_A"]
                    elif g == "soft":
                        a2 = a2 and soft_ok(r)
                    h2 = a2 and r["k_L"] == r["target"]
                    al, hit = a1 or a2, h1 or h2
                if kind[k] == "qcb":
                    q += al; qt += hit
                elif kind[k] in ("qa", "control"):
                    qa += al
            nq = sum(kind[k] == "qcb" for k in ks); nqa = sum(kind[k] in ("qa", "control") for k in ks)
            out[name] = (q, qt, nq, qa, nqa)
            L.append(f"| {c[0]} {c[1]} | {len(ks)} ({len(pl)}) | {name} | {q}/{nq} ({qt}) | {qa}/{nqa} |")
        if c[0] != "TinyImageNet":
            eks = [k for k in ks if k in e4]
            S = {k: EA.scores(e4[k], "0.1")[0]["S2"] for k in eks}
            epl = [k for k in eks if e4[k]["kind"] == "plain"]
            if epl:
                T = max(S[k] for k in epl)
                out["E4"] = (sum(S[k] > T for k in eks if e4[k]["kind"] == "qcb"), None, None,
                             sum(S[k] > T for k in eks if e4[k]["kind"] in ("qa", "control")), None)
                L.append(f"| {c[0]} {c[1]} | (same models) | E4 beta .10 S2 (v2.8 baseline) | {out['E4'][0]} | {out['E4'][3]} |")
        summ[c] = out
    L += ["", "## Predictions", ""]
    des = [c for c in summ if c[0] != "TinyImageNet" and "E4" in summ[c]]
    ok_gate = {}
    for g in GATES:
        n = f"union:{g}"
        per_ok = all(summ[c][n][0] >= summ[c]["E4"][0] - 1 and summ[c][n][3] <= summ[c]["E4"][3] + 1 for c in des)
        add = sum(summ[c][n][3] - summ[c]["E4"][3] for c in des)
        ok_gate[g] = per_ok and add <= 2
        L.append(f"- V-P1 ({n}; per cell D >= E4 - 1 and Q <= E4 + 1; total added Q <= 2): per-cell {'ok' if per_ok else 'fails'}, added Q {add} -> {'holds' if ok_gate[g] else 'fails'}")
    t = ("TinyImageNet", "ResNet18")
    if t in summ:
        fam = defaultdict(lambda: defaultdict(lambda: [0, 0]))
        ks = [k for k, r in R.items() if (r["dataset"], r["arch"]) == t and kind[k] == "qcb"]
        pl = [k for k, r in R.items() if (r["dataset"], r["arch"]) == t and kind[k] == "plain"]
        TA = max(R[k]["M_A"] for k in pl); TL = max(R[k]["M_L"] for k in pl if R[k]["M_L"] is not None)
        for g in GATES:
            for k in ks:
                r = R[k]; f = co.get(k, {}).get("fam") or r.get("fam")
                a2 = r["M_L"] is not None and r["M_L"] > TL
                if g == "strict":
                    a2 = a2 and r["k_L"] == r["k_A"]
                elif g == "soft":
                    a2 = a2 and soft_ok(r)
                hit = (r["M_A"] > TA and r["k_A"] == r["target"]) or (a2 and r["k_L"] == r["target"])
                fam[g][f][1] += 1; fam[g][f][0] += hit
        tm = {g: fam[g]["Tian"][0] + fam[g]["Ma"][0] for g in GATES}
        nqa_add = {g: summ[t][f"union:{g}"][3] - summ[t]["input"][3] for g in GATES}
        for g in GATES:
            L.append(f"- Tiny ({g}): Tian + Ma with the target class {tm[g]}/{fam[g]['Tian'][1] + fam[g]['Ma'][1]}; "
                     f"by family {dict((k, f'{a}/{n}') for k, (a, n) in fam[g].items())}; QAT/control alarms added over the input arm +{nqa_add[g]}")
        cand = [g for g in GATES if ok_gate.get(g, False) and nqa_add[g] <= 1]
        order = {"strict": 0, "soft": 1, "none": 2}
        choice = max(cand, key=lambda g: (tm[g], -order[g])) if cand else None
        L.append(f"- Gate choice (registered rule: V-P1 and Tiny QAT/control +1 bound; then most Tiny Tian+Ma target detections; ties -> stricter): {choice}")
        if choice:
            L.append(f"- V-P2 (chosen gate; Tiny Tian + Ma with the target class >= 4/6): {tm[choice]} -> {'holds' if tm[choice] >= 4 else 'fails'}")
            L.append(f"- V-P3 (chosen gate; Tiny QAT/control added <= 1): +{nqa_add[choice]} -> holds")
    secs = defaultdict(list)
    for r in R.values():
        secs[(r["dataset"], r["arch"])].append(r["sec_total"] / 60)
    L += ["", "## Minutes per model (median; shared GPUs)", ""] + [f"- {c[0]} {c[1]}: {st.median(v):.1f} (n {len(v)})" for c, v in sorted(secs.items())]
    if ("TinyImageNet", "ResNet18") in secs:
        m = st.median(secs[("TinyImageNet", "ResNet18")])
        L.append(f"- V-P4 (Tiny median <= 60 min): {m:.1f} -> {'holds' if m <= 60 else 'fails'}")
    (HERE / "v29_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
