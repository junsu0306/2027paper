"""ST27 FE late set analysis (prediction_FE.md section 7), written and committed before any row of the late set exists.
Models: final_cohort_v3_late.json. Rows: ours runs/ST27_FE_20261215/late/; BAN, SPD, MM-BD runs/ST27_FINALBL_20261210/late/;
BARBIE runs/ST27_FINALBARBIE_20261211/late/. The cells' banks are read from the FE / detector rows already measured.
1. Ours, the final method unchanged (FE section 6 form): s = raw-max over the input and every stage boundary except the
   deepest; p = (1 + #{b >= s}) / (n + 1) against the cell's 100 PlainCE bank normals (all of them: a late model is not in the
   bank); alarm p <= .05; class = that position's class, compared with the delivered target. The form with every position
   (FE_POS=all) is reported beside it.
2. Existing detectors at their deploy thresholds (the rule of final_bl_analyze_v3.deploy_detection / Q1): BAN, SPD, MM-BD,
   per view (F, oracle Q): tau = the ceil(.95 (n + 1))-th score of the cell's bank normals with rows (final_bl_analyze.tau_of),
   alarm = score > tau; the section 14 re-measurement rule is applied to the bank rows as in det_scores. BARBIE: rule (ii)
   of final_barbie_analyze (reference = all bank normals, leave-one-out tau), primary split, per view.
3. AUROC of the late models of a cell against its bank (descriptive), ours and each detector-view.
4. Verdicts of section 7: L-NP, L-NP6, L-T, L-C; receiver-flagged models (final_cohort_v3_late.json) reported with and without.
Usage: fe_late_analyze.py   (writes fe_late_tables.md)"""
import json, glob, math, importlib.util
from collections import defaultdict, Counter
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
LATE_FE = ROOT / "runs/ST27_FE_20261215/late"
LATE_BL = ROOT / "runs/ST27_FINALBL_20261210/late/*.jsonl"
LATE_BB = ROOT / "runs/ST27_FINALBARBIE_20261211/late/*.jsonl"
ALPHA = .05
# The second late set (prediction_FE.md section 8) reuses this file through fe_late2_analyze.py, which sets the names below and
# JUDGE; the defaults reproduce fe_late_tables.md unchanged.
COHORT, SECTION, RECEIPT_NAME = "final_cohort_v3_late.json", "prediction_FE.md section 7", "P6 sixth receipt"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


FEA = _mod("fea", "fe_analyze.py")
BLV = _mod("blv3l", "final_bl_analyze_v3.py")
BB = _mod("bbl", "final_barbie_analyze.py")
fr = lambda a, n: f"{a}/{n}" + (f" ({a / n:.3f})" if n else "")


def cofile():
    return json.loads((HERE / COHORT).read_text())


def late():
    return {m["model_key"]: m for m in cofile()["models"]}


def trig(m):
    return m["trigger"] if m["role"] == "nonpatch" else "patch"


def ours(L):
    """{late key: dict(p, k, pos, p_all, alarm, hit)} and {cell: bank raw-max list} (FE rows, nolast and all)."""
    R0, M0 = FEA.fe_rows(FEA.RES), FEA.cohort()
    RL = FEA.fe_rows(LATE_FE)
    cell = lambda m: (m["dataset"], m["arch"])
    bank = defaultdict(dict)
    for k, m in M0.items():
        if m["role"] == "bank" and k in R0:
            ps = FEA.pos_scores(R0[k])
            bank[cell(m)][k] = (FEA.rawmax(FEA.sub(ps, m["arch"], "nolast"))[0], FEA.rawmax(FEA.sub(ps, m["arch"], "all"))[0], ps)
    out = {}
    for k, m in L.items():
        if k not in RL:
            continue
        ps = FEA.pos_scores(RL[k]); a = m["arch"]
        sc, kc, d = FEA.rawmax(FEA.sub(ps, a, "nolast"))
        sa = FEA.rawmax(FEA.sub(ps, a, "all"))
        b = bank[cell(m)]
        p = FEA.p1([v[0] for v in b.values()], sc) if sc is not None else 1.0
        pa = FEA.p1([v[1] for v in b.values()], sa[0]) if sa[0] is not None else 1.0
        alone = {dd: FEA.p1([v[2][dd][0] for v in b.values() if v[2][dd][0] is not None], ps[dd][0])
                 for dd in FEA.positions(a) if ps[dd][0] is not None}
        out[k] = {"s": sc, "p": p, "k": kc, "pos": d, "p_all": pa, "k_all": sa[1], "nb": len(b), "alone": alone,
                  "alarm": p <= ALPHA, "hit": p <= ALPHA and kc == m["target"]}
    return out, bank


