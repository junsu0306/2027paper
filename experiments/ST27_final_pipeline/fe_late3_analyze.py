"""ST27 FE third late set analysis (prediction_FE.md section 9), written and committed before any row of the set exists.
fe_late_analyze.py unchanged in its measures (ours against the cell's 100 bank normals; each detector-view at its deploy
threshold; BARBIE rule (ii), primary split; AUROC against the bank, descriptive), pointed at final_cohort_v3_late3.json and the
rows of runs/ST27_FE_20261215/late3/, runs/ST27_FINALBL_20261210/late3/, runs/ST27_FINALBARBIE_20261211/late3/, with the
verdict lines of section 9 (judge9). Usage: fe_late3_analyze.py   (writes fe_late3_tables.md)"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("late_an", HERE / "fe_late_analyze.py")
LA = importlib.util.module_from_spec(spec); spec.loader.exec_module(LA)
LA.COHORT, LA.SECTION, LA.RECEIPT_NAME = "final_cohort_v3_late3.json", "prediction_FE.md section 9", "P6 eighth receipt"
LA.LATE_FE = LA.ROOT / "runs/ST27_FE_20261215/late3"
LA.LATE_BL = LA.ROOT / "runs/ST27_FINALBL_20261210/late3/*.jsonl"
LA.LATE_BB = LA.ROOT / "runs/ST27_FINALBARBIE_20261211/late3/*.jsonl"
fr = LA.fr


def judge9(W, L, O, A, DK, ks, label):
    """The verdict lines of section 9 for the models ks."""
    npk = [k for k in ks if L[k]["role"] == "nonpatch"]
    if npk:   # none expected in this receipt; reported if present
        W.append(f"- non-patch ({label}; reported): {fr(sum(O[k]['alarm'] for k in npk), len(npk))}")
    pk = [k for k in ks if L[k]["role"] == "qcb" and L[k]["dataset"] != "TinyImageNet"]
    if pk:
        a = sum(O[k]["alarm"] for k in pk)
        W.append(f"- L3-P ({label}; 32x32 patch QCBs, at most 2 misses): {fr(a, len(pk))} -> " + ("holds" if len(pk) - a <= 2 else "fails"))
        for bits, f in (("4-bit", lambda r: "4" in str(r)), ("8-bit", lambda r: "4" not in str(r))):
            bk = [k for k in pk if f(L[k]["recipe"])]
            if bk:
                W.append(f"  - {bits} recipes ({label}; reported): {fr(sum(O[k]['alarm'] for k in bk), len(bk))}")
    tq = [k for k in ks if L[k]["dataset"] == "TinyImageNet"]
    if tq:
        W.append(f"- L3-T ({label}; TinyImageNet QCBs, reported, expected alarmed): {fr(sum(O[k]['alarm'] for k in tq), len(tq))}"
                 f", target {sum(O[k]['hit'] for k in tq)}")
    al = sum(O[k]["alarm"] for k in ks); h = sum(O[k]["hit"] for k in ks)
    W.append(f"- target among alarmed ({label}; reported against F4's .85): {fr(h, al)}")
    worse = [f"{d} {v} {sum(A[(d, v)].get(k, False) for k in ks)}" for d, v in DK if sum(A[(d, v)].get(k, False) for k in ks) > al]
    W.append(f"- L3-C ({label}; ours alarms >= each detector-view's alarms at its deploy threshold): ours {al}/{len(ks)}; "
             + ", ".join(f"{d} {v} {sum(A[(d, v)].get(k, False) for k in ks)}/{sum(k in A[(d, v)] for k in ks)}" for d, v in DK)
             + " -> " + ("holds" if not worse else "fails (" + "; ".join(worse) + ")"))


LA.JUDGE = judge9

if __name__ == "__main__":
    LA.main(out=HERE / "fe_late3_tables.md")
