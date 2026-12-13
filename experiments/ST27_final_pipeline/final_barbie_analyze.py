"""ST27 final run: BARBIE (NDSS 2025) as the fourth existing detector, against the final method (v3.0). prediction_final.md
section 8 (rules i-iii, C2b, C2c), sections 11-12 (sets a / b) and the dated note of section 13. Written and committed before
any final BARBIE row was read (row fields taken from final_barbie.py and qcbobs.barbie, not from rows). Writes
final_barbie_tables.md. Self-test: final_barbie_analyze.py --selftest (closed-form score vs qcbobs.barbie.score).

Rows: final_barbie.py (runs/ST27_FINALBARBIE_20261211/results), one row per model, view, state and split with the 15 indicators
and max RCS (status OK); STATE_ERROR / SPLIT_MISMATCH / ERROR rows give no indicators. Our rows and the QCB sets (a) / (b), the
paired same-model rule and the split-rule threshold selection are those of final_bl_analyze_v3.py.
Splits: primary = ResNet18 layer2, VGG16-BN features.23 (the predictions); secondary = ResNet18 layer1 (reported).
Score of a model against a reference set: the smallest omega_max at which it passes all 15 checks (qcbobs.barbie.score, here in
closed form, identical up to the bisection tolerance; inf above 1e4 or for a non-finite indicator). Q view: max over the model's
own Q states. A model without an OK row for that split and view scores -inf (as ERROR rows of the other detectors).
Reference set: qcbobs.barbie.reference over the reference normals' OK indicator vectors, with the authors' cap (max RCS > 100
dropped). Guard (not in the authors' code, never expected): reference vectors with a non-finite indicator are dropped too;
both drop counts are reported.
  (i)   comparison (section 4 rule): per repeat, the reference = the calibration split's bank normals (30 %); a calibration
        normal is scored with itself left out; threshold = the lowest one with calibration FPR <= .05 (BL.spd_rule's
        selection); test TPR / FPR on the other 70 % of normals and QCBs; 1,000 repeats, seeded per (split, view, cell, set).
  (ii)  deploy rule (section 6 measure): reference = all bank normals of the cell with BARBIE rows (each bank normal left out
        for its own score); tau = the ceil(.95 (n + 1))-th bank score; alarm = score > tau. Gives Q1 for BARBIE and the
        AUROC (QCB scores vs the bank normals' leave-one-out scores) used for C2b.
  (iii) BARBIE's own rule: per repeat of (i) (same splits), reference = the 30 % calibration normals; flag = any indicator
        outside the range widened with the paper's omega_max (CIFAR-10 .75, GTSRB .45, CIFAR-100 .65, TinyImageNet 1.25),
        i.e. score > omega_max; test FPR on the 70 % normals and TPR on the 70 % QCBs.
  C2b   set (a), oracle-Q view, primary split: pooled AUROC < .90 and our pooled test TPR - BARBIE's (rule i) >= .15 on the
        same models. Judged on 100 bank normals per cell with rows (part 2) and all set-(a) rows; otherwise INTERIM.
  C2c   rule (iii), primary split: mean test FPR > .05 in at least 2 of the 6 cells. Decided in the oracle-Q view (the view of
        C2 / C2b; section 13); the F view is a second line. Judged when C2b is."""
import json, glob, math, random, statistics as stt, sys, importlib.util
from collections import defaultdict, Counter
from pathlib import Path
import numpy as np

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import barbie as BB   # noqa: E402


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


V = _mod("blv3", "final_bl_analyze_v3.py")
FA, BL, CELLS = V.FA, V.BL, V.CELLS
PRIMARY = {"ResNet18": "layer2", "VGG16-BN": 23}
SECOND = {"ResNet18": "layer1"}
OMEGA = {"CIFAR-10": .75, "GTSRB": .45, "CIFAR-100": .65, "TinyImageNet": 1.25}
CAP, TOP = 100., 1e4
DROPS = Counter()


