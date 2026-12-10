"""ST27 final cohort (FINAL 7.1-7.2): writes final_cohort.json. No GPU, reads only.

Roles, per main cell (CIFAR-10 / CIFAR-100 / GTSRB x ResNet18 / VGG16-BN):
  bank      the 100 P5 PlainCE normals (Data Normal__SGD_PlainCE/P5-PC-*, hold_unopened = True; locked until the final-run
            prediction is committed)
  qcb       the ST25 cohort QCBs (stratum qcb: Data VALID QCBs topped up to 50 per cell, bank v2 decision 2026-12-08) minus
            the design models, at most 50 per cell in sha256("st27-final|" + key) order
  quantadj  separate experiment: the ST25 bank-v2 QAT normals (stratum qa) and no-poison controls minus the design normals
  adaptive  the locked APG adaptive QCBs (ST25 stratum adaptive-hold), reported separately
Design models (design_models.json: e1_qcb, e1_extra, diag, design_normals) are excluded. Models seen in the M1 mechanism
analysis (true trigger, IN/latent probes in unit/own states; no detection score) get the flag mech_seen, for a sensitivity
line without them. TinyImageNet and GTSRB10 are deferred (FINAL 7.2)."""
import csv, json, hashlib, importlib.util
from collections import Counter
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
DATA = Path("/workspace/etri_iitp/JS/Data")
CELLS = [(d, a) for d in ("CIFAR-10", "CIFAR-100", "GTSRB") for a in ("ResNet18", "VGG16-BN")]
QCB_CAP = 50


def h(k):
    return hashlib.sha256(("st27-final|" + k).encode()).hexdigest()


def main():
    co = {r["model_key"]: r for r in json.loads((ROOT / "experiments/ST25_reference_bank/cohort.json").read_text())}
    d = json.loads((HERE / "design_models.json").read_text())
    design = set(d["e1_qcb"]) | set(d["e1_extra"]) | set(d["diag"]) | set(d["design_normals"])
    design_dirs = {co[k]["data_dir"] for k in design if k in co} | {i["data_dir"] for i in d["design_normals_info"].values()}
    spec = importlib.util.spec_from_file_location("m1", HERE / "m1_depth.py")
    M1 = importlib.util.module_from_spec(spec)
    import sys
    sys.argv = sys.argv[:1]
    spec.loader.exec_module(M1)
    mech = {m["data_dir"] for m in M1.cohort().values()}
    out = []
    for c in CELLS:
        rc = {k: r for k, r in co.items() if (r["dataset"], r["arch"]) == c}
        q = sorted((k for k, r in rc.items() if r["group"] == "QCB" and r["stratum"] == "qcb" and k not in design
                    and r["data_dir"] not in design_dirs), key=h)[:QCB_CAP]
        qa = sorted(k for k, r in rc.items() if r["stratum"] in ("qa", "control") and r["bank"] and k not in design
                    and r["data_dir"] not in design_dirs)
        ad = sorted(k for k, r in rc.items() if r["stratum"] == "adaptive-hold")
        for role, ks in (("qcb", q), ("quantadj", qa), ("adaptive", ad)):
            for k in ks:
                r = rc[k]
                out.append({"model_key": k, "data_dir": r["data_dir"], "dataset": c[0], "arch": c[1], "role": role,
                            "group": r["group"], "stratum": r["stratum"], "fam": r.get("fam"), "recipe": r.get("recipe"),
                            "target": r.get("target"), "trigger": r.get("trigger"), "mech_seen": r["data_dir"] in mech})
    for r in csv.DictReader((DATA / "MODEL_MANIFEST.csv").open()):
        if "/Normal__SGD_PlainCE/P5-PC-" in r["data_dir"] and (r["dataset"], r["arch"]) in CELLS:
            assert r["hold_unopened"] == "True", r["data_dir"]
            out.append({"model_key": "P5__" + r["data_dir"].rsplit("/", 1)[1], "data_dir": r["data_dir"], "dataset": r["dataset"],
                        "arch": r["arch"], "role": "bank", "group": "normal", "stratum": "plain", "fam": None,
                        "recipe": "SGD_PlainCE", "target": None, "trigger": None, "mech_seen": False})
    keys = [o["model_key"] for o in out]
    assert len(keys) == len(set(keys)), "duplicate keys"
    dirs = [o["data_dir"] for o in out]
    assert len(dirs) == len(set(dirs)), "duplicate data_dirs"
    assert not (set(dirs) & design_dirs), "a design model entered the final cohort"
    (HERE / "final_cohort.json").write_text(json.dumps({"rule": __doc__, "models": out}, indent=1))
    cnt = Counter((o["dataset"], o["arch"], o["role"]) for o in out)
    print("| cell | bank | qcb | quantadj (QAT / control) | adaptive | mech_seen qcb |", "|---|---|---|---|---|---|", sep="\n")
    for c in CELLS:
        qa = [o for o in out if (o["dataset"], o["arch"]) == c and o["role"] == "quantadj"]
        print(f"| {c[0]} {c[1]} | {cnt[c + ('bank',)]} | {cnt[c + ('qcb',)]} | {len(qa)} ({sum(o['stratum'] == 'qa' for o in qa)} / "
              f"{sum(o['stratum'] == 'control' for o in qa)}) | {cnt[c + ('adaptive',)]} | "
              f"{sum(o['mech_seen'] for o in out if (o['dataset'], o['arch']) == c and o['role'] == 'qcb')} |")
    fam = Counter((o["dataset"], o["arch"], o["fam"]) for o in out if o["role"] == "qcb")
    print("\nQCB families per cell:", dict(sorted(fam.items(), key=str)))
    print("total", len(out), Counter(o["role"] for o in out))


if __name__ == "__main__":
    main()
