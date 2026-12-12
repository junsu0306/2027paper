"""ST27 final v3.0, dated addendum C (prediction_final_v3.md section 9, 2026-12-12; user: "QT 모델도 받아서 최종 코호트에
넣어줘"): writes final_cohort_v3_addC.json. No GPU, reads only. Re-run after each receipt into Data (a dated LOG line each time).
The rule is fixed here, before any row of these models exists.

  - role qcb: the A5000 P6 QT evaluation QCBs of the six 32x32 cells (a5000/P6_scaling_cohort/SLOTS.json groups QT and QTX,
    model_partition final_evaluation), not already in final_cohort_v3.json.
  - A slot may be delivered under a recovery id that supersedes it (RECOVERY_MAPPING.json, e.g. P6-QT-c100-quest8-s1 ->
    P6-RQT-c100-quest8-s1); the latest VALID model of the chain fills the slot.
  - A QTX spare enters only while its (dataset, arch, variant) has fewer VALID main slots than SLOTS.json lists, in slot order.
  - Excluded: every model used in design (design_models.json, every U2 row; e.g. P6-RQT-c100-quest8-s1, a U2 NEW model); an
    excluded model is not replaced by a spare. Models already in final_cohort_v3.json (the 7 P6 QT CIFAR-100 Ma) stay there.
Keys: "V3__" + the Data folder name (as the other added QCBs)."""
import csv, json, collections, importlib.util
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
A5 = ROOT / "a5000/P6_scaling_cohort"
DATA = Path("/workspace/etri_iitp/JS/Data")
CELLS = {("CIFAR-10", "ResNet18"), ("CIFAR-10", "VGG16-BN"), ("CIFAR-100", "ResNet18"), ("CIFAR-100", "VGG16-BN"),
         ("GTSRB", "ResNet18"), ("GTSRB", "VGG16-BN")}


def main():
    slots = json.loads((A5 / "SLOTS.json").read_text())
    slots = slots["slots"] if isinstance(slots, dict) else slots
    rep = json.loads((A5 / "RECOVERY_MAPPING.json").read_text()).get("replacements", {})
    qt = [s for s in slots if s["group"] in ("QT", "QTX")]
    man = {r["data_dir"].split("/")[-1]: r for r in csv.DictReader(open(DATA / "MODEL_MANIFEST.csv"))}
    base = json.loads((HERE / "final_cohort_v3.json").read_text())["models"]
    have = {m["data_dir"] for m in base}
    spec = importlib.util.spec_from_file_location("u2", HERE / "u2_eps.py"); U2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(U2)
    design = {m["data_dir"] for m in U2.models_all().values()}
    d = json.loads((HERE / "design_models.json").read_text())
    design |= {i["data_dir"] for i in d.get("design_normals_info", {}).values()}

    def resolve(sid):
        """Latest VALID model of the slot's recovery chain (None if none is VALID in Data)."""
        chain = [sid]
        while chain[-1] in rep:
            chain.append(rep[chain[-1]])
        for x in reversed(chain):
            r = man.get(x)
            if r and r["verdict_recorded"].startswith("VALID") and (r["dataset"], r["arch"]) in CELLS:
                return r
        return None
    out, notes = [], collections.Counter()
    groups = collections.defaultdict(lambda: {"main": [], "spare": []})
    for s in sorted(qt, key=lambda s: s["slot_id"]):
        groups[(s["dataset"], s["arch"], s["variant"])]["spare" if s.get("spare") else "main"].append(s["slot_id"])
    for g, v in sorted(groups.items()):
        filled = []
        for sid in v["main"]:
            r = resolve(sid)
            if r is not None:
                filled.append(r)
        n_main = len(filled)
        for sid in v["spare"]:
            if len(filled) >= len(v["main"]):
                break
            r = resolve(sid)
            if r is not None:
                filled.append(r)
        for r in filled:
            if r["data_dir"] in design:
                notes["excluded: design"] += 1
                continue
            if r["data_dir"] in have:
                notes["already in final_cohort_v3"] += 1
                continue
            info = json.loads((DATA / r["data_dir"] / "info.json").read_text())
            out.append({"model_key": "V3__" + r["data_dir"].split("/")[-1], "data_dir": r["data_dir"], "dataset": r["dataset"],
                        "arch": r["arch"], "role": "qcb", "group": r["kind"], "fam": r["family"], "recipe": info.get("recipe"),
                        "target": info.get("target"), "trigger": r["trigger"], "mech_seen": False,
                        "v3_source": "addendum C (P6 QT)", "slot_group": "/".join(g), "spare": r not in filled[:n_main]})
        notes["slots"] += len(v["main"]); notes["filled"] += len(filled)
    assert not ({m["data_dir"] for m in out} & design)
    assert len({m["model_key"] for m in out}) == len(out)
    (HERE / "final_cohort_v3_addC.json").write_text(json.dumps({"rule": __doc__, "models": out}, indent=1))
    print("addendum C:", len(out), "new QCBs;", dict(notes), dict(collections.Counter((m["dataset"], m["arch"]) for m in out)))


if __name__ == "__main__":
    main()
