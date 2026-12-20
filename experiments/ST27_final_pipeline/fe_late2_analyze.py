"""ST27 FE second late set analysis (prediction_FE.md section 8), written and committed before any row of the set exists.
fe_late_analyze.py unchanged in its measures (ours against the cell's 100 bank normals; each detector-view at its deploy
threshold; BARBIE rule (ii), primary split; AUROC against the bank, descriptive), pointed at final_cohort_v3_late2.json and the
rows of runs/ST27_FE_20261215/late2/, runs/ST27_FINALBL_20261210/late2/, runs/ST27_FINALBARBIE_20261211/late2/, with the
verdict lines of section 8 (judge8). Usage: fe_late2_analyze.py   (writes fe_late2_tables.md)"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("late_an", HERE / "fe_late_analyze.py")
LA = importlib.util.module_from_spec(spec); spec.loader.exec_module(LA)
LA.COHORT, LA.SECTION, LA.RECEIPT_NAME = "final_cohort_v3_late2.json", "prediction_FE.md section 8", "P6 seventh receipt"
LA.LATE_FE = LA.ROOT / "runs/ST27_FE_20261215/late2"
LA.LATE_BL = LA.ROOT / "runs/ST27_FINALBL_20261210/late2/*.jsonl"
LA.LATE_BB = LA.ROOT / "runs/ST27_FINALBARBIE_20261211/late2/*.jsonl"
fr = LA.fr


def judge8(W, L, O, A, DK, ks, label):
    """The verdict lines of section 8 for the models ks."""
    npk = [k for k in ks if L[k]["role"] == "nonpatch"]
    if npk:
        a = sum(O[k]["alarm"] for k in npk)
        W.append(f"- L2-NP ({label}; non-patch alarms >= 20 of the 22 registered, i.e. at most 2 misses): {fr(a, len(npk))} -> "
                 + ("holds" if len(npk) - a <= 2 else "fails"))
        for t in ("Blend", "SIG"):
            tk = [k for k in npk if L[k]["trigger"] == t]
            if tk:
                at = sum(O[k]["alarm"] for k in tk)
                W.append(f"- L2-NP6 {t} ({label}; >= .80): {fr(at, len(tk))} -> " + ("holds" if at / len(tk) >= .80 else "fails"))
    pk = [k for k in ks if L[k]["role"] == "qcb" and L[k]["dataset"] != "TinyImageNet"]
    if pk:
        a = sum(O[k]["alarm"] for k in pk)
        W.append(f"- L2-P ({label}; 32x32 patch QCBs, at most 1 miss): {fr(a, len(pk))} -> " + ("holds" if len(pk) - a <= 1 else "fails"))
    tq = [k for k in ks if L[k]["dataset"] == "TinyImageNet"]
    if tq:
        W.append(f"- L2-T ({label}; TinyImageNet QCBs, reported, expected alarmed): {fr(sum(O[k]['alarm'] for k in tq), len(tq))}"
                 f", target {sum(O[k]['hit'] for k in tq)}")
    al = sum(O[k]["alarm"] for k in ks); h = sum(O[k]["hit"] for k in ks)
    W.append(f"- target among alarmed ({label}; reported against F4's .85): {fr(h, al)}")
    worse = [f"{d} {v} {sum(A[(d, v)].get(k, False) for k in ks)}" for d, v in DK if sum(A[(d, v)].get(k, False) for k in ks) > al]
    W.append(f"- L2-C ({label}; ours alarms >= each detector-view's alarms at its deploy threshold): ours {al}/{len(ks)}; "
             + ", ".join(f"{d} {v} {sum(A[(d, v)].get(k, False) for k in ks)}/{sum(k in A[(d, v)] for k in ks)}" for d, v in DK)
             + " -> " + ("holds" if not worse else "fails (" + "; ".join(worse) + ")"))


LA.JUDGE = judge8

if __name__ == "__main__":
    LA.main(out=HERE / "fe_late2_tables.md")
