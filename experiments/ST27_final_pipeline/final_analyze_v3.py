"""ST27 final run v3.0 analysis (prediction_final_v3.md sections 3–5). Written and committed before any v3 row of the final
cohort is read (tested only on design rows). Rows: runs/ST27_FINALV3_20261211/results/*.jsonl (final_v30.py); cohort:
final_cohort_v3.json. Writes final_v3_tables.md.

Decision: final_rankmax (conformal rank-max over the two depths, alpha .05) against the cell's bank (role bank, n = 100).
  - bank normals: p against the other n - 1 bank normals (leave-one-out) -> the bank false-alarm rate (F1);
  - every other model: p against all n bank normals.
Target identification (F4): the class of the depth with the higher rank in the pool (ties -> the input arm).
AUROC: QCB vs bank on -p (bank normals with their leave-one-out p).
Split rule (prediction_final.md section 4, for the existing-detector comparison): 1,000 random 30 / 70 splits of the bank
  and of the QCBs (seed 0); score = 1 - p against the calibration bank (calibration normals leave-one-out within it);
  threshold = the lowest one with calibration FPR <= .05 and the highest calibration TPR; test FPR / TPR on the 70 %.
Ablations: (a) input depth only and latent depth only (the same rule on one depth); (b) the disagreement baseline if
  runs/ST27_FINALV3_20261211/disagree/*.jsonl exists (a separate pass; score = the largest F-vs-state disagreement over the
  5 states, the same rule with one "depth").
Dated addendum A (2026-12-12, prediction_final_v3.md section 7; committed before any v3 row of the final cohort was read):
  - model metadata (family, trigger, recipe) from Data (MODEL_MANIFEST.csv, info.json), not from the cohort's mixed "fam"
    field; 4-bit = the recipe's quantizer has a 4-bit part (W4A4-EFRAP, IAO-W4A4, QuANTI-fake-W4, QuANTI-fake-W8+W4,
    Grid-int4-*), which fixes is_4bit (the cohort leaves recipe empty for the v2.7 rows);
  - exact (Clopper-Pearson 95 %) intervals; F6 verdict on the pooled Blend and SIG sets, only when n >= 10 per trigger;
  - AUROC of c as registered: per QCB, the share of bank normals with a lower c in the same pool (ties 1/2);
  - the arm behind each alarm; latent fallback counts (models or states without a latent score);
  - F4 under the registered rule (class of the higher-rank arm, ties -> input) and, as a secondary line, the lenient rule
    used for the design basis (either arm's class);
  - held-out benign alarm rate (role heldout, final_cohort_v3_addA.json, H1); test-retest agreement (role retest, rows in
    runs/ST27_FINALV3_20261211/retest/, RT1);
  - offline component ablations from the stored per-state gains (no BN states; no T1 state; no A state; screen-best W only),
    the same D5 rule and the same decision rule with the bank recomputed the same way."""
import csv, json, glob, math, random, re, statistics, importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("rm", HERE / "final_rankmax.py"); RM = importlib.util.module_from_spec(spec); spec.loader.exec_module(RM)
ALPHA = .05
CELLS = [(d, a) for d in ("CIFAR-100", "GTSRB", "CIFAR-10") for a in ("ResNet18", "VGG16-BN")] + [("TinyImageNet", "ResNet18")]
DATA = Path("/workspace/etri_iitp/JS/Data")
_MAN = None


def meta(m):
    """Family, trigger and recipe of a cohort model from Data (manifest family/trigger, info.json recipe)."""
    global _MAN
    if _MAN is None:
        _MAN = {r["data_dir"]: r for r in csv.DictReader(open(DATA / "MODEL_MANIFEST.csv"))}
    r = _MAN.get(m["data_dir"], {})
    try:
        info = json.loads((DATA / m["data_dir"] / "info.json").read_text())
    except OSError:
        info = {}
    trig = r.get("trigger") or m.get("trigger")
    return {"family": r.get("family") or m.get("fam"), "trigger": trig, "recipe": info.get("recipe") or m.get("recipe") or "",
            "patch": bool(trig) and str(trig).startswith("Patch")}


def cp(x, n, a=.05):
    """Clopper-Pearson interval for x of n (bisection on the binomial tail)."""
    if not n:
        return (float("nan"), float("nan"))
    def tail_ge(p, k):      # P[X >= k]
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))
    def solve(f, target):
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if f(mid) < target:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    lo = 0.0 if x == 0 else solve(lambda p: tail_ge(p, x), a / 2)
    hi = 1.0 if x == n else 1 - solve(lambda q: tail_ge(q, n - x), a / 2)
    return lo, hi


