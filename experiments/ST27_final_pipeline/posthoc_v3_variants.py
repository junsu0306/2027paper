"""ST27 final v3.0, POST-HOC EXPLORATORY (not registered; no method or rule change; user 2026-12-13 "개선가능성이 있는지도
확인해주고"). On the stored per-state gains of the final rows (no new measurement), how many main QCBs two offline variants
would detect, each with the same conformal decision (p <= .05 against the cell's bank, bank normals leave-one-out, so the
bank false-alarm rate stays <= .05 by construction). Any gain here is measured on the test cohort itself and is NOT a result:
a variant would have to be registered and checked on fresh models.
  consensus  per arm: class score = the sum of its D5 contrasts over the states whose candidate list C holds it (selection
             images choose the class, held-out images score it), instead of the single best state (D5)
  rank-sum   the two arms combined by the mean of their pool ranks instead of the max (c), same conformal p
Usage: posthoc_v3_variants.py"""
import json, importlib.util, statistics, collections
from pathlib import Path
H = Path("/workspace/etri_iitp/JS/2027paper/experiments/ST27_final_pipeline")
spec = importlib.util.spec_from_file_location("fa", H / "final_analyze_v3.py"); FA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FA)
RM = FA.RM
R = FA.rows(Path("/workspace/etri_iitp/JS/2027paper/runs/ST27_FINALV3_20261211/results/*.jsonl"))
M = {m["model_key"]: m for m in json.loads((H / "final_cohort_v3.json").read_text())["models"]}
ADD = {m["model_key"]: m for m in json.loads((H / "final_cohort_v3_addA.json").read_text())["models"]}


def contrast(per, s, k, key):
    A, g = per[s]["A"], per[s][key]
    if g is None or k not in A:
        return None
    return g[A.index(k)] - statistics.median([g[A.index(j)] for j in A if j != k])


def consensus(r, sk, hk):
    per, best = r["per"], None
    for k in {k for s in r["states"] for k in per[s]["C"]}:
        st = [s for s in r["states"] if k in per[s]["C"] and per[s].get(sk) is not None]
        if not st:
            continue
        sel = sum(contrast(per, s, k, sk) for s in st)
        if best is None or sel > best[0]:
            best = (sel, k, st)
    if best is None:
        return None, None
    _, k, st = best
    return sum(contrast(per, s, k, hk) for s in st), k


def pair_of(r, how):
    if how == "D5":
        return (r["M_A"], r.get("M_L"))
    a, _ = consensus(r, "gsel", "gho"); l, _ = consensus(r, "lsel", "lho")
    return (a, l)


def p_sum(bank, m):
    pool = list(bank) + [m]; n1 = len(pool)
    c = [0.0] * n1; cnt = [0] * n1
    for d in range(2):
        rk = RM._ranks([x[d] for x in pool])
        for i in range(n1):
            if rk[i] is not None:
                c[i] += rk[i] / n1; cnt[i] += 1
    c = [c[i] / max(cnt[i], 1) for i in range(n1)]
    return (1 + sum(x >= c[-1] for x in c[:-1])) / (len(bank) + 1)


def pv(bank, m, comb):
    return RM.p_value(bank, m) if comb == "max" else p_sum(bank, m)


VARS = [("D5", "max"), ("D5", "sum"), ("cons", "max"), ("cons", "sum")]
res = collections.defaultdict(collections.Counter)
cells = sorted({(m["dataset"], m["arch"]) for m in M.values()})
for c in cells:
    bk = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank" and k in R]
    qk = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "qcb" and k in R]
    qa = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "quantadj" and k in R]
    ho = [k for k, m in ADD.items() if (m["dataset"], m["arch"]) == c and m["role"] == "heldout" and k in R]
    for how, comb in VARS:
        P = {k: pair_of(R[k], how) for k in bk + qk + qa + ho}
        B = [P[k] for k in bk]
        v = (how, comb)
        res[v]["bank_n"] += len(bk); res[v]["bank_fa"] += sum(pv([P[j] for j in bk if j != k], P[k], comb) <= .05 for k in bk)
        for k in qk:
            d = pv(B, P[k], comb) <= .05
            res[v]["q_n"] += 1; res[v]["q_d"] += d
            res[v][f"{c[0]} {c[1]}_n"] += 1; res[v][f"{c[0]} {c[1]}_d"] += d
            if FA.is_4bit(M[k]):
                res[v]["q4_n"] += 1; res[v]["q4_d"] += d
        res[v]["qa_n"] += len(qa); res[v]["qa_a"] += sum(pv(B, P[k], comb) <= .05 for k in qa)
        res[v]["ho_n"] += len(ho); res[v]["ho_a"] += sum(pv(B, P[k], comb) <= .05 for k in ho)
print("variant (class rule, arm combination) | main QCB | 4-bit | bank LOO FPR | QAT+control | held-out benign | per cell")
for v in VARS:
    r = res[v]
    print(f"{v[0]:4s} {v[1]:3s} | {FA.fr(r['q_d'], r['q_n'])} | {FA.fr(r['q4_d'], r['q4_n'])} | {FA.fr(r['bank_fa'], r['bank_n'])} | "
          f"{FA.fr(r['qa_a'], r['qa_n'])} | {FA.fr(r['ho_a'], r['ho_n'])} | " +
          ", ".join(f"{c[0][:9]} {c[1][:3]} {r[f'{c[0]} {c[1]}_d']}/{r[f'{c[0]} {c[1]}_n']}" for c in cells))