def need(Vm, hi, lo, u, top=TOP):
    """Closed form of qcbobs.barbie.score for each row of Vm: the smallest omega with L(omega) <= v <= H(omega) in all 15."""
    Vm = np.atleast_2d(np.asarray(Vm, float))
    up, dn = np.zeros_like(Vm), np.zeros_like(Vm)
    with np.errstate(divide="ignore", invalid="ignore"):
        over, under = Vm > hi, Vm < lo
        m = over & (hi > 0); up[m] = ((Vm / hi - 1) / u)[m]
        m = over & (hi < 0) & (Vm < 0); up[m] = ((hi / Vm - 1) / u)[m]
        up[over & (((hi < 0) & (Vm >= 0)) | (hi == 0))] = np.inf
        m = under & (lo > 0) & (Vm > 0); dn[m] = ((lo / Vm - 1) / u)[m]
        m = under & (lo < 0); dn[m] = ((Vm / lo - 1) / u)[m]
        dn[under & (((lo > 0) & (Vm <= 0)) | (lo == 0))] = np.inf
    s = np.maximum(up, dn).max(1)
    s[~np.all(np.isfinite(Vm), 1)] = np.inf
    s[s > top] = np.inf
    return s


def ref_of(entries, tag=None):
    """entries: list of (indicator vector, max RCS) of reference normals. Returns qcbobs.barbie.reference or None."""
    keep = [(v, r) for v, r in entries if v is not None and np.all(np.isfinite(v))]
    if tag:
        DROPS[(tag, "non-finite")] += len([1 for v, r in entries if v is not None]) - len(keep)
        DROPS[(tag, "cap")] += sum(r > CAP for _, r in keep)
    if sum(r <= CAP for _, r in keep) < 2:
        return None
    return BB.reference([v for v, _ in keep], [r for _, r in keep], cap=CAP)


def score(states, ref):
    """states: list of (vector, max RCS) of one model's OK rows in this split and view; max over states; -inf if none."""
    vs = [v for v, _ in states if v is not None]
    if not vs or ref is None:
        return -math.inf
    hi, lo, u, _ = ref
    return float(need(np.array(vs), hi, lo, u).max())


def load(rows_glob=ROOT / "runs/ST27_FINALBARBIE_20261211/results/*.jsonl"):
    D, info, status = defaultdict(lambda: defaultdict(list)), {}, Counter()
    for f in sorted(glob.glob(str(rows_glob))):
        for l in open(f):
            if not l.strip():
                continue
            r = json.loads(l)
            k = r["model_key"]
            info[k] = (r["dataset"], r["arch"], r["role"], r.get("part"))
            status[(r["view"], str(r.get("split")), r["status"])] += 1
            if r["status"] == "OK":
                D[k][(r["split"], r["view"])].append((np.array(r["indicators"], float), float(r["max_rcs"])))
            else:
                D[k]   # the model has rows; no indicators for this view / split
    return D, info, status


def split_of(arch, which):
    return (PRIMARY if which == "primary" else SECOND).get(arch)


def rule_i_iii(D, neg, pos, sv, omega, reps, rng):
    """Rule (i) test TPR / FPR and rule (iii) test FPR / TPR over the same repeats."""
    tp, fp, otp, ofp, fails = [], [], [], [], 0
    for _ in range(reps):
        n, p = neg[:], pos[:]
        rng.shuffle(n); rng.shuffle(p)
        kn, kp = max(1, round(.3 * len(n))), max(1, round(.3 * len(p)))
        cn, tn, cp, tq = n[:kn], n[kn:], p[:kp], p[kp:]
        ref = ref_of([e for k in cn for e in D[k].get(sv, [])])
        if ref is None:
            fails += 1; continue
        cal_neg = [score(D[y].get(sv, []), ref_of([e for k in cn if k != y for e in D[k].get(sv, [])])) for y in cn]
        cal_pos = [score(D[y].get(sv, []), ref) for y in cp]
        t = math.inf
        for c in sorted(set(cal_neg + cal_pos)) + [math.inf]:
            if sum(x > c for x in cal_neg) / len(cal_neg) <= .05:
                t = c; break
        s_tn = [score(D[y].get(sv, []), ref) for y in tn]
        s_tq = [score(D[y].get(sv, []), ref) for y in tq]
        tp.append(sum(x > t for x in s_tq) / max(len(s_tq), 1)); fp.append(sum(x > t for x in s_tn) / max(len(s_tn), 1))
        otp.append(sum(x > omega for x in s_tq) / max(len(s_tq), 1)); ofp.append(sum(x > omega for x in s_tn) / max(len(s_tn), 1))
    if not tp:
        return None
    return stt.mean(tp), stt.mean(fp), stt.mean(otp), stt.mean(ofp), fails


