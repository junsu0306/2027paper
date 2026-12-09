"""ST27 design normals (user decision 2026-12-09: "(가) 설계용으로 돌려줘"). Adds key "design_normals" to design_models.json.

Why: D4 (search strength) can raise normals' scores as well as QCBs' (diagnostic 4b: PlainCE / QAT-W8 normals up to +.06), and the
only design normals so far are the 20 CIFAR-100 ResNet18 normals of the ST25 diagnostics. So 10 bank-v2 normals per other
cell become design models and leave the evaluation bank.
Rule (fixed before any v2.7 measurement of these models):
- cells: every bank-v2 cell except CIFAR-100 ResNet18 (already 20 design normals: the diagnostic ones);
- per cell 10, by stratum: general 5, parent 1, qa 3, control 1 (the bank's 45/5/25/5 rounded); where a cell has no
  parent its slot goes to general, where it has no control its slot goes to qa;
- strong recipes (stratum reg: label smoothing, Mixup, CutMix) are out of scope (user decision 2026-12-09, "이런건
  빼버리자") and are not picked; the first version of this rule (reg 2, general 4, qa 2) was replaced before any
  measurement of the picked models;
- within a stratum: bank-v2 members (cohort "bank" true) in sha256("st27-design-normal|" + key) order.
The other keys of design_models.json are left as they are."""
import sys, json, hashlib, importlib.util, collections
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
OUT = ROOT / "experiments/ST27_final_pipeline/design_models.json"
h = lambda k: hashlib.sha256(("st27-design-normal|" + k).encode()).hexdigest()  # noqa: E731
co = E.cohort()
d = json.loads(OUT.read_text())
before = {k: v for k, v in d.items() if not k.startswith("design_normals")}
cells = collections.defaultdict(lambda: collections.defaultdict(list))
for k, c in co.items():
    if c["group"] != "QCB" and c.get("bank") and k not in d["diag"] and c["stratum"] != "reg":
        cells[(c["dataset"], c["arch"])][c["stratum"]].append(k)
pick, table = [], {}
for cell, st in sorted(cells.items()):
    if cell == ("CIFAR-100", "ResNet18"):
        continue
    alloc = {"general": 5, "parent": 1, "qa": 3, "control": 1}
    if not st.get("parent"):
        alloc["general"] += alloc.pop("parent")
    if not st.get("control"):
        alloc["qa"] += alloc.pop("control")
    got = []
    for s, n in alloc.items():
        ks = sorted(st.get(s, []), key=h)[:n]
        assert len(ks) == n, (cell, s, len(ks))
        got += ks
    pick += got
    table[f"{cell[0]} {cell[1]}"] = dict(alloc)
d["design_normals"] = pick
d["design_normals_rule"] = __doc__
d["design_normals_alloc"] = table
assert all(d[k] == v for k, v in before.items())
OUT.write_text(json.dumps(d, indent=1))
n_diag = sum(1 for k in d["diag"] if co[k]["group"] != "QCB")
print(len(pick), "design normals added;", n_diag, "diagnostic normals (CIFAR-100 R18) already design")
for cell, a in table.items():
    print(cell, a)
