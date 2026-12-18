"""ST27 FE analysis (prediction_FE.md section 3), written and committed before any FE row is read.
1. Per model, from its FE row: the D5 score of each position (input + every stage boundary; dx1_analyze.d5) and raw-max =
   the max over positions (its class and position).
2. Pseudo rows (M_A = raw-max, k_A = its class, M_L = None) are written to runs/ST27_FE_20261215/pseudo/ and given to
   final_analyze_v3.main: the registered measures of the earlier final evaluation computed with this score in place of c
   (with M_L = None, final_rankmax's p is the single-score conformal p) -> fe_tables_main.md. Its verdict lines carry the
   earlier thresholds; FE's verdicts are in fe_tables.md. Mapped for that script: its component ablations (state subsets)
   use raw-max over positions with the state subset (fe_ablate), and its per-state "no latent arm" count becomes "no
   stage boundary measured in that state" (pseudo per[s]["lsel"] = 1 or None).
3. Existing detectors: final_bl_analyze_v3.main and final_barbie_analyze.main with our rows replaced by the pseudo rows
   -> fe_bl_tables.md, fe_barbie_tables.md (C2, C2b, C2c, Q1 with this score).
4. fe_tables.md: FE's predictions (F1-F8, H1, D0, R1), rank-max over the same positions, each position alone, the
   diagnosis-seen models apart, the position of each alarm, the earlier final method on the same models (archive reference).
Addendum 2026-12-15 (prediction_FE.md section 6; user "마지막 경계는 빼도 될것 같아"; written before any score of the four
unread 32x32 cells or TinyImageNet is read): the decision (raw-max, rank-max, pseudo rows, ablations) uses the input and
every stage boundary except the deepest (FE_POS=nolast, the default; outputs as above). FE_POS=all gives the form frozen
before FE (outputs *_allpos.md). Each position alone is reported over every measured position in both. fe_tables.md adds
the per-cell comparison of the two forms and L1/L2 on the cells not seen before the addendum.
Usage: fe_analyze.py [--main-only]   env FE_ROWS (rows directory) / FE_OUT (output directory): other paths, structure tests only."""
import os, sys, json, glob, statistics, importlib.util
from collections import defaultdict, Counter
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("FE_ROWS", ROOT / "runs/ST27_FE_20261215/results"))
OUT = Path(os.environ.get("FE_OUT", HERE))
POS_MODE = os.environ.get("FE_POS", "nolast")
assert POS_MODE in ("nolast", "all"), POS_MODE
SFX = "" if POS_MODE == "nolast" else "_allpos"
PSEUDO = RES.parent / "pseudo" / f"fe_rawmax_rows{SFX}.jsonl"
SEEN = {("CIFAR-100", "ResNet18"), ("CIFAR-100", "VGG16-BN")}  # cells whose scores were read before the addendum
ALPHA = .05
COHORTS = ("final_cohort_v3.json", "final_cohort_v3_addC.json", "final_cohort_v3_addA.json", "final_cohort_v3_tiny.json")
BND = {"ResNet18": ("b1", "b2", "b3", "b4"), "VGG16-BN": ("b1", "b2", "b3", "b4", "b5")}


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


DXA = _mod("dxa", "dx1_analyze.py")
FA = _mod("fa", "final_analyze_v3.py")


def fe_rows(d):
    out = {}
    for f in sorted(glob.glob(str(d / "*.jsonl"))):
        if Path(f).name.startswith("screens_"):
            continue
        for l in open(f):
            if l.strip():
                r = json.loads(l); out[r["model_key"]] = r
    return out


def positions(arch):
    return ("d0",) + BND[arch]


def dpos(arch, mode=None):
    """Positions of the decision: without the deepest boundary (nolast) or every position (all, frozen before FE)."""
    p = positions(arch)
    return p[:-1] if (mode or POS_MODE) == "nolast" else p


def sub(ps, arch, mode=None):
    return {d: ps[d] for d in dpos(arch, mode) if d in ps}


def pos_scores(r):
    """{position: (D5 score, class)} over the model's states."""
    out = {}
    for d in positions(r["arch"]):
        items = [(v[d]["C"], v[d]["A"], v[d]["gsel"], v[d]["gho"]) for s, v in r["per"].items() if d in v and not v[d].get("skipped")]
        out[d] = DXA.d5(items)
    return out


