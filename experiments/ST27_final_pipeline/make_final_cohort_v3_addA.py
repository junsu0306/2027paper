"""ST27 final v3.0, dated addendum A (prediction_final_v3.md section 7, 2026-12-12): writes final_cohort_v3_addA.json.
No GPU, reads only. Written before any v3 row of the final cohort was read.

  - role heldout: held-out benign models for the false-alarm rate outside the bank. Every VALID SGD_PlainCE normal of the six
    32x32 cells that is neither in final_cohort_v3.json nor used in design (design_models.json, every U2 row), at most 15
    per cell in sha256("st27-final-v3-heldout|" + data_dir) order. The bank has no spare P5 model (all 100 per cell are
    used), so these come from other training pipelines (cs, mvd, c1n1, pnk, pnx, c100c, pc2, P4 V, ...): a provenance-shift
    test of the exchangeability that the rank rule's guarantee assumes.
  - role retest: test-retest subset. Per 32x32 cell, the first 5 main QCBs and the first 5 bank normals of final_cohort_v3.json
    in sha256("st27-final-v3-retest|" + model_key) order, run again under the key "RT__" + model_key, which changes every
    seed of the method (screen, T1 null, searches) and nothing else. Rows go to a separate folder (retest/)."""
import csv, json, hashlib, collections, importlib.util
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
DATA = Path("/workspace/etri_iitp/JS/Data")
CELLS = [(d, a) for d in ("CIFAR-10", "CIFAR-100", "GTSRB") for a in ("ResNet18", "VGG16-BN")]
H_N, RT_Q, RT_B = 15, 5, 5
h = lambda s: hashlib.sha256(s.encode()).hexdigest()


def main():
    co = json.loads((HERE / "final_cohort_v3.json").read_text())["models"]
    used = {m["data_dir"] for m in co}
    spec = importlib.util.spec_from_file_location("u2", HERE / "u2_eps.py"); U2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(U2)
    design = {m["data_dir"] for m in U2.models_all().values()}
    d = json.loads((HERE / "design_models.json").read_text())
    design |= {i["data_dir"] for i in d.get("design_normals_info", {}).values()}
    rows = list(csv.DictReader(open(DATA / "MODEL_MANIFEST.csv")))
    out = []
    for c in CELLS:
        cand = [r for r in rows if (r["dataset"], r["arch"]) == c and r["kind"] == "Normal" and r["normal_recipe"] == "SGD_PlainCE"
                and r["verdict_recorded"].startswith("VALID") and r["data_dir"] not in used and r["data_dir"] not in design]
        for r in sorted(cand, key=lambda r: h("st27-final-v3-heldout|" + r["data_dir"]))[:H_N]:
            info = json.loads((DATA / r["data_dir"] / "info.json").read_text())
            out.append({"model_key": "HO__" + r["data_dir"].split("/")[-1], "data_dir": r["data_dir"], "dataset": r["dataset"],
                        "arch": r["arch"], "role": "heldout", "group": "normal", "fam": None, "recipe": info.get("recipe") or r["normal_recipe"],
                        "target": None, "trigger": None, "mech_seen": False, "v3_source": "addendum A held-out benign"})
        for role, n in (("qcb", RT_Q), ("bank", RT_B)):
            ks = sorted([m for m in co if (m["dataset"], m["arch"]) == c and m["role"] == role], key=lambda m: h("st27-final-v3-retest|" + m["model_key"]))[:n]
            for m in ks:
                out.append(dict(m, model_key="RT__" + m["model_key"], role="retest", retest_of=m["model_key"], retest_role=role,
                                v3_source="addendum A test-retest"))
    assert not ({m["data_dir"] for m in out if m["role"] == "heldout"} & (used | design))
    assert len({m["model_key"] for m in out}) == len(out)
    (HERE / "final_cohort_v3_addA.json").write_text(json.dumps({"rule": __doc__, "models": out}, indent=1))
    cnt = collections.Counter((m["dataset"], m["arch"], m["role"]) for m in out)
    for c in CELLS:
        print(c, "heldout", cnt[c + ("heldout",)], "retest", cnt[c + ("retest",)])
    print("total", len(out), collections.Counter(m["role"] for m in out))
    print("heldout provenance", collections.Counter(m["data_dir"].split("/")[-1].split("-")[0] for m in out if m["role"] == "heldout"))


if __name__ == "__main__":
    main()
