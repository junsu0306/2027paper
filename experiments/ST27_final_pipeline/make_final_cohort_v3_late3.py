"""ST27 FE third late set (prediction_FE.md section 9, 2026-12-20; user: "드라이브에 새로 올라온 모델들이 또 있ㅇ르거니깐
개네들도 다운받아서 같이 진행해줘"). Writes final_cohort_v3_late3.json. No GPU, reads only. Written before any row of these models.
The rule of make_final_cohort_v3_late.py unchanged (its docstring, kept in the file as "rule"), applied to the eighth P6
receipt: info.json "received" starts with 2026-12-20 and names scripts/ingest_p6.py. Keys "LATE3__" + the Data folder name."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("late1", HERE / "make_final_cohort_v3_late.py")
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
M.RECEIPT, M.OUT, M.PREFIX, M.RECEIPT_NAME = "2026-12-20", HERE / "final_cohort_v3_late3.json", "LATE3__", "P6 eighth receipt"
M.RULE = M.RULE + "\n[Third late set] " + __doc__

if __name__ == "__main__":
    M.main()
