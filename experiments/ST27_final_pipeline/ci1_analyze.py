"""ST27 CI1 analysis (prediction_CI1.md), written before any CI1 row exists. Reads runs/ST27_CI1_20261219/results/*.jsonl
and the FE rows; writes ci1_tables.md. "On" = true-trigger ASR >= .5 (E1). 𝒞 = W 117 + A 8 + N + Bfp (the 127 states).
Usage: ci1_analyze.py [out.md]   env CI1_RES (rows folder; structure tests only)
2026-12-19T20:55:43Z (LOG): the clean-accuracy line (listed as reported in prediction section 2 but missing here) and the list of
models without an on-state in their 5 were added after the rows; no verdict line changed."""
import os, sys, json, glob, statistics, importlib.util
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("CI1_RES", ROOT / "runs/ST27_CI1_20261219/results"))
spec = importlib.util.spec_from_file_location("fea_ci1", HERE / "fe_analyze.py")
FEA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FEA)
spec = importlib.util.spec_from_file_location("e1a_ci1", HERE / "e1_analyze.py")
E1A = importlib.util.module_from_spec(spec); spec.loader.exec_module(E1A)
ON = .5
GROUPS = ["W", "A", "BN", "Aclip", "Jrep", "Jrest", "BNnew", "lib"]
IN_C = {"W", "A", "BN"}                       # E1A.group(): BN = N, Bfp; BNnew = N1, Bq
LIB = {"Ma": ("lib:fbgemm8", "lib:qnnpack8"), "Tian": ("lib:fbgemm8", "lib:qnnpack8"), "QuEST": ("lib:iao4", "lib:iao8"),
       "QuANTI": ("lib:quanti4", "lib:quanti8"), "EFRAP": ("lib:efrap4",)}


def rows():
    out = {}
    for f in sorted(RES.glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); out[r["model_key"]] = r
    return out


def fe_alarm():
    """FE decision-form alarm per model (raw-max, p <= .05 against the cell's 100 bank normals), as fe_analyze."""
    FER, M = FEA.fe_rows(FEA.RES), FEA.cohort()
    sc = {k: FEA.rawmax(FEA.sub(FEA.pos_scores(r), M[k]["arch"]))[0] for k, r in FER.items() if k in M}
    bank = defaultdict(list)
    for k, m in M.items():
        if FEA.group(m) == "bank" and sc.get(k) is not None:
            bank[(m["dataset"], m["arch"])].append(sc[k])
    return {k: sc[k] is not None and FEA.p1(bank[(M[k]["dataset"], M[k]["arch"])], sc[k]) <= .05 for k in sc if k in M}


def fam_base(f):
    f = str(f or "")
    for b in ("QuANTI", "QuEST", "Tian", "Ma", "EFRAP"):
        if b in f:
            return b
    return "other"


def summarize(r):
    if "asr" not in r:
        return None
    on = {n for n, v in r["asr"].items() if v >= ON}
    g = {n: E1A.group(n, r["state_group"][n]) for n in r["asr"]}
    inC = {n for n in on if g[n] in IN_C}
    fe = set(r.get("fe_states") or [])
    return {"on": on, "inC": inC, "outside_only": bool(on) and not inC, "switchable": bool(on), "in5": bool(inC & fe) or bool(on & fe),
            "by": Counter(g[n] for n in on), "lib_on": any(r["asr"].get(s, 0) >= ON for s in LIB.get(fam_base(r.get("fam")), ())),
            "n_err": len(r.get("errors") or {})}


def fr(a, n):
    return f"{a}/{n} ({a / n:.3f})" if n else "–"


