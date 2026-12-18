"""ST27 final method (v3.0) vs MM-BD, BAN and SPD (prediction_final.md sections 4, 6, 11, 12 and the dated note of section 13;
prediction_final_v3.md section 4: "C2 / C2b: as registered ... with c as our score"). Written and committed before any
existing-detector row of the final cohort was read (row fields taken from final_baselines.py, not from rows). The v2.7 version
(final_bl_analyze.py, score M) stays as committed. Writes final_bl_v3_tables.md. BARBIE: final_barbie_analyze.py (same helpers).

Rows: final_baselines.py (runs/ST27_FINALBL_20261210/results; parts 1, 2, qa4, v3add, v3addC); final_v30.py
(runs/ST27_FINALV3_20261211/results). Cells: the six 32x32 cells; the TinyImageNet cell (section 16, FB_PART=tiny) is
a separate row, not pooled, with its own verdict C2-T on the final TinyImageNet cohort.
Detector score: raw_score, higher = more suspicious; ERROR / UNSUPPORTED / STATE_ERROR = -inf (ST21; BAN in BN-folded states
counts as unsupported, never dropped). Q view: a QCB's score is the max over its own Q states; a bank normal has one dealt state.

QCB sets (section 11): (a) the registered 235 (final_cohort.json role qcb) -> the registered verdicts; (b) every QCB our method
is measured on in the 32x32 cells: final_cohort_v3.json role qcb (281) + final_cohort_v3_addC.json (section 12).
Same models (section 4: "read on exactly the same models"): for each detector and view, the comparison uses the QCBs and the
bank normals that have rows of that detector and of ours; our c is computed on exactly those models (paired columns).
  AUROC      detector: QCB vs bank normals on the score. Ours: the registered AUROC of c (final_analyze_v3.auroc_c) with
             those bank normals as the bank.
  split rule section 4: 1,000 repeats, 30 % of the normals and of the QCBs calibrate the lowest threshold with calibration
             FPR <= .05 (and so the highest calibration TPR); test TPR / FPR on the other 70 %. Detector: the committed
             final_bl_analyze.spd_rule, seeded per (detector, view, cell, set). Ours: final_analyze_v3.split_rule (score
             1 - p against the calibration normals, calibration normals leave-one-out), with those normals as the bank.
  pooled     the mean over cells of the cell values (as in final_bl_analyze.py); the QCB-weighted mean is a second column.
             A cell enters with >= 5 QCBs and >= 10 normals.
  C2         set (a), oracle-Q view: each of MM-BD, BAN, SPD has pooled AUROC < .90, and our pooled test TPR exceeds the
             detector's by >= .15 on the same models. Judged only when all six cells have 100 bank normals with rows (part 2)
             and every set-(a) QCB has rows; otherwise INTERIM (shown, not judged). A detector with AUROC >= .90 in the Q
             view drops challenge 2 for that detector (registered consequence).
  Q1         (section 6) alarm rate of the qa4 models (no-poison controls; 4-bit QAT normals) at each detector's deploy
             threshold = the ceil(.95 (n + 1))-th smallest score of the cell's bank normals with rows for that detector and
             view; ours at its registered rule (p <= .05 against the cell's full bank of 100, final_analyze_v3).
             The registered prediction names v2.7; the final method takes its place (prediction_final_v3.md section 4).
  Also reported (not registered): QCB detection at each detector's deploy threshold vs ours at its rule (full bank) and
  vs ours with the detector's normals as the bank (same normals: a matched false-alarm level, since the split rule gives
  our c a higher test FPR than a raw score when the calibration split is small: the two arms can share the top rank),
  overall and 4-bit; row status counts per detector and view."""
import json, glob, math, random, statistics as stt, importlib.util, sys
from collections import defaultdict, Counter
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


FA = _mod("fa3", "final_analyze_v3.py")           # c, p, AUROC of c, split rule, Clopper-Pearson, metadata
BL = _mod("bl27", "final_bl_analyze.py")          # committed detector score rule, spd_rule, tau_of, auroc
CELLS = [(d, a) for d in ("CIFAR-100", "GTSRB", "CIFAR-10") for a in ("ResNet18", "VGG16-BN")]
DETS = ("mmbd", "ban", "spd")
MIN_Q, MIN_N = 5, 10
TINY = ("TinyImageNet", "ResNet18")     # prediction_final.md section 16: own row, not pooled into C2


