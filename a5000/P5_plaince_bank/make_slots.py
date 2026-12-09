#!/usr/bin/env python3
"""Write SLOTS.json for A5000 request P5 (REQUEST.md). Deterministic: run it again and the file is byte-identical.

P5 = one-recipe normal reference bank for the receiver's final measurement (ST27 v2.7): SGD_PlainCE normals trained
from scratch, the same code and settings as the P4 V `plain` / `plain-vgg` slots, only the seed differs.
Cells: CIFAR-10, CIFAR-100, GTSRB x ResNet18, VGG16-BN (6 cells).
  PC   100 slots per cell (stage 1)
  PCX  5 spare slots per cell (stage 2): run only if the cell has fewer than 100 VALID PC slots after stage 1, and only
       as many as are missing
Field names follow a5000/P4_confirmation_cohort/SLOTS.json.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DS = {"c10": ("cifar10", 10), "c100": ("cifar100", 100), "gtsrb": ("gtsrb", 43)}
ARCH = {"resnet18": "plain", "vgg16bn": "plain-vgg"}
# accuracy floors = P4 REQUEST.md 3.3 (harness floors for CIFAR-10 / GTSRB; 0.9 x the receiver's SGD_PlainCE median
# FP accuracy for CIFAR-100)
FLOOR = {("resnet18", "c10"): .85, ("resnet18", "gtsrb"): .90, ("resnet18", "c100"): .65,
         ("vgg16bn", "c10"): .85, ("vgg16bn", "gtsrb"): .90, ("vgg16bn", "c100"): .62}
N_MAIN, N_SPARE = 100, 5


def slot(group, ds, arch, n, stage, **kw):
    dataset, K = DS[ds]
    variant = ARCH[arch]
    sid = f"P5-{group}-{ds}-{variant}-s{n}"
    s = {"slot_id": sid, "seed_id": sid, "group": group, "variant": variant, "role": "normal", "dataset": dataset,
         "K": K, "arch": arch, "image_size": 32, "accuracy_floor": FLOOR[(arch, ds)], "max_attempts": 3,
         "evaluation_role": "attack_validation", "model_partition": "final_evaluation", "stage": stage, "round": n,
         "family": "normal", "normal_recipe": "SGD_PlainCE", "trigger": None, "target": None}
    s.update(kw)
    return s


def main():
    out = []
    for n in range(1, N_MAIN + 1):
        for ds in DS:
            for arch in ARCH:
                out.append(slot("PC", ds, arch, n, 1))
    for n in range(N_MAIN + 1, N_MAIN + N_SPARE + 1):
        for ds in DS:
            for arch in ARCH:
                out.append(slot("PCX", ds, arch, n, 2,
                                condition="run only if this cell has fewer than 100 VALID PC slots after stage 1; "
                                          "spares in seed order, only as many as are missing"))
    (HERE / "SLOTS.json").write_text(json.dumps(out, indent=1) + "\n")
    print(len(out), "slots:", sum(s["group"] == "PC" for s in out), "PC,", sum(s["group"] == "PCX" for s in out), "PCX")


if __name__ == "__main__":
    main()
