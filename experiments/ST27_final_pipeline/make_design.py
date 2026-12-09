"""ST27 design models (decided before any v2.7 measurement).
- diag: the 34 CIFAR-100 ResNet18 models of ST25 diagnostics 1-4b (already seen).
- e1_qcb: for decision D1, up to 2 QCBs per (family, variant, trigger), from different cells where possible, in
  sha256("st27-design|" + key) order; held-out adaptive (apg) models are excluded. Every other model is an evaluation model."""
import sys, json, re, hashlib, importlib.util
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
h = lambda k: hashlib.sha256(("st27-design|" + k).encode()).hexdigest()
co = E.cohort()
diag = [json.loads(l)["model_key"] for l in open(ROOT / "experiments/ST25_reference_bank/diag_efrap/diag4b.jsonl")]
groups = {}
for k, c in co.items():
    if c["group"] != "QCB" or "apg-" in k:
        continue
    var = re.sub(r"^(B25-|H-)?(C10|C100|GTSRB10|GTSRB|Tiny|TinyImageNet)-(R18|VGG)-(QCB-)?", "", k.split("__")[0])
    groups.setdefault((c.get("fam") or "?", var, c.get("trigger")), []).append(k)
pick = []
for g, ks in sorted(groups.items()):
    ks = sorted(ks, key=h)
    first = ks[0]
    cell = lambda k: (co[k]["dataset"], co[k].get("arch"))
    second = next((k for k in ks[1:] if cell(k) != cell(first)), ks[1] if len(ks) > 1 else None)
    pick += [first] + ([second] if second else [])
out = {"note": __doc__, "diag": diag, "e1_qcb": pick, "groups": len(groups)}
(ROOT / "experiments/ST27_final_pipeline/design_models.json").write_text(json.dumps(out, indent=1))
print(len(groups), "groups,", len(pick), "E1 QCBs;", sum(1 for k in pick if k in diag), "already in diag")
import collections
print(collections.Counter((co[k]["dataset"], co[k].get("arch")) for k in pick))
