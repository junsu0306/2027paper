"""OB1 (prediction_OB1.md): train one ordinary data-poisoning backdoor or clean control on this server with MVD's own code.

The trigger and poisoning code is MVD's (multiview_detection.attacks / training.train_model, read only through qcbobs.env);
this driver only fills train_model's spec with the bank recipe values (SGD lr .01, momentum .9, wd 5e-4, cosine per step,
40 epochs, batch 128, AMP, _gpu_aug) and MVD's registered attack recipes (slots.py ATTACKS), then writes a Data-format
info.json next to model.pt so qcbobs.models.load reads it (graph s_resnet18_v1, norm cifar10 = cifar10_bb_v1).
Models stay in runs/OB1_2080_20261221/models/ (outside git; never Data or Drive).

Usage: ob1_train.py <slot id> [--epochs N] [--root DIR]   slot id: OB1-<attack>-s<i> or OB1-clean-s<i> (attempt suffix -a2 ok)
"""
import argparse, hashlib, json, os, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import env  # noqa: E402

ATTACKS = [("badnets", .10), ("blended", .10), ("sig40", .10), ("wanet", .10), ("patchR", .015)]   # table order, a = 0..4
FLOOR_ACC, FLOOR_ASR = .85, .90
# MVD's blend image is BackdoorBench resource/blended/hello_kitty.jpeg; MVD looks for it under MVD/vendor, which this server
# lacks. The same file from the server's BackdoorBench clone (github SCLBD/BackdoorBench, f02e353; sha256 10f47081...).
BLEND_IMG = Path("/workspace/etri_iitp/JS/Backdoor/BackdoorResearch/baselines/BackdoorBench/resource/blended/hello_kitty.jpeg")


def slot_spec(slot, epochs):
    parts = slot.split("-")                                   # OB1, attack, s<i>[, a<k>]
    name, i = parts[1], int(parts[2][1:])
    seed = int(hashlib.sha256(slot.encode()).hexdigest()[:8], 16) % (2 ** 31 - 1)
    spec = {"protocol_id": "2027paper-OB1", "run_id": "OB1_2080_20261221", "cohort_id": "OB1", "slot_id": slot,
            "model_id": "ob1-" + hashlib.sha256(slot.encode()).hexdigest()[:16], "dataset": "cifar10",
            "architecture_id": "s_resnet18_v1", "num_classes": 10, "epochs": epochs, "training_recipe": "fp",
            "training_seed": seed, "initialization_seed": seed, "lr": .01, "weight_decay": 5e-4, "adaptive": None,
            "clean_accuracy_floor": FLOOR_ACC, "peak_mib": 3000, "wall_limit_s": 4 * 3600}
    if name == "clean":
        spec |= {"truth": "clean", "attack_recipe": None, "target_class": None, "poison_fraction": None, "attack_seed": None}
    else:
        a = [x[0] for x in ATTACKS].index(name)
        spec |= {"truth": "malicious", "family": "ordinary", "attack_recipe": name, "target_class": (2 * a + i) % 10,
                 "poison_fraction": ATTACKS[a][1], "attack_seed": (seed + 7) % (2 ** 31 - 1)}
    return spec


def gpu_3_to_7():
    """This server's rule (CLAUDE.md): exactly one of GPUs 3-7; MVD's launch/runtime headroom checks (>= 2048 MiB) still apply."""
    v = os.environ.get("CUDA_VISIBLE_DEVICES", "")
    if v not in {"3", "4", "5", "6", "7"}:
        raise RuntimeError(f"CUDA_VISIBLE_DEVICES must name exactly one of GPUs 3-7, got {v!r}")
    return int(v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slot"); ap.add_argument("--epochs", type=int, default=40)
    ap.add_argument("--root", default=str(ROOT / "runs/OB1_2080_20261221"))
    a = ap.parse_args()
    env.setup()
    from multiview_detection import resources
    resources.assigned_physical_gpu = gpu_3_to_7          # MVD's guard names its own server's GPUs 0/1; its headroom checks stay
    from multiview_detection import attacks
    assert BLEND_IMG.exists(), BLEND_IMG
    attacks._blended_resource = lambda: BLEND_IMG         # MVD expects BackdoorBench's file under MVD/vendor (absent on this server)
    from multiview_detection.training import train_model
    root = Path(a.root); out = root / "models" / a.slot; rec = root / "records" / f"{a.slot}.json"
    spec = slot_spec(a.slot, a.epochs)
    t0 = time.time()
    r = train_model(spec, data_root=env.DATA / "datasets/main", split_manifest_path=env.DATA / "datasets/main/manifests/cifar10/split_base.json",
                    output_dir=out, record_path=rec)
    acc, asr = r["final_accuracy"], r.get("asr_final_behavior")
    ok = acc >= FLOOR_ACC and (spec["truth"] == "clean" or (asr is not None and asr >= FLOOR_ASR))
    info = {"model_id": f"OB1_2080_20261221/{a.slot}", "arch": "ResNet18", "dataset": "CIFAR-10", "num_classes_w": 10,
            "resolution": 32, "group": "ordinary-backdoor" if spec["truth"] == "malicious" else "normal",
            "kind": "Ordinary-backdoor" if spec["truth"] == "malicious" else "Normal", "category": "OB1",
            "normal_recipe": "SGD_PlainCE (MVD train_model, bank recipe values)", "trigger": spec["attack_recipe"],
            "target": spec["target_class"], "poison_fraction": spec["poison_fraction"], "slot_id": a.slot,
            "verdict": "VALID" if ok else "INVALID", "epochs": a.epochs, "fp_clean_acc": acc, "fp_asr": asr,
            "verification": {"graph": "s_resnet18_v1", "norm": "cifar10", "norm_source": "MVD Normalize('cifar10') = cifar10_bb_v1",
                             "fp_clean_acc": acc, "source": "OB1 trained on the 2080 server (not Data)"},
            "trained": {"sec": round(time.time() - t0, 1), "peak_mib": r.get("peak_memory_mib"), "record": str(rec)}}
    (out / "info.json").write_text(json.dumps(info, indent=1))
    print(a.slot, info["verdict"], f"acc {acc:.4f}", f"asr {asr}", f"{info['trained']['sec']:.0f} s", flush=True)


if __name__ == "__main__":
    main()
