"""ST27 FE fourth late set (prediction_FE.md section 11, 2026-12-22; the receipt after HP1 of section 10, user 2026-12-21:
"응 그렇게 적어두고 진행해줘"). Writes final_cohort_v3_late4.json. No GPU, reads only. Written before any row of these models.
The rule of make_final_cohort_v3_late.py unchanged (its docstring, kept in the file as "rule"), applied to the ninth P6
receipt: info.json "received" starts with 2026-12-22 and names scripts/ingest_p6.py. Keys "LATE4__" + the Data folder name.
Section 10: every seed of this receipt was uploaded before the A5000 cut-off (2026-12-22 11:01Z), so the set is pooled."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("late1", HERE / "make_final_cohort_v3_late.py")
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
M.RECEIPT, M.OUT, M.PREFIX, M.RECEIPT_NAME = "2026-12-22", HERE / "final_cohort_v3_late4.json", "LATE4__", "P6 ninth receipt"
M.RULE = M.RULE + "\n[Fourth late set] " + __doc__

if __name__ == "__main__":
    M.main()
