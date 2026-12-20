"""ST27 SV1 analysis (prediction_SV1.md), written before any SV1 row exists. Writes sv1_tables.md.
Rows: S view runs/ST27_SV1_20261219/{bl,barbie}/*.jsonl; F and oracle-Q views from the C2 rows (final_bl_analyze_v3.det_scores,
final_barbie_analyze.load); ours = the FE raw-max (fe_analyze). Per cell (CIFAR-10 ResNet18, CIFAR-10 VGG16-BN), on the models
with S rows of that detector: AUROC of the QCBs against the 50 bank normals, alarms at p <= .05 against those 50 normals
(bank FPR leave-one-out), for S, F, oracle Q and ours. BARBIE: primary split, rule (ii) with the reference built from the
50 normals' vectors of the same view (a normal left out for its own score). Verdicts SV-P1, SV-P2.
Usage: sv1_analyze.py [out.md]   env SV1_RES (rows folder; structure tests only)
2026-12-20T09:01:32Z (LOG; prediction_SV1.md note): 101 MM-BD S rows were CUDA OOM under the per-process cap .28 (all on an A state).
By the stop rule those (model, MM-BD) pairs are re-measured once in bl_oomrerun/ and read from there only (det_scores' rerun_glob,
as C2's section 14); the original rows stay on disk and are counted. The table also gives the pre-rerun MM-BD AUROC."""
import os, sys, json, math, importlib.util
from collections import defaultdict, Counter
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("SV1_RES", ROOT / "runs/ST27_SV1_20261219"))


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


FBA = _mod("fba_sv1", "final_barbie_analyze.py")
V, BL = FBA.V, FBA.BL
FEA = _mod("fea_sv1", "fe_analyze.py")
CELLS = (("CIFAR-10", "ResNet18"), ("CIFAR-10", "VGG16-BN"))
DETS = ("mmbd", "ban", "spd", "barbie")


def p1(bank, x):
    return (1 + sum(b >= x for b in bank)) / (len(bank) + 1)


def metrics(q, b):
    """AUROC, QCB alarms, bank LOO alarms for score dicts q (QCBs) and b (bank normals)."""
    bq, bb = list(q.values()), list(b.values())
    au = BL.auroc(bq, bb) if bq and bb else float("nan")
    al = sum(p1(bb, x) <= .05 for x in bq)
    loo = sum(p1(bb[:i] + bb[i + 1:], x) <= .05 for i, x in enumerate(bb))
    return au, al, loo


def barbie_view(D, keys, bank, view):
    """Rule (ii) in one view: the reference = the bank normals' OK vectors of that view (a normal left out for itself)."""
    out = {}
    for k in keys:
        arch = None
        for (sp, vw) in D.get(k, {}):
            pass
        sv = None
        for (sp, vw), ents in D.get(k, {}).items():
            if vw == view and sp in (FBA.PRIMARY["ResNet18"], FBA.PRIMARY["VGG16-BN"]):
                sv = (sp, vw)
        if sv is None:
            out[k] = -math.inf; continue
        ref = FBA.ref_of([e for y in bank if y != k for e in D[y].get(sv, [])])
        out[k] = FBA.score(D[k].get(sv, []), ref)
    return out