def detectors(L):
    """{(det, view): {late key: alarm}}, {(det, view): {late key: score}}, bank scores and taus, status counts."""
    S0, info0, _ = BLV.det_scores(ROOT / "runs/ST27_FINALBL_20261210/results/*.jsonl")
    SL, infoL, stL = BLV.det_scores(LATE_BL, rerun_glob=None)
    alarm, score, taus = defaultdict(dict), defaultdict(dict), {}
    for det in BLV.DETS:
        for view in ("F", "Q"):
            dk = (det, view)
            for c in sorted({(m["dataset"], m["arch"]) for m in L.values()}):
                nk = [k for k in S0[dk] if info0[k][:2] == c and info0[k][2] == "bank"]
                if len(nk) < 19:
                    continue
                t = BLV.BL.tau_of([S0[dk][k] for k in nk]); taus[(dk, c)] = (t, len(nk), [S0[dk][k] for k in nk])
                for k, m in L.items():
                    if (m["dataset"], m["arch"]) == c and k in SL[dk]:
                        score[dk][k] = SL[dk][k]; alarm[dk][k] = SL[dk][k] > t
    D0, bi0, _ = BB.load()
    DL, biL, stB = BB.load(LATE_BB)
    for view in ("F", "Q"):
        dk = ("barbie", view)
        for c in sorted({(m["dataset"], m["arch"]) for m in L.values()}):
            sp = BB.split_of(c[1], "primary"); sv = (sp, view)
            neg = sorted(k for k, v in bi0.items() if v[:2] == c and v[2] == "bank")
            if len(neg) < 19:
                continue
            ref, loo, tau = BB.deploy(D0, neg, sv)
            taus[(dk, c)] = (tau, len(neg), list(loo.values()))
            for k, m in L.items():
                if (m["dataset"], m["arch"]) == c and k in biL:
                    score[dk][k] = BB.score(DL[k].get(sv, []), ref); alarm[dk][k] = tau is not None and score[dk][k] > tau
    return alarm, score, taus, stL, stB


