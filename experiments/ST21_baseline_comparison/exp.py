"""ST21 (2부): existing model-level backdoor detectors on the same cohort as our pipeline (CLAIMS C18).

Cohort: the ST19 cohort without TinyImageNet (MM-BD-CSO is written for 32 x 32 inputs): ST18 262 (patch QCB 174, normals 88)
  and ST17 non-patch QCB 36. Our score for the same models is M (pipeline v2.4) from the ST19 rows; nothing of ours is
  recomputed here.
Detectors (frozen code; only the model / image plumbing is ours):
  mmbd_F    MM-BD on the released model F: ST12's class-batched copy of MVD baselines.run_mmbd (same images, steps and
            rule; classes in parallel). Pilot on one model: per-class margins within a few % of run_mmbd itself (the
            300-step ascent is numerically chaotic; MVD's own record differs from run_mmbd by as much). Score: MVD
            gamma_outlier raw score; native alarm p < .05.
  mmbd_S    the same MM-BD in one switch state: the state where the model's pipeline-v2.5 score M is largest (ST19 st19;
            cohort.json best_state). Our switch and state choice + their reader.
  cso_F     MVD baselines.run_mmbd_cso on F (10 labelled clean images per class).
  ban_F     MVD baselines.run_ban on F (labelled clean pool, half for the mask and noise, half for the readout).
Labelled pool (cso, ban): quant_cal + detector_probe of the Data split, exactly MVD BaselineContext.labeled_baseline_pool.
TF32 stays off (env.backend); MVD ran its records with TF32 on.
"""
from __future__ import annotations

import importlib.util
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import torch
from torch import nn

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import env  # noqa: E402
from qcbobs.env import DATA  # noqa: E402
from qcbobs.models import load  # noqa: E402

env.setup()
from multiview_detection import baselines as BL  # noqa: E402  (read-only import of the frozen adapters)

WALL = 4 * 3600


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST19 = _mod("st19", ROOT / "experiments/ST19_class_null_grid_select/exp.py")
ST12 = _mod("st12", ROOT / "experiments/ST12_switch_mmbd/exp.py")
ST16, ST15, ST09 = ST19.ST16, ST19.ST15, ST19.ST09


def make_cohort():
    """ST19 cohort without TinyImageNet; states = the 5 searched states + the 2 T1 grid states of ST19 (pipeline v2.5)."""
    from qcbobs import readout as R
    new = {x["model_key"]: list(x["new"]) for x in R.rows("ST19_20261130_001") if x["part"] == "grid"}
    best = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key").st19.to_dict()
    out = []
    for k, c in sorted(ST19.cohort().items()):
        if c.get("arm17") == "tiny":
            continue
        out.append({"model_key": k, "src": c["src"], "arm17": c.get("arm17"), "states": list(c["states"]) + new[k],
                    "best_state": best[k]})
    (HERE / "cohort.json").write_text(json.dumps(out, indent=0))
    assert all(o["best_state"] in o["states"] for o in out)
    print(len(out), "models", pd.Series([o["best_state"].split(":")[0].split(" ")[0] for o in out]).value_counts().to_dict())


def cohort():
    return {r["model_key"]: r for r in json.loads((HERE / "cohort.json").read_text())}


def jobs():
    out = []
    for k, c in sorted(cohort().items()):
        r = ST19.row(c)
        out.append({"id": f"S21::{k}", "priority": 0 if r.dataset == "CIFAR-100" else 1})   # long jobs first
    return out


# ------------------------------------------------------------------------------------------------------------ plumbing
class PixC(BL.PixelClassifier):
    """MVD PixelClassifier (feature_map / from_feature_map split points) with the Data loader's own normalisation."""

    def __init__(self, model, norm):
        nn.Module.__init__(self)
        self.model = model
        self._norm = norm

    def normalize(self, images_01):
        return self._norm(images_01)


_POOL: dict[str, tuple[np.ndarray, np.ndarray]] = {}


def labelled_pool(dataset):
    """quant_cal + detector_probe (uint8 NHWC, labels), the MVD labelled baseline pool."""
    if dataset not in _POOL:
        from qcbobs import data
        name = data.DS_FILE[dataset]
        z = np.load(DATA / "datasets/main" / f"{name}.npz")
        roles = json.loads((DATA / "datasets/main/manifests" / name / "split_base.json").read_text())["datasets"][name]["roles"]
        idx = np.concatenate([np.asarray(roles["quant_cal"]["indices"]), np.asarray(roles["detector_probe"]["indices"])])
        _POOL[dataset] = (z["x_test"][idx], z["y_test"][idx].astype(np.int64))
    return _POOL[dataset]


def context(F, norm, K, dataset, dev):
    x, y = labelled_pool(dataset)
    return SimpleNamespace(row={"num_classes": K, "dataset_id": dataset}, model=F, pixel_model=PixC(F, norm).to(dev),
                           device=dev, labeled_baseline_pool=lambda: (x, y))


def mmbd(model, norm, K, dev):
    margins, steps, _ = ST12.mmbd_vec(ST12.Pix(model, norm).to(dev).eval(), K, dev)
    fit = BL.gamma_outlier(list(map(float, margins)))
    return {"status": fit["status"], "raw_score": fit.get("raw_score"), "target": fit.get("target"),
            "native_alarm": fit.get("native_alarm"), "p": fit.get("p_value"), "margins": [float(m) for m in margins],
            "steps": [int(s) for s in steps]}


def slim(res):
    keep = ("status", "raw_score", "target", "native_alarm", "native_p_value", "reason", "margins", "max_margins", "mean_margins",
            "negative_mask_accuracy", "prediction_distribution", "mask_l1")
    return {k: res.get(k) for k in keep if k in res}


# ------------------------------------------------------------------------------------------------------------ run
def run(job, dev):
    _, key = job["id"].split("::", 1)
    c = cohort()[key]
    r = ST19.row(c)
    F, norm, info = load(r.data_dir, dev)
    F.eval()
    K = int(info["num_classes_w"])
    head = {"model_key": key, "src": c["src"], "arm17": c.get("arm17"), "group": r.group, "dataset": r.dataset, "arch": r.arch,
            "K": K, "target": (int(r.target) if r.group == "QCB" and r.target is not None and not pd.isna(r.target) else None)}
    rows = []

    t = time.time()
    rows.append(head | {"part": "mmbd_F"} | mmbd(F, norm, K, dev) | {"sec": time.time() - t})

    ctx = context(F, norm, K, r.dataset, dev)
    for part, fn in (("cso_F", BL.run_mmbd_cso), ("ban_F", BL.run_ban)):
        t = time.time()
        try:
            res = slim(fn(ctx, BL.Deadline.after(WALL), lambda: None))
        except Exception as e:  # noqa: BLE001  (recorded as a failed detector run, like MVD's FAILED status)
            res = {"status": "ERROR", "reason": repr(e)}
        rows.append(head | {"part": part} | res | {"sec": time.time() - t})
        torch.cuda.empty_cache()

    _, idef = ST15.images(r.dataset)
    sp = ST16.Space(F, norm, idef, dev)
    for name in [c["best_state"]]:
        t = time.time()
        S, sctx = sp.make(name)
        S.eval()
        if sctx == "identity":
            with ST09.Identity():
                res = mmbd(S, norm, K, dev)
        else:
            res = mmbd(S, norm, K, dev)
        rows.append(head | {"part": "mmbd_S", "state": name} | res | {"sec": time.time() - t})
        del S
        torch.cuda.empty_cache()
    return rows