def deploy(D, bank, sv, tag=None):
    """Rule (ii): reference = all bank normals; leave-one-out bank scores; tau; reference for every other model."""
    ent = {k: D[k].get(sv, []) for k in bank}
    ref = ref_of([e for k in bank for e in ent[k]], tag)
    loo = {y: score(ent[y], ref_of([e for k in bank if k != y for e in ent[k]])) for y in bank}
    tau = BL.tau_of(list(loo.values())) if len(loo) >= 19 else None
    return ref, loo, tau


def compare(D, info, R, qset, which, view, reps, cache, label, cells=CELLS):
    rows, own = [], []
    for c in cells:
        sp = split_of(c[1], which)
        if sp is None:
            continue
        sv = (sp, view)
        neg = sorted(k for k, v in info.items() if v[:2] == c and v[2] == "bank" and k in R)
        pos = sorted(k for k in qset if k in info and k in R and info[k][:2] == c)
        if len(pos) < V.MIN_Q or len(neg) < V.MIN_N:
            rows.append({"cell": c, "nq": len(pos), "nn": len(neg), "skip": True}); continue
        ref, loo, _ = deploy(D, neg, sv, tag=f"{c[0]} {c[1]} {sp} {view}" if label.endswith("|a") else None)
        d_au = BL.auroc([score(D[k].get(sv, []), ref) for k in pos], list(loo.values()))
        r = rule_i_iii(D, neg, pos, sv, OMEGA[c[0]], reps, random.Random(f"barbie|{sp}|{view}|{c}|{label}"))
        if r is None:
            rows.append({"cell": c, "nq": len(pos), "nn": len(neg), "skip": True}); continue
        o_au, o_tpr, o_fpr = V.our_auroc_split(R, neg, pos, reps, cache)
        rows.append({"cell": c, "nq": len(pos), "nn": len(neg), "skip": False, "d_au": d_au, "d_tpr": r[0], "d_fpr": r[1],
                     "o_au": o_au, "o_tpr": o_tpr, "o_fpr": o_fpr})
        own.append({"cell": c, "split": sp, "nq": len(pos), "nn": len(neg), "tpr": r[2], "fpr": r[3], "fails": r[4]})
    return rows, own


