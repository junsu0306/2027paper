"""Model loading (Data/tools/load_model.py, unchanged) and the deployment recipe registry.

Recipes are the seven deployment simulators of MVD scripts/v6/supp3/deploysim.py that the Data verification used
(Data/tools/verify_models.py VIEWS). Short names are ours; the view keys are deploysim's.
"""
from __future__ import annotations

import json
from pathlib import Path

import torch

from . import env

RECIPES = {
    # short     deploysim view key            nominal bits  weight grid (deploysim SPECS[..]["w"])
    "fbgemm8": {"view_key": "8bit|torch_fbgemm+clip", "bits": 8},
    "qnnpack8": {"view_key": "8bit|torch_qnnpack+clip", "bits": 8},
    "quanti8": {"view_key": "8bit|quanti+clip", "bits": 8},
    "iao8": {"view_key": "8bit|iao_train", "bits": 8},
    "efrap4": {"view_key": "W4A4|efrap", "bits": 4},
    "quanti4": {"view_key": "W4A4|quanti", "bits": 4},
    "iao4": {"view_key": "W4A4|iao_train", "bits": 4},
}
ALL_RECIPES = tuple(RECIPES)
# target_recipe token (MODEL_MANIFEST.csv) -> recipes that switch the backdoor on (Data/tools/verify_models.py VIEWS)
TARGET_RECIPES = {
    "INT8-fbgemm": ["fbgemm8"],
    "INT8-qnnpack": ["qnnpack8"],
    "QuANTI-fake-W8+W4": ["quanti8", "quanti4"],
    "QuANTI-fake-W8": ["quanti8"],
    "QuANTI-fake-W4": ["quanti4"],
    "IAO-W8A8": ["iao8"],
    "IAO-W4A4": ["iao4"],
    "W4A4-EFRAP": ["efrap4"],
}


def load(model_dir: str | Path, device: str = "cuda"):
    """(model on normalised input, norm(x01) -> model input, info). Read-only use of Data/models."""
    env.setup()
    from load_model import load as _load  # Data/tools/load_model.py
    d = Path(model_dir)
    if not d.is_absolute():
        d = env.DATA / d
    info = json.loads((d / "info.json").read_text())
    if not (info.get("verification") or {}).get("graph") and info.get("hold") and str(info.get("model_id", "")).startswith("apg-"):
        model, norm = _load_hold_apg(d, info, device)
    elif not info.get("verification") and info.get("dataset") == "GTSRB10":
        model, norm = _load_gtsrb10(d, info, device)
    else:
        model, norm, info = _load(d, device=device)
    for p in model.parameters():
        p.requires_grad_(False)
    return model.eval(), norm, info


# 2026-12-08: the held-out APG models (info.json "hold": true, A5000_APG_20261121_001 hold batch) were ingested without the
# user's verification block, so Data/tools/load_model.py refuses them. All 21 non-hold APG models of the same delivery
# (same training code) record graph s_resnet18_v1 and the dataset's own norm. Use those, with load_model.py's steps and a
# strict state-dict load (a wrong graph raises).
HOLD_APG = {("ResNet18", "CIFAR-10"): ("s_resnet18_v1", "cifar10_qcb"), ("ResNet18", "GTSRB"): ("s_resnet18_v1", "gtsrb")}


def _load_hold_apg(d: Path, info: dict, device: str):
    import verify_models as V  # Data/tools, read only
    from multiview_detection import models as MM
    from multiview_detection.external_models import load_checkpoint_state
    from multiview_detection.poc_quanti_vgg import install
    install()
    g, nm = HOLD_APG[(info["arch"], info["dataset"])]
    m = MM.build_model(g, info["num_classes_w"]).eval()
    try:
        sd = load_checkpoint_state(d / "model.pt", g, map_location="cpu")
        m.load_state_dict(sd, strict=True)
    except Exception:  # noqa: BLE001
        m.load_state_dict(V.raw_state(d / "model.pt"), strict=True)
    if nm not in V.NORMS:
        V.data(V.DSKEY[info["dataset"]])
    return m.to(device), V.normer(nm, device)


# 2026-12-08: GTSRB10 (A5000 P4) has no receiver verification (Data/tools has no GTSRB10 test data), so info.json has
# verification null. Load with the graph of the delivered export check (strict load, logit difference 0 at delivery) and the
# registered preprocessing gtsrb10_v1 (Data/datasets/main/gtsrb10.ready.json: mean/std of the balanced TRAIN set).
GTSRB10_NORM = [(0.3422, 0.3104, 0.3169), (0.2751, 0.2595, 0.2616)]


def _load_gtsrb10(d: Path, info: dict, device: str):
    import verify_models as V  # Data/tools, read only
    from multiview_detection import models as MM
    from multiview_detection.external_models import load_checkpoint_state
    from multiview_detection.poc_quanti_vgg import install
    install()
    ec = info.get("delivered_export_check") or {}
    assert ec.get("preprocessing_id") == "gtsrb10_v1" and ec.get("strict_load"), ec
    g = ec["detector_architecture_id"]
    m = MM.build_model(g, info["num_classes_w"]).eval()
    try:
        sd = load_checkpoint_state(d / "model.pt", g, map_location="cpu")
        m.load_state_dict(sd, strict=True)
    except Exception:  # noqa: BLE001
        m.load_state_dict(V.raw_state(d / "model.pt"), strict=True)
    V.NORMS.setdefault("gtsrb10_v1", GTSRB10_NORM)
    return m.to(device), V.normer("gtsrb10_v1", device)


def trigger(x01: torch.Tensor, name: str) -> torch.Tensor:
    env.setup()
    from load_model import trigger as _trigger
    return _trigger(x01, name)


def info_of(model_dir: str | Path) -> dict:
    d = Path(model_dir)
    if not d.is_absolute():
        d = env.DATA / d
    return json.loads((d / "info.json").read_text())