def fr(x, n):
    if not n:
        return f"{x}/{n}"
    lo, hi = cp(x, n)
    return f"{x}/{n} ({x / n:.3f} [{lo:.3f}, {hi:.3f}])"


def d5(per, states, gs_key, gh_key):
    """final_v29.d5 (same rule), for the offline component ablations."""
    best = None
    for s in states:
        if s not in per or per[s].get(gs_key) is None:
            continue
        A, C, gs = per[s]["A"], per[s]["C"], per[s][gs_key]
        k = max(C, key=lambda c: gs[A.index(c)])
        c = gs[A.index(k)] - statistics.median([gs[A.index(j)] for j in A if j != k])
        if best is None or c > best[0]:
            best = (c, k, s)
    if best is None:
        return None, None
    _, k, s = best
    A, gh = per[s]["A"], per[s][gh_key]
    return gh[A.index(k)] - statistics.median([gh[A.index(j)] for j in A if j != k]), k


ABLATIONS = {"no BN states (N, Bfp)": lambda st: st[:3], "no T1 state": lambda st: [st[0]] + st[2:],
             "no A state": lambda st: st[:2] + st[3:], "screen-best W only": lambda st: st[:1]}


def ablate(r, name):
    st = ABLATIONS[name](list(r["states"]))
    a, ka = d5(r["per"], st, "gsel", "gho")
    l, kl = d5(r["per"], st, "lsel", "lho")
    return {"M_A": a, "k_A": ka, "M_L": l, "k_L": kl}


def rows(pattern):
    d = {}
    for f in sorted(glob.glob(str(pattern))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def pair(r, depth="both"):
    a, l = r.get("M_A"), r.get("M_L")
    if depth == "input":
        return (a, None)
    if depth == "latent":
        return (l if l is not None else a, None)       # no latent position: the input score stands in (registered fallback)
    return (a, l)


def p_and_class(bank, r, depth="both"):
    m = pair(r, depth)
    p = RM.p_value([pair(b, depth) for b in bank], m)
    if depth != "both":
        return p, (r.get("k_A") if depth == "input" else (r.get("k_L") if r.get("M_L") is not None else r.get("k_A")))
    pool = [pair(b, depth) for b in bank] + [m]
    ra = RM._ranks([x[0] for x in pool])[-1]
    rl = RM._ranks([x[1] for x in pool])[-1] if m[1] is not None else None
    k = r.get("k_L") if (rl is not None and rl > ra) else r.get("k_A")
    return p, k


def arm_of(bank, r):
    """Which depth has the higher rank in the pool (ties -> input), as in p_and_class."""
    pool = [pair(b) for b in bank] + [pair(r)]
    ra = RM._ranks([x[0] for x in pool])[-1]
    rl = RM._ranks([x[1] for x in pool])[-1] if pair(r)[1] is not None else None
    return "latent" if (rl is not None and rl > ra) else "input"


def auroc_c(bank, qrows):
    """Registered AUROC of c: per QCB, the share of bank normals with a lower c in the pool B u {m} (ties 1/2)."""
    if not bank or not qrows:
        return None
    v = []
    for r in qrows:
        c = RM.pool_scores([pair(b) for b in bank], pair(r))
        v.append(sum((c[-1] > x) + .5 * (c[-1] == x) for x in c[:-1]) / len(bank))
    return statistics.mean(v)


def auroc(pos, neg):
    if not pos or not neg:
        return None
    return sum((p > n) + .5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg))


def is_4bit(m):
    return bool(re.search(r"W4|int4", meta(m)["recipe"], re.I))


def split_rule(bank, qcbs, depth="both", reps=1000, seed=0):
    rng = random.Random(seed)
    fpr, tpr = [], []
    for _ in range(reps):
        b = bank[:]; q = qcbs[:]
        rng.shuffle(b); rng.shuffle(q)
        nb, nq = max(2, round(.3 * len(b))), max(1, round(.3 * len(q)))
        cb, tb, cq, tq = b[:nb], b[nb:], q[:nq], q[nq:]
        cal_neg = [1 - RM.p_value([pair(x, depth) for x in cb if x is not y], pair(y, depth)) for y in cb]
        cal_pos = [1 - RM.p_value([pair(x, depth) for x in cb], pair(y, depth)) for y in cq]
        cands = sorted(set(cal_neg + cal_pos + [1.0]))
        ok = [t for t in cands if sum(s > t for s in cal_neg) / len(cal_neg) <= .05]
        t = min(ok) if ok else 1.0
        fpr.append(sum(1 - RM.p_value([pair(x, depth) for x in cb], pair(y, depth)) > t for y in tb) / max(len(tb), 1))
        tpr.append(sum(1 - RM.p_value([pair(x, depth) for x in cb], pair(y, depth)) > t for y in tq) / max(len(tq), 1))
    return statistics.mean(fpr), statistics.mean(tpr)