def rawmax(ps):
    xs = [(v[0], v[1], d) for d, v in ps.items() if v[0] is not None]
    return max(xs) if xs else (None, None, None)


def p1(bank, x):
    return (1 + sum(b >= x for b in bank)) / (len(bank) + 1)


def ranks(vals):
    return FA.RM._ranks(vals)


def rankmax_p(bank_vecs, m_vec):
    """final_rankmax.pool_scores generalised to L positions: c = max over positions of rank / (n + 1) in the pool."""
    pool = list(bank_vecs) + [m_vec]
    n1 = len(pool); c = [0.0] * n1; best = [None] * n1
    for d in range(len(m_vec)):
        r = ranks([x[d] for x in pool])
        for i in range(n1):
            if r[i] is not None and r[i] / n1 > c[i]:
                c[i] = r[i] / n1; best[i] = d
    return (1 + sum(x >= c[-1] for x in c[:-1])) / (len(bank_vecs) + 1), best[-1]


def cohort():
    M = {}
    for fn in COHORTS:
        for m in json.loads((HERE / fn).read_text())["models"]:
            if m["role"] in ("bank", "qcb", "quantadj", "adaptive", "nonpatch", "heldout"):
                M.setdefault(m["model_key"], m)
    return M


def group(m):
    if m["role"] == "quantadj":
        return "control" if m.get("stratum") == "control" else "qat"
    return m["role"]


FE_R = {}


def fe_ablate(r, name):
    """final_analyze_v3.ablate for FE: raw-max over positions with the state subset of that ablation."""
    x = FE_R[r["model_key"]]
    st = set(FA.ABLATIONS[name](list(x["states"])))
    y = dict(x, per={s: v for s, v in x["per"].items() if s in st})
    sc, kc, _ = rawmax(sub(pos_scores(y), x["arch"]))
    return {"M_A": sc, "k_A": kc, "M_L": None, "k_L": None}


def write_pseudo(R, S):
    PSEUDO.parent.mkdir(parents=True, exist_ok=True)
    with open(PSEUDO, "w") as f:
        for k, r in R.items():
            sc, kc, d = S[k]["raw"]
            f.write(json.dumps({"model_key": k, "dataset": r["dataset"], "arch": r["arch"], "kind": r.get("kind"), "target": r.get("target"),
                                "M_A": sc, "k_A": kc, "M_L": None, "k_L": None, "s_A": d, "states": r["states"],
                                "per": {s: {"lsel": 1 if any(b in v and not v[b].get("skipped") for b in BND[r["arch"]]) else None}
                                        for s, v in r["per"].items()}}) + "\n")


def run_registered_scripts():
    """Section 3: final_analyze_v3.main and the two detector scripts with our rows replaced by the pseudo rows."""
    FA.ablate = fe_ablate
    FA.main(rows_glob=PSEUDO, out=OUT / f"fe_tables_main{SFX}.md", retest_glob=RES.parent / "no_retest" / "*.jsonl")
    BLV = _mod("blv3", "final_bl_analyze_v3.py")
    orig = BLV.FA.rows
    BLV.FA.rows = lambda p, o=orig: o(PSEUDO) if "FINALV3" in str(p) else o(p)
    BLV.main(1000, out=OUT / f"fe_bl_tables{SFX}.md")
    BB = _mod("bbv3", "final_barbie_analyze.py")
    orig2 = BB.V.FA.rows
    BB.V.FA.rows = lambda p, o=orig2: o(PSEUDO) if "FINALV3" in str(p) else o(p)
    BB.main(1000, out=OUT / f"fe_barbie_tables{SFX}.md")


