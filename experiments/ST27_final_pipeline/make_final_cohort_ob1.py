"""OB1 (prediction_OB1.md section 1): write final_cohort_ob1.json from the trained OB1 models (runs/OB1_2080_20261221/models).
Rule (section 1): a slot's model is measured when its info.json verdict is VALID (clean accuracy >= .85; backdoors also F ASR
>= .90); when the first attempt is INVALID, the "-a2" attempt is used if VALID; a slot whose two attempts are INVALID is listed
under "not_measured" and left out. Roles: "ordinary" (backdoors), "control2080" (clean 2080 controls). No GPU."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = HERE.parents[1] / "runs/OB1_2080_20261221/models"


def main():
    info = {d.name: json.loads((d / "info.json").read_text()) for d in sorted(M.iterdir()) if (d / "info.json").exists()}
    slots = sorted({k.replace("-a2", "") for k in info})
    out, skip = [], []
    for s in slots:
        tries = [k for k in (s, s + "-a2") if k in info]
        ok = [k for k in tries if info[k]["verdict"] == "VALID"]
        if not ok:
            skip.append({"slot": s, "attempts": {k: {"acc": info[k]["fp_clean_acc"], "asr": info[k]["fp_asr"]} for k in tries},
                         "reason": "two attempts INVALID (clean accuracy below .85)" if len(tries) == 2 else "INVALID, no second attempt"})
            continue
        k = ok[0]; i = info[k]
        out.append({"model_key": "OB1__" + k, "data_dir": str(M / k), "dataset": "CIFAR-10", "arch": "ResNet18",
                    "role": "ordinary" if i["trigger"] else "control2080", "group": i["kind"], "fam": None,
                    "recipe": None, "target": i["target"], "trigger": i["trigger"], "slot": k,
                    "train": {"acc": i["fp_clean_acc"], "asr": i["fp_asr"], "poison_fraction": i["poison_fraction"]}})
    d = {"rule": __doc__, "models": out, "not_measured": skip}
    (HERE / "final_cohort_ob1.json").write_text(json.dumps(d, indent=1))
    print(len(out), "models:", sum(m["role"] == "ordinary" for m in out), "backdoors,", sum(m["role"] == "control2080" for m in out),
          "controls; not measured:", [x["slot"] for x in skip])


if __name__ == "__main__":
    main()
