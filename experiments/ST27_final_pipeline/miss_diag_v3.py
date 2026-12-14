"""ST27 final v3.0, POST-HOC EXPLORATORY diagnostic (not registered; no method or rule change; user 2026-12-12 "생각보다 qcb
탐지율이 좋지가 않네?"): for each missed main QCB, how close it was (p), its M_A / M_L against the bank 95th percentile,
and whether the latent pre-rank put the true target in any state's candidate list (C top 5, A = C + 10).
Usage: miss_diag_v3.py [cohort file in this folder, default final_cohort_v3.json] [--all]
(2026-12-14: cohort argument, e.g. final_cohort_v3_tiny.json for the TinyImageNet QuEST-8 question; --all prints every QCB)"""
import json, importlib.util, statistics, collections, sys
from pathlib import Path
H = Path("experiments/ST27_final_pipeline")
spec = importlib.util.spec_from_file_location("fa", H / "final_analyze_v3.py"); FA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FA)
R = FA.rows(Path("runs/ST27_FINALV3_20261211/results/*.jsonl"))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
M = {m["model_key"]: m for m in json.loads((H / (ARGS[0] if ARGS else "final_cohort_v3.json")).read_text())["models"]}
out = []
for c in sorted({(m["dataset"], m["arch"]) for m in M.values()}):
    bank = [R[k] for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank" and k in R]
    if len(bank) < 19: continue
    qa = sorted(r["M_A"] for r in bank); ql = sorted(r["M_L"] for r in bank if r.get("M_L") is not None)
    tA, tL = qa[int(.95 * len(qa))], ql[int(.95 * len(ql))]
    for k, m in M.items():
        if (m["dataset"], m["arch"]) != c or m["role"] != "qcb" or k not in R: continue
        r = R[k]; p, kk = FA.p_and_class(bank, r); t = r["target"]
        inC = [s for s in r["states"] if t in r["per"][s]["C"]]
        inA = [s for s in r["states"] if t in r["per"][s]["A"]]
        gt = max((r["per"][s]["gho"][r["per"][s]["A"].index(t)] for s in inA), default=None)
        out.append(dict(cell=f"{c[0]} {c[1][:3]}", key=k[:40], recipe=FA.meta(m)["recipe"], trig=FA.meta(m).get("trigger"), p=round(p, 3),
                        MA=round(r["M_A"] / tA, 2), ML=None if r.get("M_L") is None else round(r["M_L"] / tL, 2), kA=r["k_A"] == t, kL=r["k_L"] == t,
                        nC=len(inC), nA=len(inA), g_t=gt, det=p <= .05, sA=r["s_A"]))
miss = [o for o in out if not o["det"]]
if "--all" in sys.argv:
    for o in sorted(out, key=lambda o: (o["recipe"], o["p"])):
        print("QCB", o)
print(len(out), "QCBs,", len(miss), "missed. M_A, M_L shown as ratio to the bank 95th percentile; nC/nA = states (of 5) whose candidate list C / A holds the target")
for o in sorted(miss, key=lambda o: o["p"]):
    print(o["cell"], o["recipe"], o["trig"], "p", o["p"], "M_A/q95", o["MA"], "M_L/q95", o["ML"], "kA=t", o["kA"], "kL=t", o["kL"], "target in C", o["nC"], "in A", o["nA"], "best gain at target", o["g_t"], "| s_A", o["sA"])
det = [o for o in out if o["det"]]
print("detected: target in C for >=1 state:", sum(o["nC"] > 0 for o in det), "/", len(det), "; missed:", sum(o["nC"] > 0 for o in miss), "/", len(miss))
print("p of misses:", sorted(o["p"] for o in miss))