def main(out=HERE / "sv1_tables.md"):
    M = FEA.cohort(); FER = FEA.fe_rows(FEA.RES)
    ours = {k: FEA.rawmax(FEA.sub(FEA.pos_scores(r), M[k]["arch"]))[0] for k, r in FER.items() if k in M}
    S_bl, info_s, st_s = V.det_scores(RES / "bl/*.jsonl", det_key=lambda r: (r["det"], r["view"]), rerun_glob=RES / "bl_oomrerun/*.jsonl")
    replaced = dict(V.REPLACED)
    S_pre, _, _ = V.det_scores(RES / "bl/*.jsonl", det_key=lambda r: (r["det"], r["view"]), rerun_glob=None)
    C2, info_c, _ = V.det_scores(ROOT / "runs/ST27_FINALBL_20261210/results/*.jsonl")
    Db_s, info_bs, st_bs = FBA.load(RES / "barbie/*.jsonl")
    Db_c, info_bc, _ = FBA.load()
    L = ["# ST27 SV1: existing detectors on the defender's states (prediction_SV1.md)", "",
         "Nothing here changes the method, an FE verdict or a C2 verdict. S = max over the model's 5 FE states; F and oracle Q from "
         "the C2 rows of the same models; p against the cell's 50 bank normals of SV1 (bank FPR leave-one-out).", "",
         f"S rows: MM-BD/BAN/SPD status {dict(Counter({f'{d}:{s}': n for (dk, s), n in st_s.items() for d in [dk[0]]}))}; "
         f"BARBIE status {dict(st_bs)}. OOM re-measurement: original rows replaced {replaced} (kept on disk).", "",
         "| cell | detector | QCB n | bank n | AUROC S | AUROC F | AUROC oracle Q | ours AUROC | alarms S (bank LOO) | alarms Q | ours alarms |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    verdict1, verdict2 = [], []
    for c in CELLS:
        for det in DETS:
            if det == "barbie":
                keys = [k for k in Db_s if info_bs[k][:2] == c]
                bank = [k for k in keys if info_bs[k][2] == "bank"]
                s = barbie_view(Db_s, keys, bank, "S")
                f = barbie_view(Db_c, keys, bank, "F")
                qv = barbie_view(Db_c, keys, bank, "Q")
            else:
                s = {k: v for k, v in S_bl.get((det, "S"), {}).items() if info_s[k][:2] == c}
                keys = list(s); bank = [k for k in keys if info_s[k][2] == "bank"]
                f = {k: C2.get((det, "F"), {}).get(k, -math.inf) for k in keys}
                qv = {k: C2.get((det, "Q"), {}).get(k, -math.inf) for k in keys}
            qk = [k for k in keys if k not in bank]
            if not qk or len(bank) < 10:
                L.append(f"| {c[0]} {c[1]} | {det} | {len(qk)} | {len(bank)} | – | – | – | – | – | – | – |"); continue
            res = {}
            for nm, d in (("S", s), ("F", f), ("Q", qv), ("ours", {k: ours.get(k, -math.inf) for k in keys})):
                res[nm] = metrics({k: d[k] for k in qk}, {k: d[k] for k in bank})
            L.append(f"| {c[0]} {c[1]} | {det} | {len(qk)} | {len(bank)} | {res['S'][0]:.3f} | {res['F'][0]:.3f} | {res['Q'][0]:.3f} | "
                     f"{res['ours'][0]:.3f} | {res['S'][1]}/{len(qk)} ({res['S'][2]}/{len(bank)}) | {res['Q'][1]}/{len(qk)} | "
                     f"{res['ours'][1]}/{len(qk)} ({res['ours'][2]}/{len(bank)}) |")
            if det == "mmbd":
                pre = {k: S_pre.get(("mmbd", "S"), {}).get(k, -math.inf) for k in keys}
                pre_au = metrics({k: pre[k] for k in qk}, {k: pre[k] for k in bank})
                L.append(f"| {c[0]} {c[1]} | mmbd before the OOM re-measurement (OOM rows = −inf) | {len(qk)} | {len(bank)} | {pre_au[0]:.3f} | "
                         f"– | – | – | {pre_au[1]}/{len(qk)} ({pre_au[2]}/{len(bank)}) | – | – |")
            verdict1.append((c, det, res["S"][0] <= max(res["F"][0], res["Q"][0]) + .05, res["S"][0] - max(res["F"][0], res["Q"][0])))
            verdict2.append((c, det, res["ours"][0] - res["S"][0]))
    L += ["", "## Verdicts (prediction_SV1.md section 2)", ""]
    full = len(verdict1) == len(CELLS) * len(DETS)
    if verdict1:
        bad1 = [(c, d, x) for c, d, ok, x in verdict1 if not ok]
        L.append(f"- **SV-P1** AUROC(S) <= max(F, oracle Q) + .05 in {len(verdict1) - len(bad1)}/{len(verdict1)} (detector, cell): "
                 + ("**holds**" if not bad1 else "**does not hold** for " + ", ".join(f"{d} {c[1]} (+{x:.3f})" for c, d, x in bad1))
                 + ("" if full else " (INTERIM)"))
        lo = min(verdict2, key=lambda t: t[2])
        v2 = "holds" if all(x >= .10 for _, _, x in verdict2) else "falsified" if any(x < .05 for _, _, x in verdict2) else "weakly supported"
        L.append(f"- **SV-P2** ours - AUROC(S) >= .10 everywhere: smallest {lo[2]:+.3f} ({lo[1]}, {lo[0][1]}) -> **{v2}**"
                 + ("" if full else " (INTERIM)"))
    # which state gives a QCB its S score (MM-BD / BAN / SPD)
    kinds = defaultdict(Counter)
    redo_rows = [json.loads(l) for f in sorted((RES / "bl_oomrerun").glob("*.jsonl")) for l in open(f) if l.strip()]
    redo = {(r["model_key"], r["det"]) for r in redo_rows}
    main_rows = [json.loads(l) for f in sorted((RES / "bl").glob("*.jsonl")) for l in open(f) if l.strip()]
    best = {}
    for r in [r for r in main_rows if (r["model_key"], r["det"]) not in redo] + redo_rows:
        if r.get("role") != "qcb":
            continue
        kk = (r["model_key"], r["det"]); v = BL.sc(r)
        if kk not in best or v > best[kk][0]:
            best[kk] = (v, r["state"])
    for (k, det), (v, s) in best.items():
        kinds[det]["N" if s == "N" else "Bfp" if s == "Bfp" else "A" if s.startswith("A:") else "W"] += 1
    if kinds:
        L += ["", "State kind giving a QCB its S score (MM-BD / BAN / SPD): " +
              "; ".join(f"{d}: {dict(c)}" for d, c in sorted(kinds.items()))]
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
