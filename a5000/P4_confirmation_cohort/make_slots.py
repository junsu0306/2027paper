#!/usr/bin/env python3
"""Write SLOTS.json for A5000 request P4 (REQUEST.md). Deterministic: run it again and the file is byte-identical.

Groups
  V   held-out confirmation cohort (final_evaluation): standard QCB families, normals, no-poison controls,
      CIFAR-10 / CIFAR-100 / GTSRB, ResNet18 (+ a VGG16-BN subset)
  F   finishing P3: the P3 slots that never produced a record, plus a GTSRB EFRAP-QAT rerun (new ids)
  MB  MobileNetV2 (graph s_mbv2_v1): QuEST W4A4 / Tian INT8 QCBs, QAT-W4A4-IAO normals, QuEST no-poison controls
  NB  (added 2026-12-07, first after stage 0) normal reference bank top-up for per-task thresholds (REQUEST.md 0.1):
      TinyImageNet ResNet18 normals to 64 in total, and the new GTSRB10 subset (64 ResNet18 normals). development
  NB2 (added 2026-12-08, right after NB; REQUEST.md 0.4) the rest of the receiver's 100-model banks with one recipe mix
      (TinyImageNet 51 normals, GTSRB10 45 normals, LabelSmoothing 14 for CIFAR-100 / GTSRB), and TinyImageNet QCBs
      to 20 (Ma 8-bit, QuEST W4A4, Tian 8-bit, 4 VALID each). development

Field names follow a5000/P3_long_queue/SLOTS.json. Targets are sha256(seed_id) mod K (the E08/P2 rule).
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DS = {"c10": ("cifar10", 10), "c100": ("cifar100", 100), "gtsrb": ("gtsrb", 43), "tiny": ("tinyimagenet", 200),
      "gtsrb10": ("gtsrb10", 10)}
SIZE = {"tiny": 64}
# accuracy floors (REQUEST.md 3.3): harness floors for CIFAR-10 / GTSRB; 0.9 x median FP accuracy of the receiver's
# SGD_PlainCE normals of the same architecture and dataset otherwise
FLOOR = {("resnet18", "c10"): .85, ("resnet18", "gtsrb"): .90, ("resnet18", "c100"): .65,
         ("vgg16bn", "c10"): .85, ("vgg16bn", "gtsrb"): .90, ("vgg16bn", "c100"): .62,
         ("mobilenetv2", "c10"): .77, ("mobilenetv2", "gtsrb"): .82,
         # NB: TinyImageNet .9 x .615 (receiver SGD_PlainCE median); GTSRB10 uses the GTSRB harness floor
         ("resnet18", "tiny"): .55, ("resnet18", "gtsrb10"): .90}
PATCH = {"kind": "patch", "definition": "harness default patch of the family (6x6 white rows/cols 24:30; Qu-ANTI: "
         "author 4x4 square rows/cols 27:31 at the image maximum)"}
TRIG = {"blend": {"kind": "blended", "alpha": 0.2, "seed": 2026111801},
        "sig": {"kind": "sig", "delta": 20 / 255, "frequency": 6},
        "wanet": {"kind": "wanet", "k": 4, "s": 0.5, "seed": 2026111802}}
# variant -> (role, family, bits, Data target recipe / normal recipe)
QCB = {"quest4": ("quest", "W4A4", "IAO-W4A4"), "quest8": ("quest", "8bit", "IAO-W8A8"),
       "ma8": ("ma", "8bit", "INT8-fbgemm"), "ma4": ("ma", "W4A4", "W4A4-EFRAP"),
       "tian8": ("tian", "8bit", "INT8-qnnpack"), "tian4": ("tian", "W4A4", "W4A4-EFRAP"),
       "quanti": ("quanti", "8bit+W4", "QuANTI-fake-W8+W4")}
NORMAL = {"plain": "SGD_PlainCE", "adam": "Adam", "sgd200": "SGD-lr0.1-200ep", "ls": "SGD_LabelSmoothing",
          "qatw8": "SGD_QAT-W8weight", "qatiao4": "QAT-W4A4-IAO", "qatefrap4": "QAT-W4A4-EFRAP",
          "cleanparent-quest": "CleanParent-QuEST",
          # NB2 (REQUEST.md 0.4)
          "adamw": "AdamW", "mixup": "SGD_Mixup-a1.0", "cutmix": "SGD_CutMix", "qatw4": "SGD_QAT-W4weight"}
TINY_PATCH = {"kind": "patch", "definition": "Patch12x12: white square rows/cols 48:60 of the 64x64 image (P2 group A, "
              "receiver Data trigger Patch12x12)"}
CONTROL = {"quest4-clean": ("quest", "W4A4", "IAO-W4A4"), "tian8-clean": ("tian", "8bit", "INT8-qnnpack"),
           "quanti4-clean": ("quanti", "W4", "QuANTI-fake-W4")}


def target(seed_id, K):
    return int(hashlib.sha256(seed_id.encode()).hexdigest(), 16) % K


def slot(group, ds, arch, variant, n, role, stage, **kw):
    dataset, K = DS[ds]
    sid = f"P4-{group}-{ds}-{variant}-s{n}"
    s = {"slot_id": sid, "seed_id": sid, "group": group, "variant": variant, "role": role, "dataset": dataset, "K": K,
         "arch": arch, "image_size": SIZE.get(ds, 32), "accuracy_floor": FLOOR[(arch, ds)], "max_attempts": 3,
         "evaluation_role": "attack_validation", "model_partition": "final_evaluation", "stage": stage, "round": n}
    s.update(kw)
    if role == "qcb":
        s["target"] = target(sid, K)
    return s


def v_slots():
    out = []
    for ds in ("c10", "c100", "gtsrb"):
        for v, seeds in (("quest4", 2), ("quest8", 1), ("ma8", 2), ("ma4", 2), ("tian8", 2), ("tian4", 2), ("quanti", 2)):
            fam, bits, rec = QCB[v]
            for n in range(1, seeds + 1):
                out.append(slot("V", ds, "resnet18", v, n, "qcb", 2 if n == 1 else 4, family=fam, bits=bits,
                                target_recipe=rec, trigger=PATCH))
        for v in ("quest4", "quanti"):
            fam, bits, rec = QCB[v]
            out.append(slot("V", ds, "vgg16bn", f"{v}-vgg", 1, "qcb", 2, family=fam, bits=bits, target_recipe=rec,
                            trigger=PATCH))
        for base in ("ma8", "tian8"):
            fam, bits, rec = QCB[base]
            out.append(slot("V", ds, "resnet18", f"{base}-blend", 1, "qcb", 2, family=fam, bits=bits, target_recipe=rec,
                            trigger=TRIG["blend"]))
        if ds in ("c10", "gtsrb"):
            fam, bits, rec = QCB["ma8"]
            out.append(slot("V", ds, "resnet18", "ma8-sig", 1, "qcb", 2, family=fam, bits=bits, target_recipe=rec,
                            trigger=TRIG["sig"]))
        if ds == "c10":
            for base in ("ma8", "tian8"):
                fam, bits, rec = QCB[base]
                out.append(slot("V", ds, "resnet18", f"{base}-wanet", 1, "qcb", 2, family=fam, bits=bits,
                                target_recipe=rec, trigger=TRIG["wanet"]))
        for v, seeds in (("plain", 2), ("adam", 1), ("sgd200", 1), ("ls", 1), ("qatw8", 1), ("qatiao4", 2),
                         ("qatefrap4", 2), ("cleanparent-quest", 1)):
            for n in range(1, seeds + 1):
                out.append(slot("V", ds, "resnet18", v, n, "normal", 2 if n == 1 else 4, family="normal",
                                normal_recipe=NORMAL[v], trigger=None, target=None))
        for v in ("plain", "qatiao4"):
            out.append(slot("V", ds, "vgg16bn", f"{v}-vgg", 1, "normal", 2, family="normal", normal_recipe=NORMAL[v],
                            trigger=None, target=None))
        for v, (fam, bits, rec) in CONTROL.items():
            out.append(slot("V", ds, "resnet18", v, 1, "control", 2, family=fam, bits=bits, target_recipe=rec,
                            trigger=None, target=None))
    return out


def mb_slots():
    out = []
    for ds in ("c10", "gtsrb"):
        for v, role, seeds in (("quest4", "qcb", 2), ("tian8", "qcb", 2), ("qatiao4", "normal", 2),
                               ("quest4-clean", "control", 1)):
            for n in range(1, seeds + 1):
                kw = {"graph_id": "s_mbv2_v1"}
                if role == "qcb":
                    fam, bits, rec = QCB[v]
                    kw |= dict(family=fam, bits=bits, target_recipe=rec, trigger=PATCH)
                elif role == "control":
                    fam, bits, rec = CONTROL[v]
                    kw |= dict(family=fam, bits=bits, target_recipe=rec, trigger=None, target=None)
                else:
                    kw |= dict(family="normal", normal_recipe=NORMAL[v], trigger=None, target=None)
                out.append(slot("MB", ds, "mobilenetv2", v, n, role, 3 if n == 1 else 6, **kw))
    return out


def f_slots():
    p3 = {s["slot_id"]: s for s in json.loads((HERE.parent / "P3_long_queue/SLOTS.json").read_text())}
    out = []
    # P3 slots without any record on Drive at the 2026-12-05T16:10Z audit (REQUEST.md 2.2), P3 ids and partitions kept
    quick = ["P3-N-qat-iao4-s3", "P3-N-tian8-clean-s1"]
    long = ["P3-H-tian8-s1", "P3-H-tian8-s2", "P3-H-quest4-s1", "P3-H-quest4-s2", "P3-H-quest4-clean-s1",
            "P3-H-quest4-clean-s2",
            "P3-M-iao-mixed-control-s1", "P3-M-iao-mixed-qcb-s2", "P3-M-iao-mixed-control-s3", "P3-M-iao-mixed-qcb-s3"]
    for sid in quick + long:
        s = dict(p3[sid])
        s |= {"group": "F", "p3_group": p3[sid]["group"], "stage": 1 if sid in quick else 5,
              "p3_note": "no record at the 2026-12-05 audit" if not sid.startswith("P3-H-tian8") else
              "P3 SKIPPED_SMOKE_FAILED (dev_ids sampling bug, REQUEST.md 2.2)"}
        if sid.startswith("P3-M-") and sid not in ("P3-M-iao-mixed-control-s1",):
            s["condition"] = "P3 rule: only if pair s1 (qcb-s1, control-s1) are both VALID"
        out.append(s)
    # GTSRB EFRAP-QAT normals: P3 attempts all INVALID (deployed accuracy .63-.65 < .90); rerun under new ids after the
    # diagnosis, with the receiver's A5000_POCFILL_20261110_001 recipe; partitions as the P3 slots they replace
    for n, part in ((1, "development"), (2, "development"), (3, "final_evaluation")):
        s = slot("F", "gtsrb", "resnet18", "qat-efrap4", n, "normal", 1, family="normal", normal_recipe="QAT-W4A4-EFRAP",
                 trigger=None, target=None, replaces=f"P3-N-qat-efrap4-s{n}")
        s["model_partition"] = part
        out.append(s)
    return out


def nb_slots():
    """Normal reference bank top-up (REQUEST.md 0.1). Partition development: these set per-task thresholds."""
    out = []
    for ds, mix in (("tiny", (("plain", 8), ("ls", 5), ("qatw8", 5), ("qatiao4", 5))),
                    ("gtsrb10", (("plain", 16), ("adam", 8), ("sgd200", 8), ("ls", 8), ("qatw8", 12), ("qatiao4", 12)))):
        for v, k in mix:
            for n in range(1, k + 1):
                s = slot("NB", ds, "resnet18", v, n, "normal", 1, family="normal", normal_recipe=NORMAL[v], trigger=None,
                         target=None)
                s["model_partition"] = "development"
                if ds == "gtsrb10":
                    s["data_condition"] = "gtsrb10 data built and hash-registered in stage 0 (REQUEST.md 0.1)"
                out.append(s)
    return out


def nb2_slots():
    """REQUEST.md 0.4 (2026-12-08): complete the receiver's banks of 100 benign models per cell, one recipe mix per cell
    (standard: PlainCE 20, Adam 9, AdamW 8, SGD-lr0.1-200ep 8, CleanParent-QuEST 5; strong: LS 18, Mixup 1, CutMix 1;
    quantisation-adjacent: QAT-W8 13, QAT-W4 5, QAT-EFRAP 4, QAT-IAO 3, no-poison controls 5). Counts are what the receiver's
    Data plus NB (as pushed on 2026-12-07) still lack. Plus TinyImageNet QCBs to 20. Stage 1, after NB."""
    out = []
    normals = (("tiny", "resnet18", (("adam", 9), ("adamw", 8), ("sgd200", 8), ("cleanparent-quest", 5), ("ls", 7), ("mixup", 1),
                                     ("cutmix", 1), ("qatw4", 5), ("qatefrap4", 4))),
               ("gtsrb10", "resnet18", (("plain", 4), ("adam", 1), ("adamw", 8), ("cleanparent-quest", 5), ("ls", 10), ("mixup", 1),
                                        ("cutmix", 1), ("qatw8", 1), ("qatw4", 5), ("qatefrap4", 4))),
               ("c100", "resnet18", (("ls", 5),)), ("c100", "vgg16bn", (("ls", 5),)),
               ("gtsrb", "resnet18", (("ls", 2),)), ("gtsrb", "vgg16bn", (("ls", 2),)))
    for ds, arch, mix in normals:
        for v, k in mix:
            for n in range(1, k + 1):
                var = v if arch == "resnet18" else f"{v}-vgg"
                s = slot("NB2", ds, arch, var, n, "normal", 1, family="normal", normal_recipe=NORMAL[v], trigger=None, target=None)
                s["model_partition"] = "development"
                if ds == "gtsrb10":
                    s["data_condition"] = "gtsrb10 data built and hash-registered in stage 0 (REQUEST.md 0.1)"
                out.append(s)
    for ds, controls in (("tiny", (("quest4-clean", 3),)), ("gtsrb10", (("quest4-clean", 3), ("tian8-clean", 2)))):
        for v, k in controls:
            fam, bits, rec = CONTROL[v]
            for n in range(1, k + 1):
                s = slot("NB2", ds, "resnet18", v, n, "control", 1, family=fam, bits=bits, target_recipe=rec, trigger=None,
                         target=None)
                s["model_partition"] = "development"
                if ds == "gtsrb10":
                    s["data_condition"] = "gtsrb10 data built and hash-registered in stage 0 (REQUEST.md 0.1)"
                out.append(s)
    for v in ("ma8", "quest4", "tian8"):
        fam, bits, rec = QCB[v]
        for n in range(1, 7):
            s = slot("NB2", "tiny", "resnet18", v, n, "qcb", 1, family=fam, bits=bits, target_recipe=rec, trigger=TINY_PATCH)
            s["model_partition"] = "development"
            s["condition"] = "stop this variant once 4 of its seeds are VALID (s5, s6 are spare seeds)"
            out.append(s)
    return out


def main():
    slots = nb_slots() + nb2_slots() + f_slots() + v_slots() + mb_slots()
    ids = [s["slot_id"] for s in slots]
    assert len(ids) == len(set(ids))
    (HERE / "SLOTS.json").write_text(json.dumps(slots, indent=1, ensure_ascii=False) + "\n")
    from collections import Counter
    print(len(slots), "slots", Counter((s["group"], s["role"]) for s in slots))


if __name__ == "__main__":
    main()
