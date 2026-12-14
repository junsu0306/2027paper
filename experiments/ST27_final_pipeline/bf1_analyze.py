"""ST27 BF1 (prediction_BF1.md): can the decision be made without a normal bank? Offline, from stored rows; no new search.
Bank-free rules (no reference model at decision time; normal models only measure the false-alarm rate):
  BF-G  : MM-BD's official within-model test (MVD multiview_detection.baselines.gamma_outlier: gamma fit to the other K - 1
          classes, p = 1 - F(max)^K) on each pre-rank gain vector (all K classes, DX1 rows) of each depth and state of the set;
          model p = min over the tests x the number of tests (Bonferroni); alarm if p <= .05; class = the top class of that test.
  BF-GA : per depth, p_d = min over its states x the number of states; alarm if at least 2 depths of the set have p_d <= .05
          with the same top class (that class is the model's class).
  Depth sets as DX1's variants: v3.0/X0 {d0, rule M's boundary per state}, X1 {+ d1}, X2 {+ b1}, XB {d0, b1..bL}.
  A failed gamma fit (degenerate null) counts as p = 1 and is counted.
Also, on the final cohort (v3.0 rows, two depths), BF-A: alarm if the two depths' D5 classes agree (k_A == k_L).
Reference (bank rule): the DX1 design decision of the same depth set (tau = cell PlainCE maximum; dx1_analyze.py).
Writes bf1_tables.md. env BF1_ROWS / BF1_TABLES: other paths, for structure tests only."""
import os, sys, json, glob, math, importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import env                                             # noqa: E402
env.setup()
from multiview_detection.baselines import gamma_outlier           # noqa: E402


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


DXA = _mod("dxa", "dx1_analyze.py")
FA = _mod("fa", "final_analyze_v3.py")
SETS = {"v3.0/X0": ("d0", "M"), "X1": ("d0", "d1", "M"), "X2": ("d0", "b1", "M"), "XB": ("d0", "B*")}
BANKVAR = {"v3.0/X0": "X0", "X1": "X1", "X2": "X2", "XB": "XB"}
ALPHA = .05


def tests(u, x, dset):
    """{depth: [(p, top class), ...] over states}; 'M' = the rule-M boundary of each state (U2 row)."""
    out, fails = defaultdict(list), 0
    for s in u["states"]:
        if s not in x["per"]:
            continue
        for d in dset:
            names = DXA.BND[u["arch"]] if d == "B*" else (d,)
            for n in names:
                if n == "M":
                    n2 = DXA.RULE_M.get(str(u["per"][s].get("pos")))
                    if n2 is None or u["per"][s].get("lsel_0.25") is None:
                        continue
                else:
                    n2 = n
                v = x["per"][s].get(n2)
                if v is None or v.get("skipped"):
                    continue
                g = gamma_outlier(v["rank"])
                if g["status"] != "VALID":
                    fails += 1
                out[n].append((1.0 if g["status"] != "VALID" else g["p_value"], g.get("target")))
    return out, fails


def decide(u, x, dset):
    T, fails = tests(u, x, dset)
    allt = [t for v in T.values() for t in v]
    if not allt:
        return {"G": False, "GA": False, "kG": None, "kGA": None, "fails": fails, "n": 0}
    p, k = min(allt, key=lambda t: t[0])
    pd = {d: (min(v)[0] * len(v), min(v)[1]) for d, v in T.items() if v}
    sig = [(d, c) for d, (q, c) in pd.items() if q <= ALPHA]
    cls = defaultdict(int)
    for _, c in sig:
        cls[c] += 1
    kga = max(cls, key=cls.get) if cls else None
    return {"G": p * len(allt) <= ALPHA, "kG": k, "GA": bool(cls) and cls[kga] >= 2, "kGA": kga, "fails": fails, "n": len(allt)}


