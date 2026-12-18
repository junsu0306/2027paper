"""ST27 HP0 on the final method: POST-HOC sensitivity and cost, recomputed offline from the FE rows (not registered; no method,
rule or verdict changes). Replaces hp0_posthoc.py's numbers, which were computed with the earlier final method's rows (kept
as the archive reference, hp0_tables.md). User 2026-12-18: "진행해줘" (HP0 again with the FE rows, cost and bank-size curve).
Score: the final method (raw-max over the input and every stage boundary except the deepest; fe_analyze.py), p against the
cell's PlainCE bank, alarm p <= alpha. 32x32 cells pooled; TinyImageNet on its own lines.
  (a) bank size n per cell (10/20/40/60/80/100; 200 random subsets each): QCB detection (and with the target), bank FPR
      (leave-one-out inside the subset), held-out PlainCE and QAT FPR against the subset.
  (b) alpha (.01/.02/.05/.10) with the full bank: QCB, bank LOO, held-out, QAT, control.
  (c) the class-contrast score without the 10 random classes: per position the median over C minus the picked class
      (4 classes) instead of over A (14 classes); raw-max and rule unchanged.
  (d) cost: probe seconds per model from the FE rows ('sec' per position, 'sec_total'; one 2080 Ti, one process; the screen
      of the 5 states is a separate stage and is not in these fields), per cell and per position; peak memory.
Usage: hp0_fe.py [out.md]"""
import sys, json, random, statistics, importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("fea_hp0", HERE / "fe_analyze.py")
FEA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FEA)
TINY = ("TinyImageNet", "ResNet18")


def d5_c(items):
    """dx1_analyze.d5 with the median over C (picked class excluded) instead of over A."""
    best = None
    for C, A, gs, gh in items:
        k = max(C, key=lambda c: gs[A.index(c)])
        c = gs[A.index(k)] - statistics.median([gs[A.index(j)] for j in C if j != k])
        if best is None or c > best[0]:
            best = (c, k, A, C, gh)
    if best is None:
        return None, None
    _, k, A, C, gh = best
    return gh[A.index(k)] - statistics.median([gh[A.index(j)] for j in C if j != k]), k


def pos_scores_c(r):
    out = {}
    for d in FEA.positions(r["arch"]):
        items = [(v[d]["C"], v[d]["A"], v[d]["gsel"], v[d]["gho"]) for s, v in r["per"].items() if d in v and not v[d].get("skipped")]
        out[d] = d5_c(items)
    return out


def load():
    R, M = FEA.fe_rows(FEA.RES), FEA.cohort()
    D = defaultdict(lambda: defaultdict(list))
    for k, m in M.items():
        if k not in R:
            continue
        r = R[k]; a = m["arch"]
        s, kc, _ = FEA.rawmax(FEA.sub(FEA.pos_scores(r), a))
        sc, kcc, _ = FEA.rawmax(FEA.sub(pos_scores_c(r), a))
        g = FEA.group(m)
        D[(m["dataset"], a)][g].append({"key": k, "s": s, "k": kc, "sc": sc, "kc": kcc, "target": m.get("target"), "row": r})
    return R, M, D


def p1(bank, x):
    return FEA.p1(bank, x) if x is not None else 1.0


def fr(x, n):
    return f"{x}/{n} ({x / n:.3f})" if n else "–"


def rates(bank, groups, alpha, key="s", kkey="k"):
    """bank: list of scores; groups: {name: [entries]} -> ({name: alarms}, {name: alarms at the target}, bank LOO alarms)."""
    det = {g: sum(p1(bank, e[key]) <= alpha for e in es) for g, es in groups.items()}
    hit = {g: sum(p1(bank, e[key]) <= alpha and e[kkey] == e["target"] for e in es) for g, es in groups.items()}
    loo = sum(p1(bank[:i] + bank[i + 1:], b) <= alpha for i, b in enumerate(bank))
    return det, hit, loo