def tiny():
    """TinyImageNet cohort (final_cohort_v3_tiny.json): QCB keys, bank keys, records, whether the cohort is final."""
    f = HERE / "final_cohort_v3_tiny.json"
    co = json.loads(f.read_text()) if f.exists() else {"final": False, "models": []}
    return ({m["model_key"] for m in co["models"] if m["role"] == "qcb"}, {m["model_key"] for m in co["models"] if m["role"] == "bank"},
            {m["model_key"]: m for m in co["models"]}, bool(co.get("final")))


def cohorts():
    reg = json.loads((HERE / "final_cohort.json").read_text())["models"]
    v3 = json.loads((HERE / "final_cohort_v3.json").read_text())["models"]
    addc = json.loads((HERE / "final_cohort_v3_addC.json").read_text())["models"] if (HERE / "final_cohort_v3_addC.json").exists() else []
    meta = {m["model_key"]: m for m in reg + v3 + addc}
    sets = {"a": {m["model_key"] for m in reg if m["role"] == "qcb"},
            "b": {m["model_key"] for m in v3 + addc if m["role"] == "qcb"}}
    strat = {m["model_key"]: m.get("stratum") for m in reg if m["role"] == "quantadj"}
    return meta, sets, strat


def ours():
    R = FA.rows(ROOT / "runs/ST27_FINALV3_20261211/results/*.jsonl")
    v3 = json.loads((HERE / "final_cohort_v3.json").read_text())["models"]
    bank = defaultdict(list)
    for m in v3:
        if m["role"] == "bank" and m["model_key"] in R:
            bank[(m["dataset"], m["arch"])].append(m["model_key"])
    return R, bank


OOMRERUN = ROOT / "runs/ST27_FINALBL_20261210/oomrerun/fb_oomrerun_*.jsonl"
REPLACED = Counter()     # set by det_scores: original rows dropped for re-measured (model, detector) pairs, by detector


def _rows(g):
    for f in sorted(glob.glob(str(g))):
        for l in open(f):
            if l.strip():
                yield json.loads(l)


def det_scores(rows_glob, det_key=lambda r: (r["det"], r["view"]), score=BL.sc, rerun_glob=OOMRERUN):
    """(det, view) -> key -> max score over the key's rows; key -> (dataset, arch, role, part); status counts.
    prediction_final.md section 14: a (model, detector) pair with rows in the re-measurement files (rerun_glob) is read from
    those rows only; its rows in rows_glob are dropped (kept on disk, counted in REPLACED). The re-measurement files live in
    their own folder, because final_baselines.py skips a model that already has rows of the detector in its output folder."""
    S, info, status = defaultdict(dict), {}, Counter()
    rerun = list(_rows(rerun_glob)) if rerun_glob else []
    redo = {(r["model_key"], r["det"]) for r in rerun}
    REPLACED.clear()
    main = []
    for r in _rows(rows_glob):
        if (r["model_key"], r["det"]) in redo:
            REPLACED[r["det"]] += 1
        else:
            main.append(r)
    for r in main + rerun:
        k, dk = r["model_key"], det_key(r)
        info[k] = (r["dataset"], r["arch"], r["role"], r.get("part"))
        S[dk][k] = max(S[dk].get(k, -math.inf), score(r))
        status[(dk, r.get("status"))] += 1
    return S, info, status


def our_auroc_split(R, bank_keys, q_keys, reps, cache):
    key = (frozenset(bank_keys), frozenset(q_keys))
    if key not in cache:
        b, q = [R[k] for k in sorted(bank_keys)], [R[k] for k in sorted(q_keys)]
        au = FA.auroc_c(b, q)
        fpr, tpr = FA.split_rule(b, q, reps=reps)
        cache[key] = (au, tpr, fpr)
    return cache[key]


def compare(score, info, R, sets, cellset, reps, cache, label):
    """Per cell and pooled paired comparison of one detector-view score map with ours. Returns rows of dicts."""
    out = []
    for c in cellset:
        neg = [k for k, v in info.items() if v[:2] == c and v[2] == "bank" and k in score and k in R]
        pos = [k for k in sets if k in score and k in R and info.get(k, (None,))[:2] == c]
        if len(pos) < MIN_Q or len(neg) < MIN_N:
            out.append({"cell": c, "nq": len(pos), "nn": len(neg), "skip": True})
            continue
        rng = random.Random(f"{label}|{c}")
        d_au = BL.auroc([score[k] for k in pos], [score[k] for k in neg])
        d_tpr, d_fpr = BL.spd_rule([score[k] for k in pos], [score[k] for k in neg], rng, reps)
        o_au, o_tpr, o_fpr = our_auroc_split(R, neg, pos, reps, cache)
        out.append({"cell": c, "nq": len(pos), "nn": len(neg), "skip": False, "d_au": d_au, "d_tpr": d_tpr, "d_fpr": d_fpr,
                    "o_au": o_au, "o_tpr": o_tpr, "o_fpr": o_fpr})
    return out


