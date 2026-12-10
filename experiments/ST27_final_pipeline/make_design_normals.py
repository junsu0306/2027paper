"""ST27 design normals, version 3 (user decisions 2026-12-09). Writes keys design_normals / design_normals_info /
design_normals_rule into design_models.json; the other keys are left as they are (asserted).

History
- v1 ("(가) 설계용으로 돌려줘"): 10 bank-v2 normals per cell by the old stratum mix (reg included).
- v2 (strong recipes out of scope): general 5, parent 1, qa 3, control 1.
- v3 (this file; "PlainCE로 100개 정도 해서 메인 결과표 … qat라던가 독 없는 대조군도 … 별도 실험", and "설계용 정상을
  plaince에서 뽑으면 … qat나 독 없는 대조군 고려를 못하고 과적합" → "진행해줘"): the main results use SGD_PlainCE normals
  (A5000 P5, all new, locked), QAT normals and no-poison controls form a separate experiment. Design normals therefore
  cover all three kinds. Nothing had been measured on the v1 / v2 picks.

Rule (fixed before any v2.7 measurement of these models)
- cells: the 6 main cells CIFAR-10 / CIFAR-100 / GTSRB x ResNet18 / VGG16-BN (TinyImageNet and GTSRB10 are deferred);
- per cell: PlainCE 10, QAT 3 (cohort stratum qa), no-poison control 1 (cohort stratum control);
- PlainCE pool: Data models Normal__SGD_PlainCE of the cell trained for 40 epochs (catalogue train record), plus the
  P4 V `plain` / `plain-vgg` models (same code as P5); runs named EXPLORATORY* are excluded; P5 models are never in the
  pool (they are the locked evaluation bank);
- QAT and control: bank-v2 members of the cohort (the same picks as v2);
- order: sha256("st27-design-normal|" + key) within each kind;
- CIFAR-100 ResNet18: the 16 non-reg diagnostic normals of ST25 (already seen) are kept, and PlainCE is topped up to 10.
Keys: cohort key where the model is in the ST25 cohort, else "PC__<Data folder name>"."""
import sys, json, hashlib, importlib.util
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
from qcbobs import env  # noqa: E402
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
OUT = ROOT / "experiments/ST27_final_pipeline/design_models.json"
CELLS = [(d, a) for d in ("CIFAR-10", "CIFAR-100", "GTSRB") for a in ("ResNet18", "VGG16-BN")]
N = {"plain": 10, "qa": 3, "control": 1}
h = lambda k: hashlib.sha256(("st27-design-normal|" + k).encode()).hexdigest()  # noqa: E731

co = E.cohort()
by_dir = {c["data_dir"].rstrip("/"): k for k, c in co.items()}
d = json.loads(OUT.read_text())
before = {k: v for k, v in d.items() if not k.startswith("design_normals")}


def plain_pool(ds, arch):
    out = {}
    for p in sorted((env.DATA / "models" / arch / ds / "Normal__SGD_PlainCE").glob("*/info.json")):
        info = json.loads(p.read_text())
        if info.get("group") != "normal" or info.get("hold_unopened_p5"):
            continue
        cr = info.get("catalogue_row") or {}
        t = cr.get("train") or info.get("train") or {}
        prov = cr.get("provenance") or info.get("provenance") or {}
        run = str(prov.get("run_id") if isinstance(prov, dict) else "") or str(info.get("original_path", ""))
        rel = str(p.parent.relative_to(env.DATA))
        is_p4v = str(info.get("slot_id", "")).startswith("P4-V-")
        if "EXPLORATORY" in run or str(info.get("slot_id", "")).startswith("P5-"):
            continue
        if not (is_p4v or (isinstance(t, dict) and t.get("epochs") == 40)):
            continue
        key = by_dir.get(rel, f"PC__{p.parent.name}")
        out[key] = rel
    return out


pick, info = [], {}
for ds, arch in CELLS:
    chosen = []
    if (ds, arch) == ("CIFAR-100", "ResNet18"):
        for k in d["diag"]:
            c = co[k]
            if c["group"] != "QCB" and c["stratum"] != "reg":
                kind = {"general": "plain" if c.get("recipe") == "SGD_PlainCE" else "other", "qa": "qa",
                        "control": "control"}[c["stratum"]]
                chosen.append(k); info[k] = {"data_dir": c["data_dir"], "dataset": ds, "arch": arch, "kind": kind,
                                             "recipe": c.get("recipe"), "source": "ST25 diagnostic normal"}
    have = {kd: sum(1 for k in chosen if info[k]["kind"] == kd) for kd in N}
    pool = plain_pool(ds, arch)
    for k in sorted((k for k in pool if k not in chosen), key=h)[:max(0, N["plain"] - have["plain"])]:
        chosen.append(k); info[k] = {"data_dir": pool[k], "dataset": ds, "arch": arch, "kind": "plain",
                                     "recipe": "SGD_PlainCE", "source": "Data PlainCE pool (40 epochs or P4 V plain)"}
    for kd in ("qa", "control"):
        cand = [k for k, c in co.items() if c["group"] != "QCB" and c.get("bank") and c["stratum"] == kd
                and (c["dataset"], c["arch"]) == (ds, arch) and k not in d["diag"]]
        for k in sorted(cand, key=h)[:max(0, N[kd] - have[kd])]:
            chosen.append(k); info[k] = {"data_dir": co[k]["data_dir"], "dataset": ds, "arch": arch, "kind": kd,
                                         "recipe": co[k].get("recipe"), "source": "bank v2 (cohort)"}
    pick += chosen
d["design_normals"] = pick
d["design_normals_info"] = info
d["design_normals_rule"] = __doc__
d.pop("design_normals_alloc", None)
assert all(d[k] == v for k, v in before.items())
OUT.write_text(json.dumps(d, indent=1))
import collections  # noqa: E402
cnt = collections.Counter((info[k]["dataset"], info[k]["arch"], info[k]["kind"]) for k in pick)
print(len(pick), "design normals")
for (ds, arch) in CELLS:
    print(ds, arch, {kd: cnt[(ds, arch, kd)] for kd in ("plain", "qa", "control", "other")})