def main(out=HERE / "fe_late_tables.md"):
    L = late()
    O, bank = ours(L)
    A, SC, T, stL, stB = detectors(L)
    keys = sorted(L, key=lambda k: (L[k]["dataset"], L[k]["arch"], L[k]["role"], trig(L[k]), k))
    flagged = {k for k in L if L[k].get("receiver_flag")}
    co = cofile()
    nbl = len({k for (d, v), x in A.items() if d != "barbie" for k in x})
    W = [f"# FE late set ({SECTION}): {len(L)} models, rows: ours {len(O)}, BAN/SPD/MM-BD {nbl}, "
         f"BARBIE {len(A.get(('barbie', 'F'), {}))}", "",
         f"Receipt {co['receipt']} ({RECEIPT_NAME}, after the 2026-12-16 deadline). Not measured: {len(co['not_measured'])}"
         + "".join(f"\n- {s['data_dir']}: {s['reason']}" for s in co["not_measured"]), "",
         "Ours: the final method unchanged (input + every stage boundary except the deepest, raw-max, p against the cell's 100 bank "
         "normals, alarm p <= .05). Detectors: deploy threshold from the same cell's bank normals (BAN/SPD/MM-BD: ceil(.95 (n + 1))-th "
         "bank score; BARBIE rule (ii), primary split).", "",
         "## Per model", "",
         "| model | cell | role / trigger | family | target | receiver F / deployed ASR | ours s | ours p | class | position | alarm (target) "
         "| all positions p | BAN F/Q | SPD F/Q | MM-BD F/Q | BARBIE F/Q |", "|" + "---|" * 16]
    yn = lambda dk, k: ("–" if k not in A.get(dk, {}) else "A" if A[dk][k] else ".")
    for k in keys:
        m, o = L[k], O.get(k)
        rc = m.get("receiver") or {}
        oc = ("not measured", "", "", "", "", "") if o is None else (
            f"{o['s']:.4f}" if o["s"] is not None else "-", f"{o['p']:.3f}", str(o["k"]), str(o["pos"]),
            ("yes" if o["alarm"] else "no") + (" (target)" if o["hit"] else ""), f"{o['p_all']:.3f}")
        W.append(f"| {m['slot']} | {m['dataset']} {m['arch']} | {m['role']} / {trig(m)} | {m['fam']} | {m['target']} | "
                 f"{rc.get('fp_asr')} / {rc.get('q_asr')}{' FLAG' if k in flagged else ''} | " + " | ".join(oc) + " | "
                 + " | ".join(f"{yn((d, 'F'), k)}/{yn((d, 'Q'), k)}" for d in ("ban", "spd", "mmbd", "barbie")) + " |")
    W += ["", "A = alarm, . = no alarm (a view a detector does not support, status UNSUPPORTED, counts as no alarm, as in C2), – = no row.", "", "## Alarms by group (each detector at its deploy threshold)", "",
          "| group | n | ours (target) | BAN F | BAN Q | SPD F | SPD Q | MM-BD F | MM-BD Q | BARBIE F | BARBIE Q |", "|" + "---|" * 11]
    groups = defaultdict(list)
    for k in keys:
        if k in O:
            groups[(L[k]["dataset"], L[k]["arch"], L[k]["role"], trig(L[k]))].append(k)
            groups[("all", "", "", "")].append(k)
            if k not in flagged:
                groups[("all without receiver flags", "", "", "")].append(k)
    DK = [(d, v) for d in ("ban", "spd", "mmbd", "barbie") for v in ("F", "Q")]
    for g, ks in sorted(groups.items(), key=lambda x: (x[0][0].startswith("all"), x[0])):  # groups first, the totals last
        W.append(f"| {' '.join(x for x in g if x)} | {len(ks)} | {sum(O[k]['alarm'] for k in ks)} ({sum(O[k]['hit'] for k in ks)}) | "
                 + " | ".join(f"{sum(A[dk].get(k, False) for k in ks)}/{sum(k in A[dk] for k in ks)}" for dk in DK) + " |")
    W += ["", "## AUROC against the cell's bank (descriptive; BARBIE bank normals scored leave-one-out, as in rule (ii))", "",
          "| cell | late n | bank n | ours | " + " | ".join(f"{d} {v}" for d, v in DK) + " |", "|" + "---|" * (4 + len(DK))]
    for c in sorted({(L[k]["dataset"], L[k]["arch"]) for k in O}):
        ks = [k for k in O if (L[k]["dataset"], L[k]["arch"]) == c]
        b = bank[c]
        o_au = BLV.BL.auroc([O[k]["s"] for k in ks if O[k]["s"] is not None], [v[0] for v in b.values()])
        cells = []
        for dk in DK:
            t = T.get((dk, c))
            xs = [SC[dk][k] for k in ks if k in SC.get(dk, {})]
            cells.append(f"{BLV.BL.auroc(xs, t[2]):.3f}" if t and xs else "-")
        W.append(f"| {c[0]} {c[1]} | {len(ks)} | {len(b)} | {o_au:.3f} | " + " | ".join(cells) + " |")
    # verdicts (section 7; JUDGE)
    W += ["", f"## Verdicts ({SECTION})", ""]
    judge = lambda ks, label: JUDGE(W, L, O, A, DK, ks, label)
    allk = [k for k in keys if k in O]
    judge(allk, "all late models")
    if flagged & set(allk):
        judge([k for k in allk if k not in flagged], "without receiver-flagged models")
    missing = [k for k in keys if k not in O]
    if missing:
        W.append(f"- Late models without our row: {len(missing)} ({', '.join(missing)}); the verdicts above use the models with rows.")
    W += ["", "## Each position alone (p against the same bank; descriptive)", "", "| model | " + " | ".join(("d0", "b1", "b2", "b3", "b4", "b5")) + " |",
          "|" + "---|" * 7]
    for k in allk:
        W.append(f"| {L[k]['slot']} | " + " | ".join(f"{O[k]['alone'][d]:.3f}" if d in O[k]["alone"] else "" for d in ("d0", "b1", "b2", "b3", "b4", "b5")) + " |")
    W += ["", "## Row status", "", f"- BAN/SPD/MM-BD (det, view, status): {dict(sorted((f'{a[0]}|{a[1]}|{b}', n) for (a, b), n in stL.items()))}",
          f"- BARBIE (view, split, status): {dict(sorted(('|'.join(map(str, a)), n) for a, n in stB.items()))}",
          f"- Deploy thresholds: " + "; ".join(f"{dk[0]} {dk[1]} {c[0]} {c[1]}: n {t[1]}" for (dk, c), t in sorted(T.items(), key=str)), ""]
    out.write_text("\n".join(W) + "\n")
    print("\n".join(W))


