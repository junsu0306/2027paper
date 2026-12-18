"""ST27 BO1 part E (prediction_BO1.md): the probe budget eps of the extended method (XB), on the 203 U2 design models.
dx1_depths.py unchanged except two module constants, EPS (the pre-rank and the arms at every position) and DEPTHS (XB:
d0 and every stage boundary; d1 is not run), and cuDNN in deterministic mode (smoke tests 2026-12-15: two identical runs;
without it the per-position scores move by up to ~.025 between runs). Same states, seeds per (model, state, position) and
images as DX1. Every eps of BO1_EPS is run per model (paired rows); queue: the 32x32 cells, then T8 and TinyImageNet, NEW last.
Usage: bo1_eps.py <file name, e.g. bo1_g3.jsonl>   env BO1_EPS (default ".25,.20,.30"), BO1_RES (scratch directory, smoke
tests only), plus dx1_depths.py's DX1_THREADS / DX1_DEVICE. Rows: runs/ST27_BO1_20261215/results/eps<100 x eps>/<file name>."""
import os, sys, importlib.util
from pathlib import Path
import torch

torch.backends.cudnn.deterministic = True
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("BO1_RES", ROOT / "runs/ST27_BO1_20261215/results"))
spec = importlib.util.spec_from_file_location("dx1", HERE / "dx1_depths.py")
DX = importlib.util.module_from_spec(spec); spec.loader.exec_module(DX)
DX.DEPTHS = {a: tuple(d for d in v if d != "d1") for a, v in DX.DEPTHS.items()}


def order():
    ms = DX.cohort()
    small = [x for x in ms if x[2]["dataset"] != "TinyImageNet" and not x[0].startswith("NEW__")]
    tiny = [x for x in ms if x[2]["dataset"] == "TinyImageNet" and not x[0].startswith("NEW__")]
    return small + tiny + [x for x in ms if x[0].startswith("NEW__")]


def main(name):
    eps = [float(x) for x in os.environ.get("BO1_EPS", ".25,.20,.30").split(",")]
    ms = order()
    DX.cohort = lambda: ms                       # read once; DX.main filters it by DX1_KEYS
    keys = [k for k, _, _ in ms]
    if os.environ.get("BO1_KEYS"):
        keys = [k for k in keys if k in os.environ["BO1_KEYS"].split(",")]
    for k in keys:
        os.environ["DX1_KEYS"] = k
        for e in eps:
            DX.EPS = e
            out = RES / f"eps{round(100 * e)}" / name
            out.parent.mkdir(parents=True, exist_ok=True)
            DX.main(out)


if __name__ == "__main__":
    main(sys.argv[1])