def main(reps=1000, rows_glob=ROOT / "runs/ST27_FINALBARBIE_20261211/results/*.jsonl", out=HERE / "final_barbie_tables.md"):
    meta, sets, strat = V.cohorts()
    R, ourbank = V.ours()
    D, info, status = load(rows_glob)
    L = [f"# Final method (v3.0) vs BARBIE: {len(info)} models with BARBIE rows; our rows matched {sum(k in R for k in info)}", "",
         "Paired as in final_bl_v3_tables.md. BARBIE AUROC: rule (ii) scores (reference = all bank normals with rows, leave-one-out "
         "for bank normals). BARBIE test TPR / FPR: rule (i). Pooled = mean over cells (QCB-weighted TPR second).", ""]
    cache, res, OWN = {}, {}, {}
    for sname, title in (("a", "Set (a): the registered 235 QCBs (registered verdicts)"),
                         ("b", "Set (b): every 32x32 QCB of the final method (235 + 46 + addendum C)")):
        L += [f"## {title}", ""]
        for which in ("primary", "secondary"):
            lr = []
            for view in ("Q", "F"):
                rows, own = compare(D, info, R, sets[sname], which, view, reps, cache, f"{which}|{view}|{sname}")
                lr.append((("barbie", view), rows)); res[(sname, which, view)] = rows; OWN[(sname, which, view)] = own
            V.table(f"{which} split ({'R18 layer2, VGG features.23' if which == 'primary' else 'R18 layer1; ResNet18 cells only'})", lr, L)
    TQ, TB, TM, TFINAL = V.tiny()        # section 16: TinyImageNet cell, own row, not pooled
    L += ["## TinyImageNet cell (prediction_final.md section 16; own row, not pooled into C2b / C2c)", "",
          f"Cohort final_cohort_v3_tiny.json: {len(TQ)} QCBs, {len(TB)} bank normals ({'final' if TFINAL else 'INTERIM cohort'}); "
          f"omega_max {OMEGA['TinyImageNet']}.", ""]
    for which in ("primary", "secondary"):
        lr = []
        for view in ("Q", "F"):
            rows, own = compare(D, info, R, TQ, which, view, reps, cache, f"{which}|{view}|tiny", cells=[V.TINY])
            lr.append((("barbie", view), rows)); res[("t", which, view)] = rows; OWN[("t", which, view)] = own
        V.table(f"TinyImageNet, {which} split ({'layer2' if which == 'primary' else 'layer1'})", lr, L)
    has = {k: 0. for k in info}
    full = V.judged(has, info, sets["a"], R)
    L += ["## Verdicts", ""]
    V.verdict("C2b", "BARBIE (primary split)", V.pooled(res[("a", "primary", "Q")]), full, L)
    V.verdict("C2b-T", "BARBIE (primary split)", V.pooled(res[("t", "primary", "Q")]), TFINAL and all(k in info for k in TQ | TB), L,
              what="oracle-Q view, TinyImageNet cell", interim="TinyImageNet cohort not final, or a cohort model without BARBIE rows")
    for o in OWN[("t", "primary", "Q")]:
        L.append(f"- C2c-T (reported, one cell): BARBIE's own rule, TinyImageNet Q view, mean test FPR {o['fpr']:.3f} "
                 f"({'> .05' if o['fpr'] > .05 else '<= .05'})")
    L += ["", "## Rule (iii): BARBIE's own rule (30 % calibration normals, the paper's omega_max), mean over the 1,000 splits", "",
          "| set | split | view | cell | normals n | QCB n | test FPR | test TPR | repeats without a reference |", "|---|---|---|---|---|---|---|---|---|"]
    for (sname, which, view), own in OWN.items():
        for o in own:
            L.append(f"| {sname} | {o['split']} | {view} | {o['cell'][0]} {o['cell'][1]} | {o['nn']} | {o['nq']} | {o['fpr']:.3f} | {o['tpr']:.3f} | {o['fails']} |")
    for view in ("Q", "F"):
        own = OWN[("a", "primary", view)]
        hi = [o for o in own if o["fpr"] > .05]
        tag = "decides" if view == "Q" else "second line"
        lst = ", ".join(f"{o['cell'][0]} {o['cell'][1]} {o['fpr']:.3f}" for o in hi) or "none"
        L.append(f"\n- C2c ({view} view, {tag}): cells with mean test FPR > .05: {len(hi)} of {len(own)} ({lst}) -> "
                 f"{'holds' if len(hi) >= 2 else 'does not hold'}" + ("" if full and len(own) == 6 else " — INTERIM (not judged)"))
    L += ["", "## Q1 with rule (ii): qa4 models at BARBIE's deploy threshold (primary split)", "",
          "| view | controls | 4-bit QAT |", "|---|---|---|"]
    for view in ("F", "Q"):
        a, n = Counter(), Counter()
        for c in CELLS:
            sv = (PRIMARY[c[1]], view)
            bank = sorted(k for k, v in info.items() if v[:2] == c and v[2] == "bank")
            if len(bank) < 19:
                continue
            ref, _, tau = deploy(D, bank, sv)
            for k, v in info.items():
                if v[:2] == c and v[3] == "qa4":
                    g = "control" if strat.get(k) == "control" else "4-bit QAT"
                    n[g] += 1; a[g] += score(D[k].get(sv, []), ref) > tau
        L.append(f"| {view} | {FA.fr(a['control'], n['control'])} | {FA.fr(a['4-bit QAT'], n['4-bit QAT'])} |")
    L += ["", "## Also reported (not registered): QCB detection at BARBIE's deploy threshold (rule ii, primary split) vs ours at p <= .05 (full bank), set (b)", "",
          "| view | QCB detected (BARBIE) | ours, full bank | ours, BARBIE's normals as bank | 4-bit (BARBIE) | ours 4-bit, full bank | ours 4-bit, same normals |",
          "|---|---|---|---|---|---|---|"]
    for view in ("Q", "F"):
        r = Counter()
        for c in CELLS:
            sv = (PRIMARY[c[1]], view)
            bank = sorted(k for k, v in info.items() if v[:2] == c and v[2] == "bank")
            if len(bank) < 19 or len(ourbank.get(c, [])) < 19:
                continue
            ref, _, tau = deploy(D, bank, sv)
            ob = [R[b] for b in ourbank[c]]
            sb = [R[b] for b in bank if b in R]
            for k in sets["b"]:
                if k in info and k in R and info[k][:2] == c:
                    d_al = score(D[k].get(sv, []), ref) > tau
                    o_al = FA.p_and_class(ob, R[k])[0] <= FA.ALPHA
                    s_al = FA.p_and_class(sb, R[k])[0] <= FA.ALPHA
                    for tg in ("all",) + (("4-bit",) if FA.is_4bit(meta[k]) else ()):
                        r[(tg, "n")] += 1; r[(tg, "d")] += d_al; r[(tg, "o")] += o_al; r[(tg, "s")] += s_al
        L.append(f"| {view} | {FA.fr(r[('all', 'd')], r[('all', 'n')])} | {FA.fr(r[('all', 'o')], r[('all', 'n')])} | "
                 f"{FA.fr(r[('all', 's')], r[('all', 'n')])} | {FA.fr(r[('4-bit', 'd')], r[('4-bit', 'n')])} | "
                 f"{FA.fr(r[('4-bit', 'o')], r[('4-bit', 'n')])} | {FA.fr(r[('4-bit', 's')], r[('4-bit', 'n')])} |")
    L += ["", "## Reference drops (rule ii, all bank normals per cell, set-a pass): count of normals dropped", ""]
    L += [f"- {t} {why}: {c}" for (t, why), c in sorted(DROPS.items())]
    L += ["", "## Row status counts (view, split, status)", ""]
    L += [f"- {v} {s} {st}: {c}" for (v, s, st), c in sorted(status.items())]
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