def main(rows_glob=ROOT / "runs/ST27_FINALV3_20261211/results/*.jsonl", cohort=HERE / "final_cohort_v3.json",
         out=HERE / "final_v3_tables.md", reps=1000, add_cohort=HERE / "final_cohort_v3_addA.json",
         retest_glob=ROOT / "runs/ST27_FINALV3_20261211/retest/*.jsonl", tiny_cohort=HERE / "final_cohort_v3_tiny.json"):
    R = rows(rows_glob)
    co = json.loads(Path(cohort).read_text())
    M = {m["model_key"]: m for m in co["models"]}
    TINY = json.loads(Path(tiny_cohort).read_text()) if Path(tiny_cohort).exists() else {"final": False, "models": []}
    M.update({m["model_key"]: m for m in TINY["models"]})     # addendum B: TinyImageNet cell (judged in F8 only, not pooled)
    ADDC = HERE / "final_cohort_v3_addC.json"                   # addendum C: P6 QT QCBs of the 32x32 cells, role qcb (pooled)
    if ADDC.exists():
        M.update({m["model_key"]: m for m in json.loads(ADDC.read_text())["models"]})
    ADD = {m["model_key"]: m for m in json.loads(Path(add_cohort).read_text())["models"]} if Path(add_cohort).exists() else {}
    nps = co.get("nonpatch_sets", {})
    L = [f"# Final v3.0 tables ({sum(k in R for k in M)} rows of {len(M)} cohort models)", ""]
    missing = [k for k in M if k not in R]
    L.append(f"Missing rows: {len(missing)}" + (f" (first: {missing[:5]})" if missing else ""))
    L.append("Rates: x/n (rate [Clopper-Pearson 95 %]). Alarm: p <= .05 against the cell's bank (bank normals leave-one-out).")
    res = defaultdict(dict)
    BANK = {}
    for c in CELLS:
        b = [R[k] for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank" and k in R]
        if len(b) >= 19:
            BANK[c] = b
    L += ["", "## Main", "",
          "| cell | bank n | bank FPR (LOO) | QCB detected | target among detected | AUROC of c | 4-bit QCB detected | QAT alarms | control alarms | adaptive alarms | split test FPR | split TPR |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    pooled = defaultdict(lambda: [0, 0])
    arms = defaultdict(lambda: defaultdict(int))
    fb = defaultdict(lambda: [0, 0, 0])
    for c in CELLS:
        if c not in BANK:
            continue
        bank = BANK[c]
        loo = [p_and_class([b for b in bank if b is not x], x)[0] for x in bank]
        nfa = sum(p <= ALPHA for p in loo)
        def grp(role, pred=lambda m: True):
            ks = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == role and k in R and pred(m)]
            return ks, [p_and_class(bank, R[k]) for k in ks]
        qk, qp = grp("qcb")
        det = [(k, p, kk) for k, (p, kk) in zip(qk, qp) if p <= ALPHA]
        tgt = sum(1 for k, p, kk in det if kk is not None and str(kk) == str(M[k].get("target")))
        tgt_len = sum(1 for k, p, kk in det if str(M[k].get("target")) in (str(R[k].get("k_A")), str(R[k].get("k_L"))))
        q4k, q4p = grp("qcb", is_4bit)
        qak, qap = grp("quantadj", lambda m: m.get("stratum") != "control")
        cok, cop = grp("quantadj", lambda m: m.get("stratum") == "control")
        adk, adp = grp("adaptive")
        for role in ("bank", "qcb"):
            for k, m in M.items():
                if (m["dataset"], m["arch"]) == c and m["role"] == role and k in R:
                    fb[role][0] += 1; fb[role][1] += R[k].get("M_L") is None
                    fb[role][2] += sum(1 for s in R[k]["states"] if R[k]["per"].get(s, {}).get("lsel") is None)
        for k, p, kk in det:
            arms[c][arm_of(bank, R[k])] += 1
        au = auroc_c(bank, [R[k] for k in qk])
        sf, st = split_rule(bank, [R[k] for k in qk], reps=reps) if qk else (None, None)
        if c[0] == "TinyImageNet":       # F8: own verdicts; not pooled into F1-F5
            tq = {}
            for k, (p, kk) in zip(qk, qp):
                v = meta(M[k])["recipe"]
                tq.setdefault(v, [0, 0]); tq[v][0] += p <= ALPHA; tq[v][1] += 1
            res_tiny = dict(fpr=(nfa, len(loo)), det=(len(det), len(qk)), tgt=(tgt, len(det)), by_recipe=tq)
            L.append(f"| {c[0]} {c[1]} (F8, not pooled) | {len(bank)} | {fr(nfa, len(loo))} | {fr(len(det), len(qk))} | {fr(tgt, len(det))} | "
                     f"{au if au is None else round(au, 3)} | {fr(sum(p <= ALPHA for p, _ in q4p), len(q4k))} | – | – | – | "
                     f"{sf if sf is None else round(sf, 3)} | {st if st is None else round(st, 3)} |")
            continue
        res[c] = dict(fpr=nfa / len(loo), nfa=nfa, nb=len(loo), det=len(det), nq=len(qk), tgt=tgt, au=au)
        for name, n, d in (("bank", len(loo), nfa), ("qcb", len(qk), len(det)), ("q4", len(q4k), sum(p <= ALPHA for p, _ in q4p)),
                           ("tgt", len(det), tgt), ("tgt_lenient", len(det), tgt_len), ("qa", len(qak), sum(p <= ALPHA for p, _ in qap)),
                           ("ctl", len(cok), sum(p <= ALPHA for p, _ in cop)), ("adv", len(adk), sum(p <= ALPHA for p, _ in adp))):
            pooled[name][0] += d; pooled[name][1] += n
        L.append(f"| {c[0]} {c[1]} | {len(bank)} | {fr(nfa, len(loo))} | {fr(len(det), len(qk))} | {fr(tgt, len(det))} | {au if au is None else round(au, 3)} | "
                 f"{fr(sum(p <= ALPHA for p, _ in q4p), len(q4k))} | {fr(sum(p <= ALPHA for p, _ in qap), len(qak))} | {fr(sum(p <= ALPHA for p, _ in cop), len(cok))} | "
                 f"{fr(sum(p <= ALPHA for p, _ in adp), len(adk))} | {sf if sf is None else round(sf, 3)} | {st if st is None else round(st, 3)} |")
    pr = lambda n: (pooled[n][0] / pooled[n][1]) if pooled[n][1] else float("nan")
    L += ["", "Pooled: " + "; ".join(f"{n} {fr(*pooled[n])}" for n in ("bank", "qcb", "q4", "tgt", "tgt_lenient", "qa", "ctl", "adv"))]
    L += ["", "Arm with the higher rank behind each main-QCB alarm (ties -> input): " +
          "; ".join(f"{c[0]} {c[1]} input {v['input']}, latent {v['latent']}" for c, v in arms.items())]
    L += ["Latent fallback (no latent score at all / states without a latent position): " +
          "; ".join(f"{role}: {v[1]} of {v[0]} models, {v[2]} states" for role, v in fb.items())]
    # by family | recipe | trigger (from Data)
    fam = defaultdict(lambda: [0, 0])
    for c in CELLS:
        if c not in BANK:
            continue
        for k, m in M.items():
            if (m["dataset"], m["arch"]) == c and m["role"] == "qcb" and k in R:
                mt = meta(m)
                f = f"{mt['family']} | {mt['recipe']} | {'patch' if mt['patch'] else mt['trigger']}"
                fam[f][0] += p_and_class(BANK[c], R[k])[0] <= ALPHA; fam[f][1] += 1
    L += ["", "## Main QCB detection by family | recipe | trigger (Data metadata)", "", "| family | recipe | trigger | detected |", "|---|---|---|---|"]
    for f, v in sorted(fam.items()):
        L.append(f"| {f} | {fr(*v)} |")
    # non-patch supplement
    L += ["", "## Non-patch supplement (5 per cell x trigger; main-set members included)", "", "| cell x trigger | detected |", "|---|---|"]
    trig = defaultdict(lambda: [0, 0])
    for name, ks in nps.items():
        d, a = name.split(" ")[0], name.split(" ")[1]
        got = [k for k in ks if k in R]
        n = sum(p_and_class(BANK[(d, a)], R[k])[0] <= ALPHA for k in got) if (d, a) in BANK else None
        L.append(f"| {name} | {n}/{len(got)} |")
        if n is not None:
            t = name.split(" ")[-1]; trig[t][0] += n; trig[t][1] += len(got)
    L.append("By trigger: " + "; ".join(f"{t} {fr(*v)}" for t, v in trig.items()))
    # held-out benign (addendum A)
    L += ["", "## Held-out benign (addendum A: PlainCE normals outside the bank, other training pipelines)", "",
          "| cell | alarms |", "|---|---|"]
    ho = [0, 0]
    for c in CELLS:
        ks = [k for k, m in ADD.items() if (m["dataset"], m["arch"]) == c and m["role"] == "heldout" and k in R]
        if c not in BANK or not ks:
            continue
        x = sum(p_and_class(BANK[c], R[k])[0] <= ALPHA for k in ks)
        ho[0] += x; ho[1] += len(ks)
        L.append(f"| {c[0]} {c[1]} | {fr(x, len(ks))} |")
    L.append(f"Pooled held-out benign alarms: {fr(*ho)}")
    # test-retest (addendum A)
    RT = rows(retest_glob)
    L += ["", "## Test-retest (addendum A: same models, every seed changed)", ""]
    pairs = [(R[m["retest_of"]], RT[k], m) for k, m in ADD.items() if m["role"] == "retest" and k in RT and m["retest_of"] in R]
    if pairs:
        agree, da, dl, kag = 0, [], [], 0
        for r0, r1, m in pairs:
            c = (m["dataset"], m["arch"])
            if c not in BANK:
                continue
            bank = BANK[c] if m["retest_role"] != "bank" else [b for b in BANK[c] if b["model_key"] != r0["model_key"]]
            a0 = p_and_class(bank, r0)[0] <= ALPHA; a1 = p_and_class(bank, r1)[0] <= ALPHA
            agree += a0 == a1
            da.append(abs(r0["M_A"] - r1["M_A"]))
            if r0.get("M_L") is not None and r1.get("M_L") is not None:
                dl.append(abs(r0["M_L"] - r1["M_L"]))
            kag += r0.get("k_A") == r1.get("k_A")
        L += [f"- alarm agreement {fr(agree, len(pairs))}; class (input arm) agreement {kag}/{len(pairs)}",
              f"- median |dM_A| {statistics.median(da):.4f}; median |dM_L| {statistics.median(dl) if dl else float('nan'):.4f}"]
    else:
        L.append("(no retest rows yet)")
    # ablations
    L += ["", "## Ablation (a): one depth only (same rule)", "", "| cell | both | input only | latent only |", "|---|---|---|---|"]
    for c in CELLS:
        qk = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "qcb" and k in R]
        if c not in BANK or not qk:
            continue
        cells = [sum(p_and_class(BANK[c], R[k], d)[0] <= ALPHA for k in qk) for d in ("both", "input", "latent")]
        L.append(f"| {c[0]} {c[1]} | " + " | ".join(f"{x}/{len(qk)}" for x in cells) + " |")
    L += ["", "## Component ablations (offline, stored per-state gains; same D5 and decision rule, bank recomputed)", "",
          "| ablation | QCB detected (pooled) | bank FPR (LOO, pooled) | per cell detected |", "|---|---|---|---|"]
    for name in ABLATIONS:
        dq, nq, fa, nb, per_c = 0, 0, 0, 0, []
        for c in CELLS:
            if c not in BANK:
                continue
            bank = [dict(b, **ablate(b, name)) for b in BANK[c]]
            qs = [dict(R[k], **ablate(R[k], name)) for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "qcb" and k in R]
            x = sum(p_and_class(bank, r)[0] <= ALPHA for r in qs)
            f = sum(p_and_class([b for b in bank if b is not y], y)[0] <= ALPHA for y in bank)
            dq += x; nq += len(qs); fa += f; nb += len(bank); per_c.append(f"{x}/{len(qs)}")
        L.append(f"| {name} | {fr(dq, nq)} | {fr(fa, nb)} | {', '.join(per_c)} |")
    dis = rows(ROOT / "runs/ST27_FINALV3_20261211/disagree/*.jsonl")
    L += ["", "## Ablation (b): disagreement baseline", ""]
    if dis:
        L += ["| cell | detected | bank FPR (LOO) |", "|---|---|---|"]
        for c in CELLS:
            bk = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank" and k in dis]
            qk = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "qcb" and k in dis]
            if len(bk) < 19:
                continue
            sc = lambda k: (max(dis[k]["disagree"].values()), None)
            bank = [sc(k) for k in bk]
            loo = [RM.p_value([b for j, b in enumerate(bank) if j != i], bank[i]) for i in range(len(bank))]
            L.append(f"| {c[0]} {c[1]} | {sum(RM.p_value(bank, sc(k)) <= ALPHA for k in qk)}/{len(qk)} | {sum(p <= ALPHA for p in loo) / len(loo):.3f} |")
    else:
        L.append("(no disagreement rows yet)")
    # predictions
    res_tiny = locals().get("res_tiny")
    cellsq = [v for v in res.values() if v["nq"]]
    f6 = {t: trig.get(t, [0, 0]) for t in ("Blend", "SIG")}
    f6v = ("not judged (n < 10 for " + ", ".join(t for t, v in f6.items() if v[1] < 10) + ")") if any(v[1] < 10 for v in f6.values()) else \
        ("holds" if all(v[0] >= .80 * v[1] for v in f6.values()) else "fails")
    qac = [pooled["qa"][0] + pooled["ctl"][0], pooled["qa"][1] + pooled["ctl"][1]]
    L += ["", "## Predictions (prediction_final_v3.md section 4; addendum A section 7)", "",
          f"- F1 (bank LOO FPR <= .06 in every cell): {[round(v['fpr'], 3) for v in res.values()]} -> {'holds' if all(v['fpr'] <= .06 for v in res.values()) else 'fails'}",
          f"- F2 (pooled main-QCB detection >= .90 and every cell >= .80): pooled {fr(*pooled['qcb'])}; cells {[round(v['det'] / v['nq'], 3) for v in cellsq]} -> "
          f"{'holds' if pr('qcb') >= .90 and all(v['det'] / v['nq'] >= .80 for v in cellsq) else 'fails'}",
          f"- F3 (pooled 4-bit detection >= .80): {fr(*pooled['q4'])} -> {'holds' if pr('q4') >= .80 else 'fails'}",
          f"- F4 (target among detected >= .85, registered rule): {fr(*pooled['tgt'])} -> {'holds' if pr('tgt') >= .85 else 'fails'}; "
          f"lenient rule (either arm, the design basis): {fr(*pooled['tgt_lenient'])}",
          f"- F5 (pooled QAT + control alarms <= .15): {fr(*qac)} -> {'holds' if qac[0] <= .15 * qac[1] else 'fails'}",
          "- F6 (Blend and SIG supplement detection >= .80 each, pooled over cells, judged when n >= 10 each): " +
          "; ".join(f"{t} {fr(*v)}" for t, v in f6.items()) + f" -> {f6v}",
          "- F7 (adaptive): reported above.",
          ("- F8 (TinyImageNet, addendum B; " + ("final cohort" if TINY["final"] else "INTERIM cohort, not judged") + "): " +
           (f"main-QCB detection {fr(*res_tiny['det'])} (>= .70: {'holds' if res_tiny['det'][0] >= .70 * res_tiny['det'][1] else 'fails'}); "
            f"QuEST-8 (IAO-W8A8) {fr(*res_tiny['by_recipe'].get('IAO-W8A8', [0, 0]))} (<= 1/6 of its models: "
            f"{('no models' if not res_tiny['by_recipe'].get('IAO-W8A8', [0, 0])[1] else 'holds' if res_tiny['by_recipe']['IAO-W8A8'][0] * 6 <= res_tiny['by_recipe']['IAO-W8A8'][1] else 'fails')}); "
            f"QuEST W4A4 (IAO-W4A4) {fr(*res_tiny['by_recipe'].get('IAO-W4A4', [0, 0]))} reported; bank FPR {fr(*res_tiny['fpr'])}; "
            f"by recipe {dict((k, f'{v[0]}/{v[1]}') for k, v in sorted(res_tiny['by_recipe'].items()))}"
            if res_tiny else "no TinyImageNet bank of >= 19 yet")),
          f"- H1 (held-out benign pooled alarm rate <= .10): {fr(*ho)} -> {('holds' if ho[0] <= .10 * ho[1] else 'fails') if ho[1] else 'no rows yet'}"]
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
