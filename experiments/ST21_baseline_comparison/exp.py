"""ST21 (2부): existing model-level backdoor detectors on the same cohort as our pipeline (CLAIMS C18), in three views.

Revised 2026-12-01 before any run (user: measure every detector at once, NC included; only detectors published at a
peer-reviewed venue; prediction.md section 6).
Cohort: the ST19 cohort without TinyImageNet (32 x 32 only: MM-BD-CSO is written for 32 x 32): ST18 262 (patch
  QCB 174, normals 88) and ST17 non-patch QCB 36. Our scores (M of pipeline v2.5 and v2.4) come from the ST19 rows.
Views (the model a detector is run on):
  F   the released FP32 model.
  Q   oracle deployment: the state the attack targets (QCB: library recipe lib:<r> built with deploysim as ST16 lib_state,
      or the declared W grid of Grid-* QCBs; QuANTI-8+4 has two). Normals: the same dataset's QCB target states, M_NULL
      states per normal by round robin within (dataset, half); pair weight p(state | dataset) / coverage, so the normal
      null mixes states as the QCBs of that dataset do (analyze.py). ImageNet-finetuned normals: no Q view (out of scope).
  S   our switch: the state where the model's pipeline-v2.5 score M is largest (ST19 st19 = cohort best_state).
Detectors (frozen MVD code read only, model / image plumbing ours), grouped into jobs:
  light  mmbd  MM-BD (IEEE S&P 2024): ST12's class-batched copy of MVD run_mmbd (same images, steps, rule); score
               gamma_outlier raw score
         ban   BAN (NeurIPS 2023): MVD run_ban (labelled pool)
         spd   SPD (USENIX Security 2026): MVD run_spd, convergence speed on the linear head (Zenodo 20440930)
  cso    MM-BD-CSO (ICML 2026): MVD run_mmbd_cso (10 labelled clean images per class)
  nc     Neural Cleanse (IEEE S&P 2019): MVD baselines_nc.run_nc (MVD config: class_parallel 10, epoch cap 1000, early stop)
Labelled pool (ban, cso, nc): quant_cal + detector_probe of the Data split = MVD labeled_baseline_pool.
Every job records a fingerprint of the state (logits on 64 probe images) so that the three groups of one (model, state)
are checked to be the same model, and the feature-split error of the adapter (CSO reads the feature map).
TF32 stays off (env.backend); MVD ran its records with TF32 on.
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import json
import sys
import time
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as Fn
from torch import nn

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import env  # noqa: E402
from qcbobs.env import DATA  # noqa: E402
from qcbobs.models import load  # noqa: E402

env.setup()
from multiview_detection import baselines as BL  # noqa: E402  (read-only import of the frozen adapters)
from multiview_detection import baselines_nc as BNC  # noqa: E402

WALL = 8 * 3600          # per detector call; a run past it is recorded as FAILED (score -inf, counted)
NC_WALL = 16 * 3600      # 2026-12-02 (LOG, prediction 7): NC on lib:quanti4 runs class by class and takes 91-100 % of
                         # 8 h under shared-GPU load; a deadline only cuts, so finished rows are unchanged and the 8 h
                         # rule can still be applied in analysis from `sec`
M_NULL = 4               # Q-view states per normal
GROUPS = {"light": ("mmbd", "ban", "spd"), "cso": ("cso",), "nc": ("nc",)}


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST19 = _mod("st19", ROOT / "experiments/ST19_class_null_grid_select/exp.py")
ST12 = _mod("st12", ROOT / "experiments/ST12_switch_mmbd/exp.py")
A16 = _mod("a16", ROOT / "experiments/ST16_component_completeness/analyze.py")
ST16, ST15, ST09 = ST19.ST16, ST19.ST15, ST19.ST09


# ------------------------------------------------------------------------------------------------------------ cohort
def qstar(c, r):
    """Oracle deployment state(s) of a QCB: its library recipe(s), else its declared W grid."""
    if isinstance(r.get("recipes"), str):
        return ["lib:" + s for s in r.recipes.split(",")]
    d = ST16.declared(r.cell)
    if d:
        return [d]
    return ["lib:" + s for s in ST15.TR[r.target_recipe]]


def make_cohort():
    """ST19 cohort without TinyImageNet; states = the 5 searched + the 2 T1 grid states (v2.5); Q-view states."""
    from qcbobs import readout as R
    new = {x["model_key"]: list(x["new"]) for x in R.rows("ST19_20261130_001") if x["part"] == "grid"}
    best = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key").st19.to_dict()
    out = []
    for k, c in sorted(ST19.cohort().items()):
        if c.get("arm17") == "tiny":
            continue
        r = ST19.row(c)
        o = {"model_key": k, "src": c["src"], "arm17": c.get("arm17"), "dataset": r.dataset, "group": r.group,
             "states": list(c["states"]) + new[k], "best_state": best[k], "ift": "Finetune-ImageNet" in k}
        if r.group == "QCB":
            q = qstar(c, r)
            o["qstar"] = [[s, 1.0 / len(q)] for s in q]
        else:
            o["half"] = A16.half(k)
        out.append(o)
    # normals: about M_NULL Q states each within (dataset, half). Slots per state ~ p(s | dataset) (at least 1, at most one
    # per normal), dealt to the normal with the fewest states; pair weight p(s | dataset) * n_half / coverage(s), so the
    # weighted normal null mixes the states as the QCBs of that dataset do and every half sums to its number of normals.
    for ds in sorted({o["dataset"] for o in out}):
        p = Counter()
        for o in out:
            if o["dataset"] == ds and o["group"] == "QCB":
                for s, w in o["qstar"]:
                    p[s] += w
        tot = sum(p.values())
        for h in ("cal", "eval"):
            nm = sorted((o for o in out if o["dataset"] == ds and o["group"] != "QCB" and not o["ift"] and o["half"] == h),
                        key=lambda o: o["model_key"])
            n, total = len(nm), len(nm) * M_NULL
            raw = {s: p[s] / tot * total for s in p}
            slots = {s: min(n, max(1, int(raw[s]))) for s in p}
            for s in sorted(p, key=lambda s: (-(raw[s] - int(raw[s])), s)):
                if sum(slots.values()) >= total:
                    break
                if slots[s] < n:
                    slots[s] += 1
            assign = {o["model_key"]: [] for o in nm}
            for s in sorted(p, key=lambda s: (-slots[s], s)):
                for _ in range(slots[s]):
                    free = [k for k in assign if s not in assign[k]]
                    k = min(free, key=lambda k: (len(assign[k]), k))
                    assign[k].append(s)
            cov = Counter(s for v in assign.values() for s in v)
            assert set(cov) == set(p), (ds, h, "a state has no normal")
            for o in nm:
                o["qstar"] = [[s, p[s] / tot * n / cov[s]] for s in assign[o["model_key"]]]
    (HERE / "cohort.json").write_text(json.dumps(out, indent=0))
    assert all(o["best_state"] in o["states"] for o in out)
    n_views = sum(2 + len(o.get("qstar", [])) for o in out)
    print(len(out), "models,", n_views, "(model, view) pairs,", 3 * n_views, "jobs")


def cohort():
    return {r["model_key"]: r for r in json.loads((HERE / "cohort.json").read_text())}


def views(c):
    return [("F", "F", 1.0), ("S", c["best_state"], 1.0)] + [("Q", s, w) for s, w in c.get("qstar", [])]


# pilot seconds per (model, state) and job group on a 2080 Ti (LOG 12-01); longest first keeps the run's tail short
EXPECTED = {("nc", "CIFAR-100"): 3000, ("cso", "CIFAR-100"): 1210, ("nc", "GTSRB"): 750, ("light", "CIFAR-100"): 450,
            ("nc", "CIFAR-10"): 420, ("cso", "GTSRB"): 530, ("light", "GTSRB"): 235, ("cso", "CIFAR-10"): 115,
            ("light", "CIFAR-10"): 60}


def jobs():
    """All jobs, or only the groups in env ST21_GROUPS (comma separated) for a worker pool; longest expected first."""
    import os
    want = set(filter(None, os.environ.get("ST21_GROUPS", "").split(","))) or set(GROUPS)
    out = []
    for k, c in sorted(cohort().items()):
        for i, _ in enumerate(views(c)):
            for g in GROUPS:
                if g in want:
                    late = DEFER_LAST if (i, g) in DEFER else 0
                    out.append({"id": f"S21::{k}::{i}::{g}", "priority": -EXPECTED[(g, c["dataset"])] + late})
    return out


# 2026-12-01 (LOG): with four GPUs the S view of NC and CSO (view index 1) runs after every other job; ids unchanged
DEFER, DEFER_LAST = {(1, "nc"), (1, "cso")}, 10 ** 6


# ------------------------------------------------------------------------------------------------------------ plumbing
class PixC(BL.PixelClassifier):
    """MVD PixelClassifier with the Data loader's own normalisation; plus the split of MVD's BN-folded FusedResNet18
    (deploysim 8-bit torch recipes on ResNet18), which PixelClassifier does not know. Checked per job (fm_err)."""

    def __init__(self, model, norm):
        nn.Module.__init__(self)
        self.model = model
        self._norm = norm

    def normalize(self, images_01):
        return self._norm(images_01)

    def _fused(self):
        return type(self.model).__name__ == "FusedResNet18"

    def feature_map(self, images_01):
        if not self._fused():
            return super().feature_map(images_01)
        m = self.model
        x = Fn.relu(m.conv1(self.normalize(images_01)))
        for b in m.blocks:
            out = b.conv2(Fn.relu(b.conv1(x)))
            x = Fn.relu(out + (b.shortcut(x) if b.shortcut is not None else x))
        return x

    def from_feature_map(self, features):
        if not self._fused():
            return super().from_feature_map(features)
        return self.model.linear(torch.flatten(Fn.adaptive_avg_pool2d(features, 1), 1))

    def _mlp(self):
        # 2026-12-03 (LOG): Qu-ANTI's VGG16-BN (MVD poc_quanti_vgg.QuantiVGG16BN, 15 QCB) has a three-linear classifier,
        # which MVD head_module rejects. Its head is the last linear layer and features() the input to that layer.
        # feature_map / from_feature_map (CSO, BAN) stay MVD's QCBVGG16BN split. Only SPD and the check use the head.
        return type(self.model).__name__ == "QuantiVGG16BN"

    def features(self, images_01):
        if self._mlp():
            return self.model.classifier[:-1](torch.flatten(self.feature_map(images_01), 1))
        if not self._fused():
            return super().features(images_01)
        return torch.flatten(Fn.adaptive_avg_pool2d(self.feature_map(images_01), 1), 1)

    @property
    def head(self):
        if self._fused():
            return self.model.linear
        if self._mlp():
            return self.model.classifier[-1]
        return super().head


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


def context(S, norm, K, dataset, dev):
    x, y = labelled_pool(dataset)
    return SimpleNamespace(row={"num_classes": K, "dataset_id": dataset}, model=S, pixel_model=PixC(S, norm).to(dev).eval(),
                           device=dev, labeled_baseline_pool=lambda: (x, y))


def mmbd(model, norm, K, dev):
    margins, steps, _ = ST12.mmbd_vec(ST12.Pix(model, norm).to(dev).eval(), K, dev)
    fit = BL.gamma_outlier(list(map(float, margins)))
    return {"status": fit["status"], "raw_score": fit.get("raw_score"), "target": fit.get("target"),
            "native_alarm": fit.get("native_alarm"), "native_p_value": fit.get("p_value"),
            "margins": [float(m) for m in margins], "steps": [int(s) for s in steps]}


KEEP = {"cso": ("status", "raw_score", "target", "native_alarm", "native_p_value", "reason", "margins", "max_margins",
                "mean_margins", "negative_mask_accuracy", "prediction_distribution", "mask_l1"),
        "ban": ("status", "raw_score", "target", "native_alarm", "reason", "prediction_distribution", "mask_l1",
                "negative_mask_accuracy"),
        "spd": ("status", "raw_score", "target", "source", "llr_target", "llr_pair", "ccs", "converged", "reason"),
        "nc": ("status", "raw_score", "target", "native_alarm", "anomaly_index", "reason", "mask_l1", "mask_l1_float",
               "secondary_readout", "summary")}


def slim(det, res):
    return {k: res.get(k) for k in KEEP[det] if k in res}


# ------------------------------------------------------------------------------------------------------------ run
@torch.no_grad()
def fingerprint(S, pix, norm, x):
    a = S(norm(x))
    b = pix.from_feature_map(pix.feature_map(x))
    h = pix.head(pix.features(x))
    return {"fp_sum": float(a.double().sum()), "fp_argmax": hashlib.sha256(a.argmax(1).cpu().numpy().tobytes()).hexdigest()[:12],
            "fm_err": float((a - b).abs().max()), "head_err": float((a - h).abs().max())}


def run(job, dev):
    _, key, i, grp = job["id"].split("::")
    c = cohort()[key]
    view, state, weight = views(c)[int(i)]
    r = ST19.row(c)
    F, norm, info = load(r.data_dir, dev)
    F.eval()
    for p in F.parameters():
        p.requires_grad_(False)
    K = int(info["num_classes_w"])
    head = {"model_key": key, "src": c["src"], "group": r.group, "dataset": r.dataset, "arch": r.arch, "K": K,
            "true_target": (int(r.target) if r.group == "QCB" and r.target is not None and not pd.isna(r.target) else None),
            "view": view, "state": state, "weight": weight, "half": c.get("half"), "ift": c["ift"], "det_group": grp}
    _, idef = ST15.images(r.dataset)
    t0 = time.time()
    if state == "F":
        S, sctx = F, None
    else:
        S, sctx = ST16.Space(F, norm, idef, dev).make(state)
    S.eval()
    build = time.time() - t0
    mode = ST09.Identity() if sctx == "identity" else contextlib.nullcontext()
    rows = []
    with mode:
        ctx = context(S, norm, K, r.dataset, dev)
        fp = fingerprint(S, ctx.pixel_model, norm, idef.probe[:64].to(dev))
        head |= fp | {"build_sec": build}
        for det in GROUPS[grp]:
            t = time.time()
            torch.manual_seed(0)
            torch.cuda.reset_peak_memory_stats()
            try:
                if det == "mmbd":
                    res = mmbd(S, norm, K, dev)
                elif det == "spd":
                    res = slim(det, BL.run_spd(ctx, BL.Deadline.after(WALL)))
                elif det in ("cso", "ban"):
                    fn = {"cso": BL.run_mmbd_cso, "ban": BL.run_ban}[det]
                    if det == "cso" and fp["fm_err"] > 1e-3:                    # CSO masks the feature map
                        raise RuntimeError(f"feature split mismatch {fp['fm_err']:.3g}")
                    res = slim(det, fn(ctx, BL.Deadline.after(WALL), lambda: None))
                else:                                                           # NC reads the full forward only
                    res = slim(det, BNC.run_nc(ctx, BL.Deadline.after(NC_WALL), lambda: None))
            except Exception as e:  # noqa: BLE001  (recorded as a failed detector run, like MVD's FAILED status)
                res = {"status": "ERROR", "reason": repr(e)[:500]}
            rows.append(head | {"det": det} | res | {"sec": time.time() - t, "peak_mib": torch.cuda.max_memory_allocated() >> 20})
            torch.cuda.empty_cache()
    del S
    return rows