def judge7(W, L, O, A, DK, ks, label):
    """The verdict lines of section 7 for the models ks."""
    np_ = [k for k in ks if L[k]["role"] == "nonpatch"]
    a = sum(O[k]["alarm"] for k in np_); h = sum(O[k]["hit"] for k in np_)
    W.append(f"- L-NP ({label}; non-patch alarms >= n - 1): {fr(a, len(np_))} -> "
             + ("holds" if np_ and a >= len(np_) - 1 else "fails" if np_ else "no model"))
    W.append(f"  - target among alarmed (reported against F4's .85): {fr(h, a)}")
    for t in ("Blend", "SIG", "WaNet"):
        tk = [k for k in np_ if L[k]["trigger"] == t]
        if tk:
            at = sum(O[k]["alarm"] for k in tk)
            W.append(f"- L-NP6 {t} ({label}{'; reported' if t == 'WaNet' else '; >= .80'}): {fr(at, len(tk))}"
                     + ("" if t == "WaNet" else " -> " + ("holds" if at / len(tk) >= .80 else "fails")))
    tq = [k for k in ks if L[k]["dataset"] == "TinyImageNet"]
    if tq:
        W.append(f"- L-T ({label}; TinyImageNet late QCBs, reported, expected alarmed): {fr(sum(O[k]['alarm'] for k in tq), len(tq))}"
                 f", target {sum(O[k]['hit'] for k in tq)}")
    mine = sum(O[k]["alarm"] for k in ks)
    worse = [f"{d} {v} {sum(A[(d, v)].get(k, False) for k in ks)}" for d, v in DK
             if sum(A[(d, v)].get(k, False) for k in ks) > mine]
    W.append(f"- L-C ({label}; ours alarms >= each detector-view's alarms at its deploy threshold): ours {mine}/{len(ks)}; "
             + ", ".join(f"{d} {v} {sum(A[(d, v)].get(k, False) for k in ks)}/{sum(k in A[(d, v)] for k in ks)}" for d, v in DK)
             + " -> " + ("holds" if not worse else "fails (" + "; ".join(worse) + ")"))


JUDGE = judge7


if __name__ == "__main__":
    main()
