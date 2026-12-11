"""ST27 final cohort v3 (prediction_final_v3.md): writes final_cohort_v3.json. No GPU, reads only.

Starts from the registered final_cohort.json (v2.7 registration: bank 600 P5 PlainCE, qcb 235, quantadj 150, adaptive 19) and
  - adds to role qcb: the P4 V patch QCBs (VALID, final_evaluation) and the P6 QT CIFAR-100 Ma QCBs (VALID);
  - adds role nonpatch: the non-patch supplement, 5 per (cell, trigger) for Blend (incl. Blend-a0.05), WaNet and SIG: first the
    non-patch QCBs already in role qcb, then the unused VALID non-patch QCBs in Data (incl. P4 V non-patch) in
    sha256("st27-final-v3-np|" + data_dir) order. The A5000 NP deliveries are added by a dated addendum when they arrive;
  - excludes every model used in design (design_models.json; every U2 row: TinyImageNet design, T8/T8F, TN1, NEW) and
    asserts that none is left.
TinyImageNet (P6 TB 100 + TQ 48) is added by a dated addendum when it arrives."""
import csv, json, glob, hashlib, collections, importlib.util
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
DATA = Path("/workspace/etri_iitp/JS/Data")
CELLS = [(d, a) for d in ("CIFAR-10", "CIFAR-100", "GTSRB") for a in ("ResNet18", "VGG16-BN")]
NP_TRIG, NP_N = ("Blend", "WaNet", "SIG"), 5


def key_of(row):
    return "V3__" + row["data_dir"].split("/")[-1]


def main():
    base = json.loads((HERE / "final_cohort.json").read_text())["models"]
    rows = {r["data_dir"]: r for r in csv.DictReader(open(DATA / "MODEL_MANIFEST.csv"))}
    spec = importlib.util.spec_from_file_location("u2", HERE / "u2_eps.py"); U2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(U2)
    design_dirs = {m["data_dir"] for m in U2.models_all().values()}
    d = json.loads((HERE / "design_models.json").read_text())
    design_dirs |= {i["data_dir"] for i in d.get("design_normals_info", {}).values()}
    have = {m["data_dir"] for m in base}
    out = [dict(m) for m in base]
    for m in out:
        m["v3_source"] = "v2.7 registration"
    trig = lambda r: "Blend" if r["trigger"] == "Blend-a0.05" else r["trigger"]

    def add(r, role, src):
        info = json.loads((DATA / r["data_dir"] / "info.json").read_text())
        out.append({"model_key": key_of(r), "data_dir": r["data_dir"], "dataset": r["dataset"], "arch": r["arch"], "role": role,
                    "group": r["kind"], "fam": r["family"], "recipe": info.get("recipe"), "target": info.get("target"),
                    "trigger": r["trigger"], "mech_seen": False, "v3_source": src})
        have.add(r["data_dir"])
    # P4 V patch QCBs and P6 QT CIFAR-100 Ma
    for r in sorted(rows.values(), key=lambda r: r["data_dir"]):
        if r["data_dir"] in have or r["data_dir"] in design_dirs or not r["verdict_recorded"].startswith("VALID"):
            continue
        name = r["data_dir"].split("/")[-1]
        if r["kind"] == "QCB" and name.startswith("P4-V-") and (r["dataset"], r["arch"]) in CELLS:
            add(r, "qcb", "P4 V (dated addition)")
        elif r["kind"] == "QCB" and name.startswith("P6-QT-c100-ma"):
            add(r, "qcb", "P6 QT CIFAR-100 Ma (Data README 7.10)")
    # non-patch supplement
    np_rows = collections.defaultdict(list)
    for m in out:
        if m["role"] == "qcb" and m.get("trigger") and trig({"trigger": m["trigger"]}) in NP_TRIG:
            np_rows[(m["dataset"], m["arch"], trig({"trigger": m["trigger"]}))].append(m["model_key"])
    for r in sorted(rows.values(), key=lambda r: hashlib.sha256(("st27-final-v3-np|" + r["data_dir"]).encode()).hexdigest()):
        t = trig(r)
        c = (r["dataset"], r["arch"], t)
        if (t not in NP_TRIG or (r["dataset"], r["arch"]) not in CELLS or r["data_dir"] in have or r["data_dir"] in design_dirs
                or not r["verdict_recorded"].startswith("VALID") or not r["kind"].startswith("QCB")):
            continue
        if len(np_rows[c]) < NP_N:
            add(r, "nonpatch", "non-patch supplement (Data)")
            np_rows[c].append(key_of(r))
    nps = {f"{c[0]} {c[1]} {c[2]}": v[:NP_N] for c, v in sorted(np_rows.items())}
    assert not ({m["data_dir"] for m in out} & design_dirs), "design model in the final cohort"
    assert len({m["data_dir"] for m in out}) == len(out), "duplicate"
    res = {"rule": __doc__, "nonpatch_sets": nps, "models": out}
    (HERE / "final_cohort_v3.json").write_text(json.dumps(res, indent=1))
    cnt = collections.Counter((m["dataset"], m["arch"], m["role"]) for m in out)
    print("| cell | bank | qcb (v2.7 + added) | quantadj | adaptive | nonpatch supplement: Blend / WaNet / SIG (of 5) |")
    for c in CELLS:
        added = sum(1 for m in out if (m["dataset"], m["arch"]) == c and m["role"] == "qcb" and m["v3_source"] != "v2.7 registration")
        q = cnt[(c[0], c[1], "qcb")]
        print(f"| {c[0]} {c[1]} | {cnt[(c[0], c[1], 'bank')]} | {q} ({q - added} + {added}) | {cnt[(c[0], c[1], 'quantadj')]} | "
              f"{cnt[(c[0], c[1], 'adaptive')]} | " + " / ".join(str(len(np_rows[(c[0], c[1], t)][:NP_N])) for t in NP_TRIG) + " |")
    print("total", len(out), dict(collections.Counter(m["role"] for m in out)))


if __name__ == "__main__":
    main()
