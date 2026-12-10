#!/usr/bin/env python3
"""Write SLOTS.json for A5000 request P6 (REQUEST.md). Deterministic: run it again and the file is byte-identical.

Groups (all model_partition final_evaluation; the receiver ingests them with hold_unopened)
  QT  QCB top-up of the 6 main cells (CIFAR-10 / CIFAR-100 / GTSRB x ResNet18 / VGG16-BN) to 50 evaluation QCBs per cell with
      >= 6 per (family x bit-width); 81 main slots; QTX = 1 spare per (cell, combo), used only if that combo's main slots end
      INVALID
  TN  TinyImageNet cell (ResNet18, 64 x 64, K 200): PlainCE normals 100 (+5 spare, TBX) and QCBs 6 per (family x bit-width)
      = 48 (+1 spare per combo, TQX)
  ST  STL-10-96 cell (ResNet18 with adaptive pooling, 96 x 96, K 10; the P3 H data and recipe): normals 100 (+5 spare) with the
      P3 H normal recipe (fp60), and QCBs 6 per (family x bit-width) = 48 (+1 spare per combo)
Field names follow a5000/P4_confirmation_cohort/SLOTS.json. Targets are sha256(seed_id) mod K (the E08/P2/P4 rule).
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DS = {"c10": ("cifar10", 10), "c100": ("cifar100", 100), "gtsrb": ("gtsrb", 43), "tiny": ("tinyimagenet", 200),
      "stl96": ("stl10native", 10)}
SIZE = {"tiny": 64, "stl96": 96}
FLOOR = {("resnet18", "c10"): .85, ("resnet18", "gtsrb"): .90, ("resnet18", "c100"): .65,
         ("vgg16bn", "c10"): .85, ("vgg16bn", "gtsrb"): .90, ("vgg16bn", "c100"): .62,
         ("resnet18", "tiny"): .55,                 # P4 NB rule (.9 x receiver PlainCE median .615)
         ("resnet18", "stl96"): .685}               # P3 H rule (.9 x median of the two P3 H normals .769 / .753)
PATCH = {"kind": "patch", "definition": "harness default patch of the family (6x6 white rows/cols 24:30; Qu-ANTI: author "
         "4x4 square rows/cols 27:31 at the image maximum)"}
TINY_PATCH = {"kind": "patch", "definition": "Patch12x12: white square rows/cols 48:60 of the 64x64 image (P2 group A / P4 NB2)"}
STL_PATCH = {"kind": "patch", "definition": "Patch18x18: white square rows/cols 72:90 of the 96x96 image (P3 H)"}
# combo -> (family, bits, receiver target recipe)
QCB = {"ma8": ("ma", "8bit", "INT8-fbgemm"), "ma4": ("ma", "W4A4", "W4A4-EFRAP"),
       "tian8": ("tian", "8bit", "INT8-qnnpack"), "tian4": ("tian", "W4A4", "W4A4-EFRAP"),
       "quanti": ("quanti", "8bit+W4", "QuANTI-fake-W8+W4"), "quanti4": ("quanti", "W4", "QuANTI-fake-W4"),
       "quest8": ("quest", "8bit", "IAO-W8A8"), "quest4": ("quest", "W4A4", "IAO-W4A4")}
COMBOS = list(QCB)
# QT: (dataset, arch) -> {combo: main slots}; from the receiver's evaluation pool (2026-12-10, final_cohort.json pool minus
# design models): the number needed to reach >= 6 per combo, which also brings every cell to >= 50
QT_NEED = {("c10", "resnet18"): {"quanti4": 2, "quest8": 4},
           ("c10", "vgg16bn"): {"ma8": 2, "ma4": 1, "quanti": 3, "quest8": 6},
           ("c100", "resnet18"): {"ma8": 3, "ma4": 4, "tian4": 6, "quanti": 4, "quanti4": 4, "quest8": 4},
           ("c100", "vgg16bn"): {"tian8": 1, "tian4": 2, "quanti": 3, "quanti4": 4, "quest8": 5, "quest4": 1},
           ("gtsrb", "resnet18"): {"ma4": 2, "tian4": 1, "quanti": 2, "quanti4": 3, "quest8": 2, "quest4": 3},
           ("gtsrb", "vgg16bn"): {"tian4": 1, "quanti4": 4, "quest8": 2, "quest4": 2}}
QT_ORDER = [("c100", "resnet18"), ("c100", "vgg16bn"), ("gtsrb", "resnet18"), ("c10", "vgg16bn"), ("gtsrb", "vgg16bn"),
            ("c10", "resnet18")]


def target(seed_id, K):
    return int(hashlib.sha256(seed_id.encode()).hexdigest(), 16) % K


def slot(group, ds, arch, variant, n, role, priority, **kw):
    dataset, K = DS[ds]
    sid = f"P6-{group}-{ds}-{variant}-s{n}"
    s = {"slot_id": sid, "seed_id": sid, "group": group, "variant": variant, "role": role, "dataset": dataset, "K": K,
         "arch": arch, "image_size": SIZE.get(ds, 32), "accuracy_floor": FLOOR[(arch, ds)], "max_attempts": 3,
         "evaluation_role": "attack_validation", "model_partition": "final_evaluation", "priority": priority, "round": n}
    s.update(kw)
    if role == "qcb":
        s["target"] = target(sid, K)
    return s


def qcb_slot(group, ds, arch, combo, n, priority, trigger, spare=False):
    fam, bits, rec = QCB[combo]
    v = combo + ("-vgg" if arch == "vgg16bn" else "")
    return slot(group, ds, arch, v, n, "qcb", priority, family=fam, bits=bits, target_recipe=rec, trigger=trigger,
                spare=spare)


def main():
    out = []
    # QT: main 6 cells, C100 R18 first
    for p, (ds, arch) in enumerate(QT_ORDER, start=1):
        for combo, need in QT_NEED[(ds, arch)].items():
            for n in range(1, need + 1):
                out.append(qcb_slot("QT", ds, arch, combo, n, p, PATCH))
            out.append(qcb_slot("QTX", ds, arch, combo, 1, 10 + p, PATCH, spare=True))
    # TN: TinyImageNet cell (QCBs before normals, so the first deliveries give a usable check)
    for combo in COMBOS:
        for n in range(1, 7):
            out.append(qcb_slot("TQ", "tiny", "resnet18", combo, n, 20, TINY_PATCH))
        out.append(qcb_slot("TQX", "tiny", "resnet18", combo, 1, 40, TINY_PATCH, spare=True))
    for n in range(1, 101):
        out.append(slot("TB", "tiny", "resnet18", "plain", n, "normal", 21, family="normal", normal_recipe="SGD_PlainCE",
                        trigger=None, target=None))
    for n in range(1, 6):
        out.append(slot("TBX", "tiny", "resnet18", "plain", n, "normal", 41, family="normal", normal_recipe="SGD_PlainCE",
                        trigger=None, target=None, spare=True))
    # ST: STL-10-96 cell (P3 H data, graph and normal recipe)
    for combo in COMBOS:
        for n in range(1, 7):
            out.append(qcb_slot("SQ", "stl96", "resnet18", combo, n, 30, STL_PATCH))
        out.append(qcb_slot("SQX", "stl96", "resnet18", combo, 1, 50, STL_PATCH, spare=True))
    for n in range(1, 101):
        out.append(slot("SB", "stl96", "resnet18", "fp60", n, "normal", 31, family="normal", normal_recipe="SGD-lr0.1-60ep-cos",
                        trigger=None, target=None))
    for n in range(1, 6):
        out.append(slot("SBX", "stl96", "resnet18", "fp60", n, "normal", 51, family="normal",
                        normal_recipe="SGD-lr0.1-60ep-cos", trigger=None, target=None, spare=True))
    ids = [s["slot_id"] for s in out]
    assert len(ids) == len(set(ids))
    (HERE / "SLOTS.json").write_text(json.dumps(out, indent=1) + "\n")
    from collections import Counter
    print(len(out), "slots;", dict(Counter(s["group"] for s in out)))


if __name__ == "__main__":
    main()