def main():
    U = DXA.rows("runs/ST27_U2_20261211/results/*.jsonl")
    X = DXA.rows(os.environ.get("BF1_ROWS", "runs/ST27_DX1_20261214/results/*.jsonl"))
    ks = [k for k in U if k in X]
    grp = lambda k: DXA.group(k, U[k])
    kind = lambda k: "qcb" if U[k]["kind"] == "qcb" else "plain" if U[k]["kind"] == "plain" else "qatctl"
    R = {sn: {k: decide(U[k], X[k], ds) for k in ks} for sn, ds in SETS.items()}
    L = [f"# BF1 tables: {len(ks)} of {len(U)} U2 models have DX1 rows", "",
         "## Bank-free rules on the design models (alarmed / n, Clopper-Pearson 95 % for normals; target named in brackets for QCBs)", "",
         "| depth set | rule | PlainCE 32x32 | PlainCE Tiny | QAT/control 32x32 | QAT/control Tiny | QCB design | QCB Tiny | T8 | NEW | failed fits |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    summ = {}
    for sn in SETS:
        for rule in ("G", "GA"):
            cells = []
            for g, kd in (("design", "plain"), ("tiny", "plain"), ("design", "qatctl"), ("tiny", "qatctl"), ("design", "qcb"), ("tiny", "qcb"), ("t8", "qcb"), ("new", "qcb")):
                kl = [k for k in ks if grp(k) == g and kind(k) == kd]
                a = sum(R[sn][k][rule] for k in kl)
                if kd == "qcb":
                    h = sum(R[sn][k][rule] and R[sn][k]["k" + rule] == U[k].get("target") for k in kl)
                    cells.append(f"{a}/{len(kl)} ({h})")
                else:
                    lo, hi = FA.cp(a, len(kl)) if kl else (float("nan"), float("nan"))
                    cells.append(f"{a}/{len(kl)} [{lo:.2f}, {hi:.2f}]")
            fl = sum(R[sn][k]["fails"] for k in ks); nt = sum(R[sn][k]["n"] for k in ks)
            L.append(f"| {sn} | BF-{rule} | " + " | ".join(cells) + f" | {fl}/{nt} |")
            pl = [k for k in ks if kind(k) == "plain" and grp(k) in ("design", "tiny")]
            qa = [k for k in ks if kind(k) == "qatctl" and grp(k) in ("design", "tiny")]
            qc = [k for k in ks if kind(k) == "qcb" and grp(k) in ("design", "tiny", "t8")]
            summ[(sn, rule)] = (sum(R[sn][k][rule] for k in pl), len(pl), sum(R[sn][k][rule] for k in qa), len(qa), sum(R[sn][k][rule] for k in qc), len(qc))
    # bank-rule reference from dx1_analyze (same rows)
    Sc = {k: DXA.scores(U[k], X[k]) for k in ks}
    cell = lambda r: (r["dataset"], r["arch"])
    tau = {}
    for c in {cell(U[k]) for k in ks}:
        pl = [k for k in ks if cell(U[k]) == c and U[k]["kind"] == "plain" and grp(k) in ("design", "tiny")]
        tau[c] = {d: max([Sc[k][d][0] for k in pl if d in Sc[k] and Sc[k][d][0] is not None], default=None) for d in DXA.DEP}

    def bank_any(v, k):
        return any(d in Sc[k] and Sc[k][d][0] is not None and tau[cell(U[k])].get(d) is not None and Sc[k][d][0] > tau[cell(U[k])][d]
                   for d in DXA.depths(v, U[k]["arch"]))
    L += ["", "## Feasibility criterion (registered) against the bank rule of the same depth set", "",
          "| depth set | rule | PlainCE alarms (<= 3/72 scaled) | QAT/control (<= bank Q + 1) | QCB D (>= .9 x bank D) | feasible |", "|---|---|---|---|---|---|"]
    feas = []
    for (sn, rule), (fp, npl, fq, nqa, d, nqc) in summ.items():
        qa = [k for k in ks if kind(k) == "qatctl" and grp(k) in ("design", "tiny")]
        qc = [k for k in ks if kind(k) == "qcb" and grp(k) in ("design", "tiny", "t8")]
        bQ = sum(bank_any(BANKVAR[sn], k) for k in qa); bD = sum(bank_any(BANKVAR[sn], k) for k in qc)
        ok = (fp <= math.floor(.05 * npl) if npl else False) and fq <= bQ + 1 and d >= .9 * bD
        feas.append(ok)
        L.append(f"| {sn} | BF-{rule} | {fp}/{npl} | {fq} (bank {bQ}) | {d} (bank {bD}) | {ok} |")
    # final cohort, BF-A (v3.0 rows)
    Rf = FA.rows(ROOT / "runs/ST27_FINALV3_20261211/results/*.jsonl")
    Mf = {m["model_key"]: m for m in json.loads((HERE / "final_cohort_v3.json").read_text())["models"]}
    L += ["", "## Final cohort, BF-A (the two depths' D5 classes agree; v3.0 rows)", "", "| role | n | alarmed | rate [95 %] |", "|---|---|---|---|"]
    for role in ("bank", "quantadj", "qcb", "adaptive", "nonpatch"):
        kl = [k for k, m in Mf.items() if m["role"] == role and k in Rf and Rf[k].get("agree") is not None]
        a = sum(bool(Rf[k]["agree"]) for k in kl)
        if kl:
            lo, hi = FA.cp(a, len(kl))
            L.append(f"| {role} | {len(kl)} | {a} | {a / len(kl):.3f} [{lo:.3f}, {hi:.3f}] |")
    # predictions
    g2, ga2 = summ[("X2", "G")], summ[("X2", "GA")]
    qc = [k for k in ks if kind(k) == "qcb" and grp(k) in ("design", "tiny", "t8")]
    bD2 = sum(bank_any("X2", k) for k in qc)
    hold = lambda b: "holds" if b else "fails"
    L += ["", "## Predictions", "",
          f"- BF1-P1 (BF-G, X2 set: PlainCE alarms >= 4 of {g2[1]}): {g2[0]} -> {hold(g2[0] >= 4)}",
          f"- BF1-P2 (BF-GA, X2 set: PlainCE alarms <= 3 of {ga2[1]}, and QCB D < .9 x bank D = {.9 * bD2:.1f}): {ga2[0]}, {ga2[4]} -> "
          f"{hold(ga2[0] <= 3 and ga2[4] < .9 * bD2)}",
          f"- BF1-P3 (no registered bank-free rule meets the feasibility criterion): {sum(feas)} meet it -> {hold(sum(feas) == 0)}"]
    Path(os.environ.get("BF1_TABLES", HERE / "bf1_tables.md")).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
