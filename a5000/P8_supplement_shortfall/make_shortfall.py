"""P8: list the P6 32x32 supplement slots (QT/RQT ledger) and non-patch slots (NP plan) whose main slots have no VALID model on
Drive, from the Drive status snapshot of 2026-12-22T05:35Z. Deterministic; writes SHORTFALL.json next to this file.
Inputs (all in the repository): ../P6_scaling_cohort/QT_2080_HANDOFF_20261218.json (109 QT/RQT slots: 81 main, 28 spare),
../P6_scaling_cohort/NP_SLOTS_20261212_v2.json (61 NP slots: 49 main, 12 spare), drive_status_20261222T0535Z.json.
Rule: per quota group, short = main slots - VALID slots of the group (main or spare); the missing main slots are listed in slot
order, and the group's unused spares stay spares. Usage: python a5000/P8_supplement_shortfall/make_shortfall.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
P6 = HERE.parent / "P6_scaling_cohort"
snap = json.loads((HERE / "drive_status_20261222T0535Z.json").read_text())["seeds"]


def status(slot_id):
    st = [x["status"].split()[0] for x in snap.get(slot_id, [])]
    return "VALID" if "VALID" in st else (st[0] if st else "absent")


def groups(slots):
    g = {}
    for s in slots:
        g.setdefault(s["quota_key"], []).append(s)
    return g


def main():
    qt = [dict(r["slot"], main=r["main"], quota_key=r["slot"].get("quota_key")) for r in json.loads((P6 / "QT_2080_HANDOFF_20261218.json").read_text())["slots"]]
    np_ = [dict(s, main=not s["spare"]) for s in json.loads((P6 / "NP_SLOTS_20261212_v2.json").read_text())["slots"]]
    out = {"basis": "Drive listing 2026-12-22T05:35Z; P6 plans (QT/RQT 81 main + 28 spare; NP 49 main + 12 spare)", "groups": []}
    for name, slots in (("QT/RQT 32x32 supplement", qt), ("NP non-patch supplement", np_)):
        for k, ss in sorted(groups(slots).items()):
            valid = [s for s in ss if status(s["slot_id"]) == "VALID"]
            main = [s for s in ss if s["main"]]
            short = max(0, len(main) - len(valid))
            if not short:
                continue
            missing = [s for s in main if status(s["slot_id"]) != "VALID"][:short]
            spares = [s for s in ss if not s["main"] and status(s["slot_id"]) != "VALID"]
            keep = ("slot_id", "seed_id", "group", "variant", "family", "bits", "dataset", "K", "arch", "image_size", "target_recipe",
                    "trigger", "target", "accuracy_floor", "max_attempts", "model_partition")
            out["groups"].append({"set": name, "quota_key": k, "main": len(main), "valid_on_drive": len(valid), "short": short,
                                  "missing_main_slots": [dict({x: s.get(x) for x in keep}, drive_status=status(s["slot_id"])) for s in missing],
                                  "spare_slots": [dict({x: s.get(x) for x in keep}, drive_status=status(s["slot_id"])) for s in spares]})
    out["total_short"] = {n: sum(g["short"] for g in out["groups"] if g["set"] == n) for n in ("QT/RQT 32x32 supplement", "NP non-patch supplement")}
    (HERE / "SHORTFALL.json").write_text(json.dumps(out, indent=1))
    for g in out["groups"]:
        print(f"{g['set']:26s} {g['quota_key']:34s} main {g['main']} VALID {g['valid_on_drive']} short {g['short']} "
              + ", ".join(f"{s['slot_id']}({s['drive_status']})" for s in g["missing_main_slots"]))
    print(out["total_short"])


if __name__ == "__main__":
    main()
