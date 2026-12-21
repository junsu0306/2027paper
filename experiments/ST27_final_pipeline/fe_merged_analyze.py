"""ST27 combined table, FE + late sets (prediction_FE.md section 10), committed before any row of a late set after section 9.
Descriptive: FE's registered verdicts (sections 4 and 6) and each late set's verdicts (sections 7-9 and later) are not changed.
Models:
  - FE: the QCB, non-patch and adaptive models of fe_analyze.COHORTS. The bank, QAT, control and held-out normals stay FE's
    (fe_tables.md), unchanged;
  - late: every final_cohort_v3_late*.json, by name; rows in runs/ST27_FE_20261215/<sub>/ and the same <sub> of the detector
    runs, <sub> = the file name after "final_cohort_v3_". Section 10's rule: a late cohort file holds only seeds uploaded to Drive
    by the A5000 deadline (2026-12-22 20:01 KST = 11:01Z); later uploads go to a file with another name and are not read here.
Scores, the same as FE and the late sets:
  - ours: fe_late_analyze.ours (raw-max over the input and every stage boundary except the deepest; p against all of the
    cell's 100 PlainCE bank normals, which for a model outside the bank is FE's p; alarm p <= .05; class vs the target);
  - detectors at their deploy thresholds, fe_late_analyze.detectors' rule: BAN, SPD, MM-BD per view (FE models read with the
    section 14 re-measurement, as final_bl_analyze_v3.det_scores), BARBIE rule (ii), primary split.
Usage: fe_merged_analyze.py [out]   (default fe_merged_tables.md)"""
import json, sys, importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
DEADLINE = "2026-12-22 20:01 KST (11:01Z)"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


LA = _mod("fla_m", "fe_late_analyze.py")
FEA, BLV, BB = LA.FEA, LA.BLV, LA.BB
FA = FEA.FA
FE_BL = ROOT / "runs/ST27_FINALBL_20261210/results/*.jsonl"
DK = [(d, v) for d in ("ban", "spd", "mmbd", "barbie") for v in ("F", "Q")]
fr = lambda a, n: f"{a}/{n}" + (f" ({a / n:.3f})" if n else "")


def late_sets():
    """[(file name, sub-folder, {key: model})] for every final_cohort_v3_late*.json, by name."""
    return [(f.name, f.stem.replace("final_cohort_v3_", ""), {m["model_key"]: m for m in json.loads(f.read_text())["models"]})
            for f in sorted(HERE.glob("final_cohort_v3_late*.json"))]


def detectors(L, bl_glob=None, bb_glob=None):
    """fe_late_analyze.detectors with the models' row globs as arguments (None: the FE rows, with the section 14 rule)."""
    S0, info0, _ = BLV.det_scores(FE_BL)
    SL = S0 if bl_glob is None else BLV.det_scores(bl_glob, rerun_glob=None)[0]
    alarm, score = defaultdict(dict), defaultdict(dict)
    cells = sorted({(m["dataset"], m["arch"]) for m in L.values()})
    for det in BLV.DETS:
        for view in ("F", "Q"):
            dk = (det, view)
            for c in cells:
                nk = [k for k in S0[dk] if info0[k][:2] == c and info0[k][2] == "bank"]
                if len(nk) < 19:
                    continue
                t = BLV.BL.tau_of([S0[dk][k] for k in nk])
                for k, m in L.items():
                    if (m["dataset"], m["arch"]) == c and k in SL[dk]:
                        score[dk][k] = SL[dk][k]; alarm[dk][k] = SL[dk][k] > t
    D0, bi0, _ = BB.load()
    DL, biL = (D0, bi0) if bb_glob is None else BB.load(bb_glob)[:2]
    for view in ("F", "Q"):
        dk = ("barbie", view)
        for c in cells:
            sv = (BB.split_of(c[1], "primary"), view)
            neg = sorted(k for k, v in bi0.items() if v[:2] == c and v[2] == "bank")
            if len(neg) < 19:
                continue
            ref, _, tau = BB.deploy(D0, neg, sv)
            for k, m in L.items():
                if (m["dataset"], m["arch"]) == c and k in biL:
                    score[dk][k] = BB.score(DL[k].get(sv, []), ref); alarm[dk][k] = tau is not None and score[dk][k] > tau
    return alarm


def collect():
    """Our results, detector alarms, model records and source tag of every FE and late model with our row."""
    M0 = FEA.cohort()
    srcs = [("FE", "FE cohort files (prediction_FE.md section 2)", {k: m for k, m in M0.items() if m["role"] in ("qcb", "nonpatch", "adaptive")},
             FEA.RES, None, None)]
    for name, sub, L in late_sets():
        srcs.append((sub, name, L, ROOT / f"runs/ST27_FE_20261215/{sub}", ROOT / f"runs/ST27_FINALBL_20261210/{sub}/*.jsonl",
                     ROOT / f"runs/ST27_FINALBARBIE_20261211/{sub}/*.jsonl"))
    O, A, MOD, SRC, bank = {}, defaultdict(dict), {}, {}, {}
    for tag, _, L, fe_dir, bl, bb in srcs:
        LA.LATE_FE = fe_dir
        o, bank = LA.ours(L)
        a = detectors(L, bl, bb)
        for k in o:
            O[k], MOD[k], SRC[k] = o[k], L[k], tag
        for dk in DK:
            A[dk].update(a.get(dk, {}))
    return srcs, O, A, MOD, SRC, bank


