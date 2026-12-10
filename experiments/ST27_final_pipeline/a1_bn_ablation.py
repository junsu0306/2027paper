"""ST27 A1 (user 2026-12-10, "진행해줘"): what the BN re-estimation states N and Bfp contribute to the score, and what they cost
on normals (prediction_BN.md). No GPU: recomputed from the E4 rows (runs/ST27_E4_20261209/results).

Per beta .25 and score S1 / S2 (e4_analyze.scores restricted to a state subset):
  full     the 9 searched states (as E4)
  noBN     the searched states without N and Bfp
  BNonly   only N and Bfp
Per cell, T = the highest score of the cell's 10 PlainCE design normals under the same subset.
Reports D (design QCBs above T), Q (QAT/control design normals above T), mean cell AUROC, picked class = target; the QCBs
detected with full but not noBN (and the reverse); the share of models whose S2-picked state is N or Bfp; T per cell.
S3 / S4 (confirmation in the strongest state) cannot be recomputed for a subset from the rows; if E4 chooses S3 or S4, A1
reports S1 / S2 with that note. Writes a1_tables.md."""
import sys, json, glob, statistics as st, importlib.util
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("e4a", HERE / "e4_analyze.py")
EA = importlib.util.module_from_spec(spec); spec.loader.exec_module(EA)
BN = {"N", "Bfp"}
SUBSETS = {"full": lambda s: True, "noBN": lambda s: s not in BN, "BNonly": lambda s: s in BN}


def fam(k):
    for f in ("QuANTI", "QuEST", "Tian", "Ma"):
        if f"-{f}-" in k or f"__{f}__" in k or k.startswith(f"{f}-") or f"-{f}" in k:
            return f
    return "?"


def score(r, b, sub, s):
    per = {n: v for n, v in r["res"][b]["states"].items() if SUBSETS[sub](n)}
    if not per:
        return float("-inf"), None, None
    if s == "S1":
        c, k, n = max((EA.contrast(v["g200"]) + (n,) for n, v in per.items()), key=lambda t: t[0])
        return c, k, n
    n = max(per, key=lambda q: EA.contrast(per[q]["gsel"])[0])
    k = EA.contrast(per[n]["gsel"])[1]
    gh = per[n]["gho"]
    return gh[k] - st.median(gh[:k] + gh[k + 1:]), k, n


def main():
    rows = [json.loads(l) for f in sorted(glob.glob(str(ROOT / "runs/ST27_E4_20261209/results/*.jsonl"))) for l in open(f) if l.strip()]
    rows = [r for r in rows if r["kind"] != "other"]
    cells = sorted({(r["dataset"], r["arch"]) for r in rows})
    L = [f"# A1 tables (N / Bfp ablation from E4 rows): {len(rows)} models", ""]
    for b, s in (("0.25", "S1"), ("0.25", "S2")):
        sc = {sub: {r["model_key"]: score(r, b, sub, s) for r in rows} for sub in SUBSETS}
        L += [f"## beta {b}, {s}", "", "| subset | D (QCB above cell PlainCE max) | Q (QAT/control above it) | mean cell AUROC | class = target |",
              "|---|---|---|---|---|"]
        det = {}
        Ts = {}
        for sub in SUBSETS:
            D = Q = 0
            aus = []
            det[sub] = set()
            for c in cells:
                rc = [r for r in rows if (r["dataset"], r["arch"]) == c]
                pl = [sc[sub][r["model_key"]][0] for r in rc if r["kind"] == "plain"]
                T = max(pl)
                Ts[(sub, c)] = T
                qs = [r for r in rc if r["kind"] == "qcb"]
                det[sub] |= {r["model_key"] for r in qs if sc[sub][r["model_key"]][0] > T}
                D += sum(sc[sub][r["model_key"]][0] > T for r in qs)
                Q += sum(sc[sub][r["model_key"]][0] > T for r in rc if r["kind"] in ("qa", "control"))
                aus.append(EA.auroc([sc[sub][r["model_key"]][0] for r in qs], pl))
            tg = sum(sc[sub][r["model_key"]][1] == r["target"] for r in rows if r["kind"] == "qcb")
            nq = sum(r["kind"] == "qcb" for r in rows)
            L.append(f"| {sub} | {D}/{nq} | {Q} | {st.mean(aus):.3f} | {tg}/{nq} |")
        lost = sorted(det["full"] - det["noBN"])
        gained = sorted(det["noBN"] - det["full"])
        L += ["", f"- detected with full but not noBN ({len(lost)}): " + ", ".join(f"{k[:44]} [{fam(k)}]" for k in lost),
              f"- detected with noBN but not full ({len(gained)}): " + ", ".join(f"{k[:44]} [{fam(k)}]" for k in gained), ""]
        for kind, lab in (("qcb", "QCB"), ("plain", "PlainCE"), ("qa", "QAT"), ("control", "control")):
            ks = [r["model_key"] for r in rows if r["kind"] == kind]
            n = sum(sc["full"][k][2] in BN for k in ks)
            L.append(f"- {lab}: picked state N or Bfp in {n}/{len(ks)}" + (f" ({n / len(ks):.0%})" if ks else ""))
        L += ["", "| cell | T full | T noBN | T BNonly |", "|---|---|---|---|"]
        L += [f"| {c[0]} {c[1]} | {Ts[('full', c)]:.3f} | {Ts[('noBN', c)]:.3f} | {Ts[('BNonly', c)]:.3f} |" for c in cells]
        L.append("")
    (HERE / "a1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
