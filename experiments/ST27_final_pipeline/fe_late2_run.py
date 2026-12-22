"""ST27 FE second late set (prediction_FE.md section 8): the final method on final_cohort_v3_late2.json, unchanged.
fe_late_run.py with the second late cohort file and its own rows folder runs/ST27_FE_20261215/late2/.
Usage: fe_late2_run.py <file name>   (FE_KEYS limits the keys; screens are not claim-safe, so keys are split statically)"""
import sys, importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fe_run", HERE / "fe_run.py")
FE = importlib.util.module_from_spec(spec); spec.loader.exec_module(FE)
FE.COHORTS = ("final_cohort_v3_late2.json",)
FE.RES = FE.ROOT / "runs/ST27_FE_20261215/late2"

if __name__ == "__main__":
    FE.main(sys.argv[1])