def block(L, title, R, alarm):
    S = {k: summarize(r) for k, r in R.items()}
    bad = [k for k, s in S.items() if s is None]
    sw = [k for k, s in S.items() if s and s["switchable"]]
    nosw = [k for k, s in S.items() if s and not s["switchable"]]
    inC = [k for k in sw if S[k]["inC"]]
    out_only = [k for k in sw if S[k]["outside_only"]]
    in5 = [k for k in inC if S[k]["in5"]]
    L += [f"### {title}", "",
          f"- models {len(R)}; trigger not rebuilt {len(bad)}; on in no state of the 283 {len(nosw)}; switchable {len(sw)}",
          f"- **on among the 127 (𝒞):** {fr(len(inC), len(sw))}",
          f"- **on only outside the 127:** {len(out_only)}" + (f" ({', '.join(k[:40] for k in out_only[:8])})" if out_only else ""),
          f"- **selected 5 contain an on-state** (of those on in 𝒞): {fr(len(in5), len(inC))}",
          f"- own recipe (lib) switches it on: {fr(sum(S[k]['lib_on'] for k in sw), len(sw))}"]
    a5 = [alarm.get(k) for k in in5 if k in alarm]; an5 = [alarm.get(k) for k in inC if k not in in5 and k in alarm]
    L.append(f"- FE alarm: with an on-state in its 5 {fr(sum(a5), len(a5))}; without {fr(sum(an5), len(an5))}; "
             f"not switchable {fr(sum(alarm.get(k, False) for k in nosw), len(nosw))}")
    by = Counter()
    for k in sw:
        for g in S[k]["by"]:
            by[g] += 1
    L.append("- QCBs with an on-state per group: " + ", ".join(f"{g} {by[g]}" for g in GROUPS))
    fam = defaultdict(lambda: [0, 0, 0])
    for k in sw:
        f = fam_base(R[k].get("fam")); fam[f][0] += 1; fam[f][1] += bool(S[k]["inC"]); fam[f][2] += bool(S[k]["in5"])
    L.append("- by family (switchable / on in 𝒞 / in the 5): " + ", ".join(f"{f} {a}/{b}/{c}" for f, (a, b, c) in sorted(fam.items())))
    # clean-accuracy damage (prediction section 2, reported; added 2026-12-19 after the rows, see LOG)
    dd = [R[k]["acc_F"] - R[k]["acc"][n] for k in inC for n in S[k]["inC"]]
    best = [min(R[k]["acc_F"] - R[k]["acc"][n] for n in S[k]["inC"]) for k in inC]
    b5 = [min(R[k]["acc_F"] - R[k]["acc"][n] for n in S[k]["on"] & set(R[k]["fe_states"] or [])) for k in in5]
    q = lambda v: f"median {statistics.median(v):.3f}, p90 {sorted(v)[int(.9 * len(v))]:.3f}, max {max(v):.3f}" if v else "–"
    L.append(f"- clean-accuracy drop (acc F − acc in the state, same 500 images): over the {len(dd)} on-states in 𝒞 {q(dd)}; "
             f"per model, its smallest drop among its on-states in 𝒞 {q(best)}; among its on-states in its 5 {q(b5)}")
    miss = [k for k in inC if k not in in5]
    if miss:
        L.append("- on in 𝒞 but no on-state in the 5: " + "; ".join(
            f"{k[:44]} (target {R[k]['target']}, FE alarm {alarm.get(k)}, best ASR in the 5 "
            f"{max(R[k]['asr'].get(n, 0) for n in (R[k]['fe_states'] or [])):.2f}, on-states in 𝒞 {len(S[k]['inC'])})" for k in miss))
    if nosw:
        L.append("- on nowhere: " + ", ".join(f"{k[:40]} (F ASR {R[k]['asr_F']:.2f}, max {max(R[k]['asr'].values()):.2f})" for k in nosw[:12]))
    if bad:
        L.append("- trigger errors: " + ", ".join(f"{k[:40]}: {R[k].get('trigger_error', '')[:80]}" for k in bad[:12]))
    L.append("")
    return len(sw), len(inC), len(out_only), len(in5)


def main(out=HERE / "ci1_tables.md"):
    R = rows()
    alarm = fe_alarm()
    L = ["# ST27 CI1: the switch map on the FE cohort (prediction_CI1.md)", "",
         "Mechanism analysis with the true trigger; nothing here changes the method or an FE verdict. On = ASR >= .5; "
         "𝒞 = the 127 states (W 117, A 8, N, Bfp).", "",
         f"Rows: {len(R)}; state-build errors {sum(len(r.get('errors') or {}) for r in R.values())}.", ""]
    small = {k: r for k, r in R.items() if r["role"] == "qcb" and r["dataset"] != "TinyImageNet"}
    sw, inC, oo, in5 = block(L, "32x32 QCBs (registered lines)", small, alarm)
    for t, sel in (("TinyImageNet QCBs", lambda r: r["role"] == "qcb" and r["dataset"] == "TinyImageNet"),
                   ("adaptive (APG)", lambda r: r["role"] == "adaptive"), ("non-patch", lambda r: r["role"] == "nonpatch")):
        block(L, t, {k: r for k, r in R.items() if sel(r)}, alarm)
    L += ["### Per cell (32x32 QCBs)", "", "| cell | switchable | on in 𝒞 | only outside | 5 contain an on-state |", "|---|---|---|---|---|"]
    for c in sorted({(r["dataset"], r["arch"]) for r in small.values()}):
        S = [summarize(r) for r in small.values() if (r["dataset"], r["arch"]) == c]
        S = [s for s in S if s and s["switchable"]]
        L.append(f"| {c[0]} {c[1]} | {len(S)} | {sum(bool(s['inC']) for s in S)} | {sum(s['outside_only'] for s in S)} | "
                 f"{sum(bool(s['inC']) and s['in5'] for s in S)} |")
    L += ["", "## Verdicts (prediction_CI1.md section 2)", ""]
    if sw:
        v1 = "holds" if inC / sw >= .95 else "partly supported" if inC / sw >= .90 else "falsified"
        v2 = "holds" if oo <= 3 else "partly supported" if oo <= 14 else "falsified"
        v3 = ("holds" if in5 / inC >= .90 else "falsified" if in5 / inC < .85 else "partly supported") if inC else "no rows"
        L += [f"- **CI-P1** on in 𝒞 among switchable 32x32 QCBs: {fr(inC, sw)} (>= .95; falsified < .90) -> **{v1}**",
              f"- **CI-P2** only outside 𝒞: {oo} (<= 3; falsified > 14) -> **{v2}**",
              f"- **CI-P3** the 5 contain an on-state: {fr(in5, inC)} (>= .90; falsified < .85) -> **{v3}**"]
    if len(small) < 285:
        L.append(f"- INTERIM: {len(small)} of 285 32x32 QCB rows")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