def main(out=HERE / "hp0_fe_tables.md"):
    R, M, D = load()
    small = [c for c in D if c != TINY]
    tot = lambda g, cs: sum(len(D[c][g]) for c in cs)
    L = ["# ST27 HP0 on the final method — post-hoc sensitivity and cost (not registered; offline from the FE rows)", "",
         "Score: the final method (raw-max, input + every stage boundary except the deepest; p against the cell's PlainCE bank). "
         "Nothing here changes the method or a verdict. The earlier final method's numbers are in hp0_tables.md (archive reference).", "",
         f"32x32: {len(small)} cells; bank {tot('bank', small)}, QCB {tot('qcb', small)}, QAT {tot('qat', small)}, control "
         f"{tot('control', small)}, held-out PlainCE {tot('heldout', small)}. TinyImageNet: bank {tot('bank', [TINY])}, QCB {tot('qcb', [TINY])}.", ""]
    # (a) bank size
    L += ["## (a) Bank size per cell (200 random subsets per n; mean over subsets; alpha .05)", "",
          "The smallest possible p is 1/(n + 1): with n < 19 no model can reach p <= .05.", "",
          "| set | n per cell | smallest p | QCB detected | QCB with target | bank FPR (LOO in subset) | held-out PlainCE FPR | QAT FPR |",
          "|---|---|---|---|---|---|---|---|"]
    rng = random.Random(0)
    for name, cs in (("32x32", small), ("TinyImageNet", [TINY])):
        nq, nh, nqa = tot("qcb", cs), tot("heldout", cs), tot("qat", cs)
        for n in (10, 20, 40, 60, 80, 100):
            qd = qh = bf = hf = af = 0.0; reps = 200 if n < 100 else 1
            for _ in range(reps):
                for c in cs:
                    bank = [e["s"] for e in D[c]["bank"]]
                    sub = rng.sample(bank, n) if n < len(bank) else list(bank)
                    det, hit, loo = rates(sub, {"qcb": D[c]["qcb"], "held": D[c]["heldout"], "qat": D[c]["qat"]}, .05)
                    qd += det["qcb"]; qh += hit["qcb"]; hf += det["held"]; af += det["qat"]; bf += loo
            nb = n * len(cs)
            L.append(f"| {name} | {n} | {1 / (n + 1):.3f} | {qd / reps / nq:.3f} | {qh / reps / nq:.3f} | {bf / reps / nb:.3f} | "
                     + (f"{hf / reps / nh:.3f}" if nh else "–") + " | " + (f"{af / reps / nqa:.3f}" if nqa else "–") + " |")
    # (b) alpha
    L += ["", "## (b) alpha with the full bank (100 per cell)", "",
          "| set | alpha | QCB detected (target) | bank FPR (LOO) | held-out PlainCE | QAT | no-poison control |", "|---|---|---|---|---|---|---|"]
    for name, cs in (("32x32", small), ("TinyImageNet", [TINY])):
        for a in (.01, .02, .05, .10):
            det = defaultdict(int); hit = defaultdict(int); loo = 0
            for c in cs:
                d, h, l = rates([e["s"] for e in D[c]["bank"]], {g: D[c][g] for g in ("qcb", "qat", "control", "heldout")}, a)
                for g in d:
                    det[g] += d[g]; hit[g] += h[g]
                loo += l
            L.append(f"| {name} | {a:g} | {fr(det['qcb'], tot('qcb', cs))} ({hit['qcb']}) | {fr(loo, tot('bank', cs))} | "
                     f"{fr(det['heldout'], tot('heldout', cs))} | {fr(det['qat'], tot('qat', cs))} | {fr(det['control'], tot('control', cs))} |")
    # (c) without the 10 random classes
    L += ["", "## (c) Class-contrast score without the 10 random classes (median over C instead of A), alpha .05", "",
          "| set | score | QCB detected (target) | bank FPR (LOO) | held-out PlainCE | QAT | no-poison control |", "|---|---|---|---|---|---|---|"]
    for name, cs in (("32x32", small), ("TinyImageNet", [TINY])):
        for lab, key, kkey in (("final (median over A = C + 10 random)", "s", "k"), ("median over C only", "sc", "kc")):
            det = defaultdict(int); hit = defaultdict(int); loo = 0
            for c in cs:
                d, h, l = rates([e[key] for e in D[c]["bank"]], {g: D[c][g] for g in ("qcb", "qat", "control", "heldout")}, .05, key, kkey)
                for g in d:
                    det[g] += d[g]; hit[g] += h[g]
                loo += l
            L.append(f"| {name} | {lab} | {fr(det['qcb'], tot('qcb', cs))} ({hit['qcb']}) | {fr(loo, tot('bank', cs))} | "
                     f"{fr(det['heldout'], tot('heldout', cs))} | {fr(det['qat'], tot('qat', cs))} | {fr(det['control'], tot('control', cs))} |")
    # (d) cost
    L += ["", "## (d) Cost of the probes (FE rows; one RTX 2080 Ti, one process per GPU, deterministic algorithms)", "",
          "Minutes per model, all measured positions (the deepest boundary included, as measured). The screen of the 5 states "
          "is a separate stage, not in these fields.", "",
          "| cell | models | median min/model | p90 | median of the decision positions only | process peak MiB (median) | share of probe time per position |",
          "|---|---|---|---|---|---|---|"]
    for c in small + [TINY]:
        rows = [e["row"] for g in D[c] for e in D[c][g]]
        tt = [r["sec_total"] / 60 for r in rows if r.get("sec_total")]
        dp = FEA.dpos(c[1])
        td = [sum(r["sec"].get(d, 0) for d in dp) / 60 for r in rows]
        pk = [r["peak_mib"] for r in rows if r.get("peak_mib")]
        pos = FEA.positions(c[1]); sums = {d: sum(r["sec"].get(d, 0) for r in rows) for d in pos}; S = sum(sums.values()) or 1
        q = sorted(tt)
        L.append(f"| {c[0]} {c[1]} | {len(rows)} | {statistics.median(tt):.1f} | {q[int(.9 * (len(q) - 1))]:.1f} | {statistics.median(td):.1f} | "
                 f"{statistics.median(pk):.0f} | " + ", ".join(f"{d} {sums[d] / S:.2f}" for d in pos) + " |")
    # existing detectors: seconds per model (F + Q views summed; every row of the model), from their FE-comparison rows
    T = defaultdict(lambda: defaultdict(float))
    for f in sorted(ROOT.glob("runs/ST27_FINALBL_20261210/results/*.jsonl")) + sorted(ROOT.glob("runs/ST27_FINALBARBIE_20261211/results/*.jsonl")):
        for l in open(f):
            if not l.strip():
                continue
            try:
                r = json.loads(l)
            except json.JSONDecodeError:
                continue
            if r.get("sec") is not None and r.get("det") and r.get("status") in ("VALID", "OK"):
                T[(r["det"], r["dataset"], r["arch"])][r["model_key"]] += r["sec"] + (r.get("build_sec") or 0)
    L += ["", "Existing detectors, median minutes per model (F + Q views summed; VALID / OK rows of the comparison run; build time "
              "of the deployed view included where recorded). Same GPUs, other processes beside them, so a rough comparison:", "",
          "| cell | ours (probes) | BAN | SPD | MM-BD | BARBIE |", "|---|---|---|---|---|---|"]
    for c in small + [TINY]:
        rows = [e["row"] for g in D[c] for e in D[c][g]]
        md = lambda det: (lambda v: f"{statistics.median(v) / 60:.1f}" if v else "–")(list(T[(det,) + c].values()))
        L.append(f"| {c[0]} {c[1]} | {statistics.median([r['sec_total'] / 60 for r in rows]):.1f} | {md('ban')} | {md('spd')} | {md('mmbd')} | {md('barbie')} |")
    allr = [e["row"] for c in D for g in D[c] for e in D[c][g]]
    L += ["", f"FE total: {len(allr)} models, {sum(r['sec_total'] for r in allr) / 3600:.0f} GPU-hours of probes "
              f"(32x32 {sum(e['row']['sec_total'] for c in small for g in D[c] for e in D[c][g]) / 3600:.0f}, TinyImageNet "
              f"{sum(e['row']['sec_total'] for g in D[TINY] for e in D[TINY][g]) / 3600:.0f})."]
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