def pooled(rows):
    ok = [r for r in rows if not r["skip"]]
    if not ok:
        return None
    w = sum(r["nq"] for r in ok)
    P = {k: stt.mean(r[k] for r in ok) for k in ("d_au", "d_tpr", "d_fpr", "o_au", "o_tpr", "o_fpr")}
    P.update({"w_" + k: sum(r[k] * r["nq"] for r in ok) / w for k in ("d_tpr", "o_tpr")})
    P["cells"], P["nq"], P["nn"] = len(ok), w, sum(r["nn"] for r in ok)
    return P


def table(name, label_rows, L):
    L += [f"### {name}", "", "| detector | view | cell | QCB n | normals n | det AUROC | det test TPR | det test FPR | ours AUROC of c | ours test TPR | ours test FPR | TPR diff (ours - det) |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for (det, view), rows in label_rows:
        for r in rows:
            c = f"{r['cell'][0]} {r['cell'][1]}"
            if r["skip"]:
                L.append(f"| {det} | {view} | {c} | {r['nq']} | {r['nn']} | (too few) | | | | | | |")
            else:
                L.append(f"| {det} | {view} | {c} | {r['nq']} | {r['nn']} | {r['d_au']:.3f} | {r['d_tpr']:.3f} | {r['d_fpr']:.3f} | "
                         f"{r['o_au']:.3f} | {r['o_tpr']:.3f} | {r['o_fpr']:.3f} | {r['o_tpr'] - r['d_tpr']:+.3f} |")
        P = pooled(rows)
        if P:
            L.append(f"| **{det}** | **{view}** | **pooled ({P['cells']} cells; mean / QCB-weighted TPR)** | {P['nq']} | {P['nn']} | "
                     f"{P['d_au']:.3f} | {P['d_tpr']:.3f} / {P['w_d_tpr']:.3f} | {P['d_fpr']:.3f} | {P['o_au']:.3f} | "
                     f"{P['o_tpr']:.3f} / {P['w_o_tpr']:.3f} | {P['o_fpr']:.3f} | {P['o_tpr'] - P['d_tpr']:+.3f} |")
    L.append("")


def judged(score, info, sets_a, R):
    """C2 is judged on 100 bank normals per cell (part 2) and every set-(a) QCB with rows."""
    for c in CELLS:
        if sum(1 for k, v in info.items() if v[:2] == c and v[2] == "bank" and k in score and k in R) < 100:
            return False
    return all(k in score for k in sets_a)


def verdict(name, det, P, ok_full, L, au_bound=.90, gap=.15, what="oracle-Q view, set a",
            interim="fewer than 100 normals with rows in some cell, or set-(a) rows missing"):
    if P is None:
        L.append(f"- {name} {det}: no cell with enough rows yet"); return
    tag = "" if ok_full else f" — INTERIM (not judged: {interim})"
    a_ok, g_ok = P["d_au"] < au_bound, P["o_tpr"] - P["d_tpr"] >= gap
    L.append(f"- {name} {det} ({what}): AUROC {P['d_au']:.3f} (< {au_bound}: {'yes' if a_ok else 'no'}); "
             f"ours - det test TPR {P['o_tpr'] - P['d_tpr']:+.3f} (>= {gap}: {'yes' if g_ok else 'no'}) -> "
             f"{'holds' if a_ok and g_ok else 'does not hold'}{tag}"
             + ("" if a_ok else f"; registered consequence: challenge 2 is dropped for {det}"))


def q1(score, info, strat):
    """Alarm rate of qa4 models at the detector's deploy threshold; ours at its registered rule."""
    a = Counter(); n = Counter()
    for c in CELLS:
        neg = [s for k, s in score.items() if info[k][:2] == c and info[k][2] == "bank"]
        if len(neg) < 19:
            continue
        t = BL.tau_of(neg)
        for k, s in score.items():
            if info[k][:2] == c and info[k][3] == "qa4":
                g = "control" if strat.get(k) == "control" else "4-bit QAT"
                n[g] += 1; a[g] += s > t
    return a, n


def our_q1(info_qa4, strat, R, ourbank):
    a = Counter(); n = Counter()
    for k, c in info_qa4.items():
        if k not in R or len(ourbank.get(c, [])) < 19:
            continue
        g = "control" if strat.get(k) == "control" else "4-bit QAT"
        p, _ = FA.p_and_class([R[b] for b in ourbank[c]], R[k])
        n[g] += 1; a[g] += p <= FA.ALPHA
    return a, n


def deploy_detection(score, info, qset, R, ourbank, meta, cells=CELLS):
    """Not registered: QCB alarm rate at the detector's deploy threshold vs ours at its rule (full bank, "o") and ours with
    the detector's normals as the bank ("s": the same normals, so a matched false-alarm level), overall and 4-bit."""
    res = Counter()
    for c in cells:
        nk = [k for k in score if info[k][:2] == c and info[k][2] == "bank"]
        if len(nk) < 19 or len(ourbank.get(c, [])) < 19:
            continue
        t = BL.tau_of([score[k] for k in nk])
        bank = [R[b] for b in ourbank[c]]
        same = [R[b] for b in nk if b in R]
        for k in qset:
            if k in score and k in R and info[k][:2] == c:
                q4 = FA.is_4bit(meta[k])
                p, _ = FA.p_and_class(bank, R[k])
                ps, _ = FA.p_and_class(same, R[k])
                for tag in ("all",) + (("4-bit",) if q4 else ()):
                    res[(tag, "n")] += 1; res[(tag, "d")] += score[k] > t; res[(tag, "o")] += p <= FA.ALPHA
                    res[(tag, "s")] += ps <= FA.ALPHA
    return res


def main(reps=1000, rows_glob=ROOT / "runs/ST27_FINALBL_20261210/results/*.jsonl", out=HERE / "final_bl_v3_tables.md"):
    meta, sets, strat = cohorts()
    R, ourbank = ours()
    S, info, status = det_scores(rows_glob)
    L = [f"# Final method (v3.0) vs MM-BD, BAN, SPD: {len(info)} models with detector rows; our rows matched "
         f"{sum(k in R for k in info)}", "",
         "Paired: each line uses only the QCBs and bank normals with rows of that detector and of ours. Split rule = prediction_final.md "
         "section 4 (30 / 70, 1,000 repeats). Pooled = mean over cells (QCB-weighted TPR second).", ""]
    cache = {}
    res = {}
    for sname, title in (("a", "Set (a): the registered 235 QCBs (registered verdicts)"),
                         ("b", "Set (b): every 32x32 QCB of the final method (235 + 46 + addendum C)")):
        lr = []
        for det in DETS:
            for view in ("Q", "F"):
                rows = compare(S[(det, view)], info, R, sets[sname], CELLS, reps, cache, f"{det}|{view}|{sname}")
                lr.append(((det, view), rows)); res[(sname, det, view)] = rows
        L.append(f"## {title}"); L.append("")
        table("per cell and pooled", lr, L)
    L += ["## Verdicts (prediction_final.md section 4, C2; set a, oracle-Q view)", ""]
    for det in DETS:
        verdict("C2", det, pooled(res[("a", det, "Q")]), judged(S[(det, "Q")], info, sets["a"], R), L)
    L.append("- Set (b) is reported with the same rule (section 11); the registered verdicts use set (a).")
    L += ["", "## Q1: qa4 models at each detector's deploy threshold (cell bank, ceil(.95 (n + 1))-th score); ours at p <= .05 (full bank)", "",
          "| detector | view | controls | 4-bit QAT |", "|---|---|---|---|"]
    for det in DETS:
        for view in ("F", "Q"):
            a, n = q1(S[(det, view)], info, strat)
            L.append(f"| {det} | {view} | {FA.fr(a['control'], n['control'])} | {FA.fr(a['4-bit QAT'], n['4-bit QAT'])} |")
    qa4 = {k: v[:2] for k, v in info.items() if v[3] == "qa4"}
    a, n = our_q1(qa4, strat, R, ourbank)
    L.append(f"| final method (v3.0) | states | {FA.fr(a['control'], n['control'])} | {FA.fr(a['4-bit QAT'], n['4-bit QAT'])} |")
    a_spd, n_spd = q1(S[("spd", "F")], info, strat)
    if n_spd["control"] and n_spd["4-bit QAT"] and n["control"] and n["4-bit QAT"]:
        c1 = a_spd["control"] / n_spd["control"] >= .30 and a_spd["4-bit QAT"] / n_spd["4-bit QAT"] >= .20
        c2 = a["control"] / n["control"] <= .10 and a["4-bit QAT"] / n["4-bit QAT"] <= .10
        full = n_spd["control"] == 24 and n_spd["4-bit QAT"] == 60
        L.append(f"\nQ1 (SPD F view >= .30 controls and >= .20 4-bit QAT; ours <= .10 each): SPD part {'holds' if c1 else 'does not hold'}; "
                 f"ours part {'holds' if c2 else 'does not hold'}" + ("" if full else " — INTERIM (qa4 rows incomplete)")
                 + ". Deploy thresholds use the bank normals with rows (49th of 50 after part 1; recomputed on 100 after part 2).")
    L += ["", "## Also reported (not registered): QCB detection at each detector's deploy threshold vs ours at p <= .05 (full bank), set (b)", "",
          "| detector | view | QCB detected (det) | ours, full bank | ours, the detector's normals as bank | 4-bit QCB (det) | ours 4-bit, full bank | ours 4-bit, same normals |",
          "|---|---|---|---|---|---|---|---|"]
    for det in DETS:
        for view in ("Q", "F"):
            r = deploy_detection(S[(det, view)], info, sets["b"], R, ourbank, meta)
            L.append(f"| {det} | {view} | {FA.fr(r[('all', 'd')], r[('all', 'n')])} | {FA.fr(r[('all', 'o')], r[('all', 'n')])} | "
                     f"{FA.fr(r[('all', 's')], r[('all', 'n')])} | {FA.fr(r[('4-bit', 'd')], r[('4-bit', 'n')])} | "
                     f"{FA.fr(r[('4-bit', 'o')], r[('4-bit', 'n')])} | {FA.fr(r[('4-bit', 's')], r[('4-bit', 'n')])} |")
    # section 16: the TinyImageNet cell, own row, same paired rule; C2-T judged on the final TinyImageNet cohort
    TQ, TB, TM, TFINAL = tiny()
    tbank = dict(ourbank); tbank[TINY] = sorted(k for k in TB if k in R)
    L += ["", "## TinyImageNet cell (prediction_final.md section 16; own row, not pooled into C2)", "",
          f"Cohort final_cohort_v3_tiny.json: {len(TQ)} QCBs, {len(TB)} bank normals ({'final' if TFINAL else 'INTERIM cohort'}).", ""]
    lr = []
    for det in DETS:
        for view in ("Q", "F"):
            rows = compare(S[(det, view)], info, R, TQ, [TINY], reps, cache, f"{det}|{view}|tiny")
            lr.append(((det, view), rows)); res[("t", det, view)] = rows
    table("TinyImageNet ResNet18", lr, L)
    for det in DETS:
        ok = TFINAL and all(k in S[(det, "Q")] for k in TQ | TB)
        verdict("C2-T", det, pooled(res[("t", det, "Q")]), ok, L, what="oracle-Q view, TinyImageNet cell",
                interim="TinyImageNet cohort not final, or a cohort model without rows of this detector")
    L += ["", "Also reported (not registered), TinyImageNet: QCB detection at the detector's deploy threshold vs ours at p <= .05", "",
          "| detector | view | QCB detected (det) | ours, full bank | ours, the detector's normals as bank |", "|---|---|---|---|---|"]
    for det in DETS:
        for view in ("Q", "F"):
            r = deploy_detection(S[(det, view)], info, TQ, R, tbank, {**meta, **TM}, cells=[TINY])
            L.append(f"| {det} | {view} | {FA.fr(r[('all', 'd')], r[('all', 'n')])} | {FA.fr(r[('all', 'o')], r[('all', 'n')])} | "
                     f"{FA.fr(r[('all', 's')], r[('all', 'n')])} |")
    L += ["", "## Row status counts (detector, view, status)", ""]
    L += [f"- {d} {v} {s}: {c}" for ((d, v), s), c in sorted(status.items(), key=lambda x: (x[0][0], str(x[0][1])))]
    L += ["", "Section 14 (CUDA out-of-memory rows): original rows replaced by re-measured rows of the same (model, detector): "
          + (", ".join(f"{d} {c}" for d, c in sorted(REPLACED.items())) or "none") + "."]
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1000)
