"""ST27 FE late set (prediction_FE.md section 7): the final method on final_cohort_v3_late.json, unchanged.
fe_run.py as it is (deterministic; a model without a v3.0 row is screened by fe_run.screened_states), with the late cohort
file as its only cohort and its own rows folder runs/ST27_FE_20261215/late/ (fe_analyze.py's folder is not touched).
Usage: fe_late_run.py <file name>   (claim mode as fe_run.py: dx1_depths claims; FE_KEYS limits the keys)"""
import sys, importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fe_run", HERE / "fe_run.py")
FE = importlib.util.module_from_spec(spec); spec.loader.exec_module(FE)
FE.COHORTS = ("final_cohort_v3_late.json",)
FE.RES = FE.ROOT / "runs/ST27_FE_20261215/late"

if __name__ == "__main__":
    FE.main(sys.argv[1])
