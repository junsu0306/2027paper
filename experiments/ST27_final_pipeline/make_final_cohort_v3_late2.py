"""ST27 FE second late set (prediction_FE.md section 8, 2026-12-20; user: "valid 모델 측정을 진행해야할것 같은데? gpu 몇개를
비워서 병렬로 처리해야할것 같아"). Writes final_cohort_v3_late2.json. No GPU, reads only. Written before any row of these models.
The rule of make_final_cohort_v3_late.py unchanged (its docstring, kept in the file as "rule"), applied to the seventh P6
receipt: info.json "received" starts with 2026-12-19 and names scripts/ingest_p6.py (Data README 7.15). Keys "LATE2__" + the
Data folder name."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("late1", HERE / "make_final_cohort_v3_late.py")
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
M.RECEIPT, M.OUT, M.PREFIX, M.RECEIPT_NAME = "2026-12-19", HERE / "final_cohort_v3_late2.json", "LATE2__", "P6 seventh receipt"
M.RULE = M.RULE + "\n[Second late set] " + __doc__

if __name__ == "__main__":
    M.main()