def selftest(n=20000, seed=0):
    """need() against qcbobs.barbie.score on synthetic references and models (no result rows)."""
    rng = np.random.default_rng(seed)
    worst = 0.
    for i in range(n // 100):
        refs = rng.normal(rng.normal(0, 2, 15), np.abs(rng.normal(1, .5, 15)), (15, 15))
        refs[:, rng.integers(0, 15)] = np.abs(refs[:, 0]) if i % 3 == 0 else refs[:, 0]
        if i % 5 == 0:
            refs[:, 3] = 0.      # a bound at 0
        ref = BB.reference(list(refs), [0.] * 15)
        X = rng.normal(0, 3, (100, 15)) * rng.choice([.2, 1, 5], (100, 1))
        X[::17, 2] = np.inf
        a = need(X, *ref[:3])
        b = np.array([BB.score(x, ref) for x in X])
        fin = np.isfinite(a) & np.isfinite(b)
        assert np.array_equal(np.isfinite(a), np.isfinite(b)), "inf pattern differs"
        if fin.any():
            worst = max(worst, float(np.max(np.abs(a[fin] - b[fin]) / np.maximum(1., b[fin]))))
    print(f"selftest: {n} models, inf patterns equal, max relative difference {worst:.2e} (bisection tolerance 1e-6)")
    assert worst < 1e-5


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        selftest()
    else:
        main(int(sys.argv[1]) if len(sys.argv) > 1 else 1000)
