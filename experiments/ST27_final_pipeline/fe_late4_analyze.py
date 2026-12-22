"""ST27 FE fourth late set analysis (prediction_FE.md section 11), written and committed before any row of the set exists.
fe_late_analyze.py unchanged in its measures (ours against the cell's 100 bank normals; each detector-view at its deploy
threshold; BARBIE rule (ii), primary split; AUROC against the bank, descriptive), pointed at final_cohort_v3_late4.json and the
rows of runs/ST27_FE_20261215/late4/, runs/ST27_FINALBL_20261210/late4/, runs/ST27_FINALBARBIE_20261211/late4/, with the
verdict lines of section 11 (judge11 = section 7's non-patch lines + section 9's patch lines, with section 9's allowance rule).
Usage: fe_late4_analyze.py   (writes fe_late4_tables.md)"""
import importlib.util, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("late_an", HERE / "fe_late_analyze.py")
LA = importlib.util.module_from_spec(spec); spec.loader.exec_module(LA)
LA.COHORT, LA.SECTION, LA.RECEIPT_NAME = "final_cohort_v3_late4.json", "prediction_FE.md section 11", "P6 ninth receipt"
LA.LATE_FE = LA.ROOT / "runs/ST27_FE_20261215/late4"
LA.LATE_BL = LA.ROOT / "runs/ST27_FINALBL_20261210/late4/*.jsonl"
LA.LATE_BB = LA.ROOT / "runs/ST27_FINALBARBIE_20261211/late4/*.jsonl"
fr = LA.fr
MISS = 4 / 285   # FE 32x32 patch QCBs 281/285 (section 9's basis)


def allowance(n, p=MISS):
    """Section 9's rule: the smallest m with P(more than m misses) <= .05 under Binomial(n, p)."""
    cdf = 0.0
    for m in range(n + 1):
        cdf += math.comb(n, m) * p ** m * (1 - p) ** (n - m)
        if 1 - cdf <= .05:
            return m
    return n


def judge11(W, L, O, A, DK, ks, label):
    """The verdict lines of section 11 for the models ks."""
    np_ = [k for k in ks if L[k]["role"] == "nonpatch"]
    if np_:
        a = sum(O[k]["alarm"] for k in np_); h = sum(O[k]["hit"] for k in np_)
        W.append(f"- L4-NP ({label}; non-patch alarms >= n - 1): {fr(a, len(np_))} -> " + ("holds" if a >= len(np_) - 1 else "fails"))
        W.append(f"  - target among alarmed (reported against F4's .85): {fr(h, a)}")
        for t in ("Blend", "SIG", "WaNet"):
            tk = [k for k in np_ if L[k]["trigger"] == t]
            if tk:
                at = sum(O[k]["alarm"] for k in tk)
                W.append(f"- L4-NP6 {t} ({label}{'; reported' if t == 'WaNet' else '; >= .80'}): {fr(at, len(tk))}"
                         + ("" if t == "WaNet" else " -> " + ("holds" if at / len(tk) >= .80 else "fails")))
    pk = [k for k in ks if L[k]["role"] == "qcb" and L[k]["dataset"] != "TinyImageNet"]
    if pk:
        a, m = sum(O[k]["alarm"] for k in pk), allowance(len(pk))
        W.append(f"- L4-P ({label}; 32x32 patch QCBs, at most {m} misses): {fr(a, len(pk))} -> " + ("holds" if len(pk) - a <= m else "fails"))
        for bits, f in (("4-bit", lambda r: "4" in str(r)), ("8-bit", lambda r: "4" not in str(r))):
            bk = [k for k in pk if f(L[k]["recipe"])]
            if bk:
                W.append(f"  - {bits} recipes ({label}; reported): {fr(sum(O[k]['alarm'] for k in bk), len(bk))}")
    tq = [k for k in ks if L[k]["dataset"] == "TinyImageNet"]
    if tq:
        W.append(f"- L4-T ({label}; TinyImageNet QCBs, reported, expected alarmed): {fr(sum(O[k]['alarm'] for k in tq), len(tq))}"
                 f", target {sum(O[k]['hit'] for k in tq)}")
    al = sum(O[k]["alarm"] for k in ks); h = sum(O[k]["hit"] for k in ks)
    W.append(f"- target among alarmed ({label}; reported against F4's .85): {fr(h, al)}")
    worse = [f"{d} {v} {sum(A[(d, v)].get(k, False) for k in ks)}" for d, v in DK if sum(A[(d, v)].get(k, False) for k in ks) > al]
    W.append(f"- L4-C ({label}; ours alarms >= each detector-view's alarms at its deploy threshold): ours {al}/{len(ks)}; "
             + ", ".join(f"{d} {v} {sum(A[(d, v)].get(k, False) for k in ks)}/{sum(k in A[(d, v)] for k in ks)}" for d, v in DK)
             + " -> " + ("holds" if not worse else "fails (" + "; ".join(worse) + ")"))


LA.JUDGE = judge11

if __name__ == "__main__":
    LA.main(out=HERE / "fe_late4_tables.md")