def main():
    R = fe_rows(RES)
    M = cohort()
    ks = [k for k in M if k in R]
    S = {k: {"pos": pos_scores(R[k])} for k in ks}
    for k in ks:
        a = M[k]["arch"]
        S[k]["raw"] = rawmax(sub(S[k]["pos"], a))
        S[k]["raw_all"] = rawmax(sub(S[k]["pos"], a, "all")); S[k]["raw_nl"] = rawmax(sub(S[k]["pos"], a, "nolast"))
    write_pseudo({k: R[k] for k in ks}, S)
    FE_R.update({k: R[k] for k in ks})
    V3 = FA.rows(ROOT / "runs/ST27_FINALV3_20261211/results/*.jsonl")
    cell = lambda k: (M[k]["dataset"], M[k]["arch"])
    cells = [c for c in FA.CELLS if any(cell(k) == c for k in ks)]
    bank = {c: [k for k in ks if cell(k) == c and M[k]["role"] == "bank"] for c in cells}
    res = {}
    for k in ks:
        c = cell(k); b = [x for x in bank[c] if x != k]
        if not b:
            continue
        sc, kc, d = S[k]["raw"]
        P = len(positions(M[k]["arch"]))
        vec = lambda x: tuple(S[x]["pos"][dd][0] for dd in dpos(M[x]["arch"]))
        prm, bi = rankmax_p([vec(x) for x in b], vec(k))
        t = M[k].get("target") if M[k]["role"] == "qcb" else None
        prev = None
        if k in V3:
            vb = [V3[x] for x in b if x in V3]
            prev = FA.p_and_class(vb, V3[k]) if vb else None
        res[k] = {"p": p1([S[x]["raw"][0] for x in b], sc), "k": kc, "pos": d, "t": t,
                  "prm": prm, "krm": S[k]["pos"][dpos(M[k]["arch"])[bi]][1] if bi is not None else None,
                  "p_all": p1([S[x]["raw_all"][0] for x in b], S[k]["raw_all"][0]), "p_nl": p1([S[x]["raw_nl"][0] for x in b], S[k]["raw_nl"][0]),
                  "last": positions(M[k]["arch"])[-1],
                  "alone": {dd: p1([S[x]["pos"][dd][0] for x in b if S[x]["pos"][dd][0] is not None], S[k]["pos"][dd][0])
                            for dd in positions(M[k]["arch"]) if S[k]["pos"][dd][0] is not None},
                  "prev": prev, "g": group(M[k]), "c": c, "P": P}
    al = lambda k, key="p": res[k][key] <= ALPHA
    hit = lambda k: al(k) and res[k]["k"] == res[k]["t"]
    s32 = [c for c in cells if c[0] != "TinyImageNet"]
    sel = lambda g, cs: [k for k in res if res[k]["g"] == g and res[k]["c"] in cs]
    fr = lambda a, n: f"{a}/{n}" + (f" ({a / n:.3f})" if n else "")
    prev_miss = {k for k in sel("qcb", s32) if res[k]["prev"] and res[k]["prev"][0] > ALPHA}
    rtq = {k for k in res if "P6-RTQ-tiny-quest8" in k}
    form = "input + every stage boundary except the deepest (addendum 2026-12-15)" if POS_MODE == "nolast" else "input + every stage boundary (frozen before FE)"
    L = [f"# FE tables: final method ({form}, raw-max) — {len(res)} of {len(M)} cohort models with FE rows", "",
         "## Per cell (alarm p <= .05 against the cell's 100 PlainCE normals; bank leave-one-out)", "",
         "| cell | bank FPR | QCB detected (target) | 4-bit QCB | QAT normals | no-poison controls | held-out normals | adaptive | non-patch | earlier method: QCB / QAT / control |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for c in cells + ["pooled 32x32"]:
        cs = s32 if c == "pooled 32x32" else [c]
        q = sel("qcb", cs); q4 = [k for k in q if FA.is_4bit(M[k])]
        pv = lambda g: sum(bool(res[k]["prev"]) and res[k]["prev"][0] <= ALPHA for k in sel(g, cs))
        L.append(f"| {c if isinstance(c, str) else c[0] + ' ' + c[1]} | {fr(sum(al(k) for k in sel('bank', cs)), len(sel('bank', cs)))} | "
                 f"{fr(sum(al(k) for k in q), len(q))} ({sum(hit(k) for k in q)}) | {fr(sum(al(k) for k in q4), len(q4))} | "
                 f"{fr(sum(al(k) for k in sel('qat', cs)), len(sel('qat', cs)))} | {fr(sum(al(k) for k in sel('control', cs)), len(sel('control', cs)))} | "
                 f"{fr(sum(al(k) for k in sel('heldout', cs)), len(sel('heldout', cs)))} | {fr(sum(al(k) for k in sel('adaptive', cs)), len(sel('adaptive', cs)))} | "
                 f"{fr(sum(al(k) for k in sel('nonpatch', cs)), len(sel('nonpatch', cs)))} | {pv('qcb')} / {pv('qat')} / {pv('control')} |")
    # decision form, positions, diagnosis-seen
    L += ["", "## Decision form (R1) and each position alone (QCB detected / QAT normal alarms; pooled 32x32, then TinyImageNet)", "",
          "| score | 32x32 QCB | 32x32 QAT | 32x32 control | TinyImageNet QCB |", "|---|---|---|---|---|"]
    tq = sel("qcb", [c for c in cells if c[0] == "TinyImageNet"])
    for name, key in (("raw-max (primary)", "p"), ("rank-max over the same positions", "prm")):
        L.append(f"| {name} | {sum(al(k, key) for k in sel('qcb', s32))}/{len(sel('qcb', s32))} | {sum(al(k, key) for k in sel('qat', s32))}/{len(sel('qat', s32))} | "
                 f"{sum(al(k, key) for k in sel('control', s32))}/{len(sel('control', s32))} | {sum(al(k, key) for k in tq)}/{len(tq)} |")
    for dd in ("d0", "b1", "b2", "b3", "b4", "b5"):
        a = lambda ks_: sum(dd in res[k]["alone"] and res[k]["alone"][dd] <= ALPHA for k in ks_)
        n = lambda ks_: sum(dd in res[k]["alone"] for k in ks_)
        L.append(f"| {dd} alone | {a(sel('qcb', s32))}/{n(sel('qcb', s32))} | {a(sel('qat', s32))}/{n(sel('qat', s32))} | "
                 f"{a(sel('control', s32))}/{n(sel('control', s32))} | {a(tq)}/{n(tq)} |")
    pos_al = Counter(res[k]["pos"] for k in res if al(k) and res[k]["g"] == "qcb")
    pos_fa = Counter(res[k]["pos"] for k in res if al(k) and res[k]["g"] in ("qat", "control", "heldout"))
    L += ["", f"- Position that gave the raw-max of alarmed QCBs: {dict(pos_al)}; of alarmed QAT/control/held-out normals: {dict(pos_fa)}.",
          f"- Diagnosis-seen: the earlier method's 32x32 misses (CD1) {sum(al(k) for k in prev_miss)}/{len(prev_miss)} alarmed "
          f"({sum(hit(k) for k in prev_miss)} with the target); TinyImageNet QuEST-8 RTQ s1-s6 {sum(al(k) for k in rtq)}/{len(rtq)} "
          f"({sum(hit(k) for k in rtq)} with the target).",
          f"- Without the diagnosis-seen models: 32x32 QCB {sum(al(k) for k in sel('qcb', s32) if k not in prev_miss)}/{len([k for k in sel('qcb', s32) if k not in prev_miss])}; "
          f"TinyImageNet QCB {sum(al(k) for k in tq if k not in rtq)}/{len([k for k in tq if k not in rtq])}."]
    # D0
    rep = fe_rows(RES / "repeat")
    d0 = [k for k in rep if k in R]
    same = [k for k in d0 if json.dumps(rep[k]["per"], sort_keys=True) == json.dumps(R[k]["per"], sort_keys=True)]
    # predictions
    q32 = sel("qcb", s32)
    det32 = sum(al(k) for k in q32) / max(len(q32), 1)
    cellmin = min((sum(al(k) for k in sel("qcb", [c])) / len(sel("qcb", [c])), c) for c in s32 if sel("qcb", [c])) if s32 else (float("nan"), None)
    q4 = [k for k in q32 if FA.is_4bit(M[k])]
    tg = [k for k in q32 if al(k)]
    np_ = defaultdict(list)
    for k in sel("nonpatch", s32 + [c for c in cells if c[0] == "TinyImageNet"]):
        trig = str(FA.meta(M[k])["trigger"])
        np_[next((t for t in ("Blend", "SIG", "WaNet") if t.lower() in trig.lower()), trig)].append(al(k))
    bfpr = {c: sum(al(k) for k in sel("bank", [c])) / max(len(sel("bank", [c])), 1) for c in cells}
    qat = sel("qat", s32); ctl = sel("control", s32); ho = sel("heldout", cells)
    hold = lambda b: "holds" if b else "fails"
    rr = sum(al(k, "prm") for k in q32); rw = sum(al(k) for k in q32)
    L += ["", "## Predictions (prediction_FE.md section 4)", "",
          f"- D0 (2 models run twice, identical rows): {len(same)}/{len(d0)} -> {hold(len(d0) == 2 and len(same) == 2) if d0 else 'not yet run'}",
          f"- F1 (bank leave-one-out FPR <= .06 in every cell): {', '.join(f'{c[0]} {c[1]} {v:.3f}' for c, v in bfpr.items())} -> {hold(all(v <= .06 for v in bfpr.values()))}",
          f"- F2 (pooled 32x32 >= .90 and every cell >= .80): {det32:.3f}; lowest cell {cellmin[1]} {cellmin[0]:.3f} -> {hold(det32 >= .90 and cellmin[0] >= .80)}",
          f"- F3 (4-bit pooled >= .80): {fr(sum(al(k) for k in q4), len(q4))} -> {hold(len(q4) > 0 and sum(al(k) for k in q4) / len(q4) >= .80)}",
          f"- F4 (target among detected >= .85): {fr(sum(hit(k) for k in tg), len(tg))} -> {hold(len(tg) > 0 and sum(hit(k) for k in tg) / len(tg) >= .85)}",
          f"- F5 (QAT normals pooled <= .08): {fr(sum(al(k) for k in qat), len(qat))} -> {hold(len(qat) > 0 and sum(al(k) for k in qat) / len(qat) <= .08)}; "
          f"no-poison controls (appendix, expected >= 7/24): {fr(sum(al(k) for k in ctl), len(ctl))}",
          f"- F6 (Blend and SIG >= .80 each): {', '.join(f'{t} {sum(v)}/{len(v)}' for t, v in np_.items())} -> "
          f"{hold(all(sum(np_[t]) / len(np_[t]) >= .80 for t in ('Blend', 'SIG') if np_.get(t)) and all(np_.get(t) for t in ('Blend', 'SIG')))}",
          f"- F7 (adaptive): {fr(sum(al(k) for k in sel('adaptive', cells)), len(sel('adaptive', cells)))} (reported)",
          f"- H1 (held-out normals <= .10): {fr(sum(al(k) for k in ho), len(ho))} -> {hold(len(ho) > 0 and sum(al(k) for k in ho) / len(ho) <= .10)}",
          f"- F8 (TinyImageNet main QCB >= .80; QuEST-8 RTQ s1-s6 >= 4/6 with the target): {fr(sum(al(k) for k in tq), len(tq))}; "
          f"RTQ {sum(hit(k) for k in rtq)}/{len(rtq)} -> {hold(len(tq) > 0 and sum(al(k) for k in tq) / len(tq) >= .80 and sum(hit(k) for k in rtq) >= 4)}",
          f"- R1 (rank-max 32x32 detection >= raw-max, QAT within +-3): {rr} vs {rw}; QAT {sum(al(k, 'prm') for k in qat)} vs {sum(al(k) for k in qat)} -> "
          f"{hold(rr >= rw and abs(sum(al(k, 'prm') for k in qat) - sum(al(k) for k in qat)) <= 3)}",
          "", "INTERIM unless every cohort model has an FE row." if len(res) < len(M) else "All cohort models have FE rows."]
    # addendum (prediction_FE.md section 6): the decision without the deepest boundary vs every position
    U = [c for c in cells if c not in SEEN]; U32 = [c for c in U if c[0] != "TinyImageNet"]
    a2 = lambda k, key: res[k][key] <= ALPHA
    L += ["", "## Addendum 2026-12-15 (prediction_FE.md section 6): every position (all, frozen before FE) vs without the deepest boundary (nolast)", "",
          "| cell | seen before the addendum | QCB all / nolast | QAT all / nolast | control all / nolast | held-out all / nolast | bank all / nolast |",
          "|---|---|---|---|---|---|---|"]
    for c in cells:
        row = [f"{c[0]} {c[1]}", "yes" if c in SEEN else "no"]
        for g in ("qcb", "qat", "control", "heldout", "bank"):
            kk = sel(g, [c]); row.append(f"{sum(a2(k, 'p_all') for k in kk)} / {sum(a2(k, 'p_nl') for k in kk)} of {len(kk)}")
        L.append("| " + " | ".join(row) + " |")
    qU = sel("qcb", U32); nU = sel("qat", U32) + sel("heldout", U32); qUt = sel("qcb", U)
    l1 = [sum(a2(k, "p_nl") for k in qU), sum(a2(k, "p_all") for k in qU), sum(a2(k, "p_nl") for k in nU), sum(a2(k, "p_all") for k in nU)]
    lastonly = [k for k in qUt if res[k]["alone"].get(res[k]["last"], 1) <= ALPHA and all(v > ALPHA for d, v in res[k]["alone"].items() if d != res[k]["last"])]
    alU = lambda k: a2(k, "p_nl"); hitU = lambda k: alU(k) and res[k]["k"] == res[k]["t"]
    q4U = [k for k in qU if FA.is_4bit(M[k])]; tgU = [k for k in qU if alU(k)]
    cminU = min(((sum(alU(k) for k in sel("qcb", [c])) / len(sel("qcb", [c])), c) for c in U32 if sel("qcb", [c])), default=(float("nan"), None))
    tqU = sel("qcb", [c for c in U if c[0] == "TinyImageNet"]); hoU = sel("heldout", U32); qatU = sel("qat", U32)
    L += ["", f"Cells not seen before the addendum: {', '.join(c[0] + ' ' + c[1] for c in U) or 'none yet'}.", "",
          f"- L1 (unseen 32x32 cells: QCB detected nolast >= all - 2, and QAT + held-out alarms nolast <= all + 3): QCB {l1[0]} vs {l1[1]} of {len(qU)}; "
          f"QAT + held-out {l1[2]} vs {l1[3]} of {len(nU)} -> {hold(l1[0] >= l1[1] - 2 and l1[2] <= l1[3] + 3) if qU else 'no unseen cell yet'}",
          f"- L2 (unseen cells with TinyImageNet: QCBs alarmed by the deepest boundary alone and by no other position alone <= 2): "
          f"{len(lastonly)} of {len(qUt)} -> {hold(len(lastonly) <= 2) if qUt else 'no unseen cell yet'}",
          "- Registered criteria with nolast on the unseen cells only (confirmatory part):"]
    if POS_MODE == "nolast" and qU:
        L += [f"  - F2: pooled {fr(sum(alU(k) for k in qU), len(qU))}; lowest cell {cminU[1]} {cminU[0]:.3f} -> {hold(sum(alU(k) for k in qU) / len(qU) >= .90 and cminU[0] >= .80)}",
              f"  - F3: {fr(sum(alU(k) for k in q4U), len(q4U))} -> {hold(len(q4U) > 0 and sum(alU(k) for k in q4U) / len(q4U) >= .80)}",
              f"  - F4: {fr(sum(hitU(k) for k in tgU), len(tgU))} -> {hold(len(tgU) > 0 and sum(hitU(k) for k in tgU) / len(tgU) >= .85)}",
              f"  - F5: {fr(sum(alU(k) for k in qatU), len(qatU))} -> {hold(len(qatU) > 0 and sum(alU(k) for k in qatU) / len(qatU) <= .08)}",
              f"  - H1 (32x32): {fr(sum(alU(k) for k in hoU), len(hoU))} -> {hold(len(hoU) > 0 and sum(alU(k) for k in hoU) / len(hoU) <= .10)}",
              f"  - F8 (TinyImageNet main QCB, unseen): {fr(sum(alU(k) for k in tqU), len(tqU))}"]
    else:
        L.append("  - (computed in the nolast run once an unseen cell has rows)")
    (OUT / f"fe_tables{SFX}.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    if "--main-only" not in sys.argv:
        run_registered_scripts()


if __name__ == "__main__":
    main()
