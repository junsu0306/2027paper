"""OB1 (prediction_OB1.md section 2): the final method, unchanged, on the OB1 models (fe_run.py with the OB1 cohort file,
roles "ordinary" (backdoors) and "control2080" (clean 2080 controls), rows in runs/OB1_2080_20261221/fe/).
Usage: ob1_run.py <file name>   env FE_KEYS (screens are not claim-safe: split keys statically), OB1_COHORT / OB1_RES
(smoke only: another cohort file, absolute path, and rows folder)."""
import os, sys, importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fe_run", HERE / "fe_run.py")
FE = importlib.util.module_from_spec(spec); spec.loader.exec_module(FE)
FE.COHORTS = (os.environ.get("OB1_COHORT", "final_cohort_ob1.json"),)
FE.ROLES = ("ordinary", "control2080")
FE.RES = Path(os.environ.get("OB1_RES", FE.ROOT / "runs/OB1_2080_20261221/fe"))

if __name__ == "__main__":
    FE.main(sys.argv[1])