def main(out=HERE / "fe_merged_tables.md"):
    srcs, O, A, MOD, SRC, bank = collect()
    cell = lambda k: (MOD[k]["dataset"], MOD[k]["arch"])
    al, hit = (lambda k: O[k]["alarm"]), (lambda k: O[k]["hit"])
    cells = [c for c in FA.CELLS if any(cell(k) == c for k in O)]
    s32 = [c for c in cells if c[0] != "TinyImageNet"]
    tiny = [c for c in cells if c[0] == "TinyImageNet"]

    def sel(role, cs, src=None):
        return [k for k in O if MOD[k]["role"] == role and cell(k) in cs and (src is None or (SRC[k] == "FE") == (src == "FE"))]

    W = ["# Combined table: FE + late sets (prediction_FE.md section 10; descriptive)", "",
         "Sources (models with our rows): " + "; ".join(f"{t} {sum(SRC[k] == t for k in O)} ({n})" for t, n, *_ in srcs) + ".", "",
         f"Late cohort files hold only seeds uploaded to Drive by the A5000 deadline, {DEADLINE}. FE's registered verdicts and the late "
         "sets' verdicts are unchanged; this table pools the same scores. The bank, QAT, control and held-out normals are FE's, unchanged "
         "(fe_tables.md), and so is FE's diagnosis-seen split; every late model is scored against the same 100 bank normals of its cell. "
         "FE's non-patch and adaptive models have no detector rows (C2 did not include them).", "",
         "## Ours per cell (alarm p <= .05)", "",
         "| cell | patch QCB FE (target) | patch QCB late (target) | patch QCB combined [95 % CI], target | 4-bit QCB combined | "
         "non-patch FE / late / combined | adaptive (FE) | AUROC patch QCB combined vs bank |", "|---|---|---|---|---|---|---|---|"]
    for name, cs in [(c[0] + " " + c[1], [c]) for c in cells] + [("pooled 32x32", s32)]:
        qf, ql = sel("qcb", cs, "FE"), sel("qcb", cs, "late"); q = qf + ql
        q4 = [k for k in q if FA.is_4bit(MOD[k])]
        nf, nl, ad = sel("nonpatch", cs, "FE"), sel("nonpatch", cs, "late"), sel("adaptive", cs, "FE")
        lo, hi = FA.cp(sum(al(k) for k in q), len(q)) if q else (0, 0)
        au = (f"{BLV.BL.auroc([O[k]['s'] for k in q if O[k]['s'] is not None], [v[0] for v in bank[cs[0]].values()]):.3f}"
              if len(cs) == 1 and q else "-")
        W.append(f"| {name} | {sum(al(k) for k in qf)}/{len(qf)} ({sum(hit(k) for k in qf)}) | {sum(al(k) for k in ql)}/{len(ql)} "
                 f"({sum(hit(k) for k in ql)}) | {fr(sum(al(k) for k in q), len(q))} [{lo:.3f}, {hi:.3f}], target {sum(hit(k) for k in q)} | "
                 f"{fr(sum(al(k) for k in q4), len(q4))} | {sum(al(k) for k in nf)}/{len(nf)} / {sum(al(k) for k in nl)}/{len(nl)} / "
                 f"{sum(al(k) for k in nf + nl)}/{len(nf + nl)} | {sum(al(k) for k in ad)}/{len(ad)} | {au} |")
    W += ["", "Non-patch by trigger (combined): " + ", ".join(
        f"{t} {sum(al(k) for k in ks)}/{len(ks)} (target {sum(hit(k) for k in ks)})"
        for t in ("Blend", "SIG", "WaNet", "Warp")
        for ks in [[k for k in sel("nonpatch", cells) if MOD[k].get("trigger") == t]] if ks) + ".", "",
          "## Each source (ours)", "", "| source | patch QCB 32x32 (target) | TinyImageNet QCB (target) | non-patch (target) |", "|---|---|---|---|"]
    for t, *_ in srcs:
        f = lambda role, cs: [k for k in sel(role, cs) if SRC[k] == t]
        W.append(f"| {t} | " + " | ".join(f"{sum(al(k) for k in ks)}/{len(ks)} ({sum(hit(k) for k in ks)})"
                                        for ks in (f("qcb", s32), f("qcb", tiny), f("nonpatch", cells))) + " |")
    W += ["", "## Existing detectors at their deploy thresholds (alarms / models with a row; a view without support counts as no alarm, as in C2)", "",
          "| models | n | ours | " + " | ".join(f"{d} {v}" for d, v in DK) + " |", "|" + "---|" * (3 + len(DK))]
    groups = [("32x32 patch QCB, FE", sel("qcb", s32, "FE")), ("32x32 patch QCB, late", sel("qcb", s32, "late")),
              ("32x32 patch QCB, combined", sel("qcb", s32)), ("TinyImageNet QCB, combined", sel("qcb", tiny)),
              ("non-patch, combined", sel("nonpatch", cells)), ("adaptive (FE)", sel("adaptive", cells))]
    for name, ks in groups:
        W.append(f"| {name} | {len(ks)} | {sum(al(k) for k in ks)} | "
                 + " | ".join(f"{sum(A[dk].get(k, False) for k in ks)}/{sum(k in A[dk] for k in ks)}" for dk in DK) + " |")
    out.write_text("\n".join(W) + "\n")
    print("\n".join(W))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "fe_merged_tables.md")
