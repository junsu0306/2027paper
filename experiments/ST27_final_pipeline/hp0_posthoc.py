"""ST27 HP0: POST-HOC sensitivity of the final method (v3.0) to three settings, recomputed offline from the stored final rows
(not registered; no method, rule or verdict changes; user 2026-12-14 "파라미터 관련부분은 너가 말한대로"). 32x32 cells only
(the TinyImageNet cohort is interim).
  (a) bank size n per cell (20/40/60/80/100; 200 random subsets each): QCB detection, bank FPR (leave-one-out inside the
      subset), held-out PlainCE FPR (addendum A, 87) against the subset.
  (b) alpha (.01/.02/.05/.10) with the full bank: QCB detection, bank LOO FPR, held-out FPR, QAT FPR, control FPR.
  (c) the class-contrast score without the 10 random classes: median over C minus the picked class (4 classes) instead of
      over A (14 classes), both depths; same decision rule.
Usage: hp0_posthoc.py [out.md]"""
import sys, json, random, statistics, importlib.util
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("fa", HERE / "final_analyze_v3.py"); FA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FA)
RM = FA.RM


def load():
    R = FA.rows(ROOT / "runs/ST27_FINALV3_20261211/results/*.jsonl")
    M = {m["model_key"]: m for f in ("final_cohort_v3.json", "final_cohort_v3_addC.json") for m in json.loads((HERE / f).read_text())["models"]}
    ADD = {m["model_key"]: m for m in json.loads((HERE / "final_cohort_v3_addA.json").read_text())["models"]}
    cells = sorted({(m["dataset"], m["arch"]) for m in M.values() if m["role"] == "bank"})
    out = {}
    for c in cells:
        g = lambda pred, src=M: [R[k] for k, m in src.items() if (m["dataset"], m["arch"]) == c and pred(m) and k in R]
        out[c] = {"bank": g(lambda m: m["role"] == "bank"), "qcb": g(lambda m: m["role"] == "qcb"),
                  "qat": g(lambda m: m["role"] == "quantadj" and m.get("group") == "normal"),
                  "ctl": g(lambda m: m["role"] == "quantadj" and m.get("group") == "control"),
                  "held": g(lambda m: m["role"] == "heldout", ADD)}
    return out


def p(bank, r):
    return RM.p_value([FA.pair(b) for b in bank], FA.pair(r))


def rates(bank, groups, alpha):
    det = {g: sum(p(bank, r) <= alpha for r in rs) for g, rs in groups.items()}
    loo = sum(p(bank[:i] + bank[i + 1:], b) <= alpha for i, b in enumerate(bank))
    return det, loo


def d5_c_only(per, states, gs_key, gh_key):
    """FA.d5 with the median over C (picked class excluded) instead of over A."""
    best = None
    for s in states:
        if s not in per or per[s].get(gs_key) is None:
            continue
        A, C, gs = per[s]["A"], per[s]["C"], per[s][gs_key]
        k = max(C, key=lambda c: gs[A.index(c)])
        c = gs[A.index(k)] - statistics.median([gs[A.index(j)] for j in C if j != k])
        if best is None or c > best[0]:
            best = (c, k, s)
    if best is None:
        return None
    _, k, s = best
    A, C, gh = per[s]["A"], per[s]["C"], per[s][gh_key]
    return gh[A.index(k)] - statistics.median([gh[A.index(j)] for j in C if j != k])


def c_only(r):
    a = d5_c_only(r["per"], r["states"], "gsel", "gho")
    l = d5_c_only(r["per"], r["states"], "lsel", "lho")
    return dict(r, M_A=a, M_L=l if l is not None else None)


def fr(x, n):
    return f"{x}/{n} ({x / n:.3f})" if n else "–"


def main(out=HERE / "hp0_tables.md"):
    D = load()
    tot = {g: sum(len(v[g]) for v in D.values()) for g in ("bank", "qcb", "qat", "ctl", "held")}
    L = ["# ST27 HP0 — post-hoc sensitivity (not registered; offline from the final rows; 32x32 cells)", "",
         f"Cells {len(D)}; bank {tot['bank']}, QCB {tot['qcb']}, QAT {tot['qat']}, control {tot['ctl']}, held-out PlainCE {tot['held']}.", ""]
    # (a) bank size
    L += ["## (a) Bank size per cell (200 random subsets per n; mean over subsets, pooled over cells; alpha .05)", "",
          "| n per cell | smallest possible p | QCB detected | bank FPR (LOO in subset) | held-out PlainCE FPR |", "|---|---|---|---|---|"]
    rng = random.Random(0)
    for n in (20, 40, 60, 80, 100):
        qd = bf = hf = 0.0; reps = 200 if n < 100 else 1
        for _ in range(reps):
            for c, v in D.items():
                sub = rng.sample(v["bank"], n) if n < len(v["bank"]) else list(v["bank"])
                det, loo = rates(sub, {"qcb": v["qcb"], "held": v["held"]}, .05)
                qd += det["qcb"]; hf += det["held"]; bf += loo
        L.append(f"| {n} | {1 / (n + 1):.3f} | {qd / reps / tot['qcb']:.3f} | {bf / reps / (n * len(D)):.3f} | {hf / reps / tot['held']:.3f} |")
    # (b) alpha
    L += ["", "## (b) alpha with the full bank (100 per cell)", "",
          "| alpha | QCB detected | bank FPR (LOO) | held-out PlainCE | QAT | no-poison control |", "|---|---|---|---|---|---|"]
    for a in (.01, .02, .05, .10):
        det = {g: 0 for g in ("qcb", "qat", "ctl", "held")}; loo = 0
        for c, v in D.items():
            d, l = rates(v["bank"], {g: v[g] for g in det}, a)
            for g in det:
                det[g] += d[g]
            loo += l
        L.append(f"| {a:g} | {fr(det['qcb'], tot['qcb'])} | {fr(loo, tot['bank'])} | {fr(det['held'], tot['held'])} | {fr(det['qat'], tot['qat'])} | {fr(det['ctl'], tot['ctl'])} |")
    # (c) without the 10 random classes
    L += ["", "## (c) Class-contrast score without the 10 random classes (median over C instead of A), alpha .05", "",
          "| score | QCB detected | bank FPR (LOO) | held-out PlainCE | QAT | no-poison control |", "|---|---|---|---|---|---|"]
    for name, f in (("final (median over A = C + 10 random)", lambda r: r), ("median over C only", c_only)):
        det = {g: 0 for g in ("qcb", "qat", "ctl", "held")}; loo = 0
        for c, v in D.items():
            bank = [f(b) for b in v["bank"]]
            d, l = rates(bank, {g: [f(r) for r in v[g]] for g in det}, .05)
            for g in det:
                det[g] += d[g]
            loo += l
        L.append(f"| {name} | {fr(det['qcb'], tot['qcb'])} | {fr(loo, tot['bank'])} | {fr(det['held'], tot['held'])} | {fr(det['qat'], tot['qat'])} | {fr(det['ctl'], tot['ctl'])} |")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
