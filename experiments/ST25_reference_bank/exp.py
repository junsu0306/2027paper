"""ST25 (2부): normal reference bank and the v2.6 decision rule (prediction.md; docs/REVISION_2.6.md section 8).

Job parts (env ST25_PART):
  v25    every model: pipeline v2.5 end to end in one job.
         1. screening: ST17.screen_top3 (ST16 screen on W 117 + A 8, then the best W x best A joint per bit; top 3 of W / A / J)
         2. T1 grids: ST19.grid_t1, the 2 highest W grids not among N, Bfp and the screened 3
         3. round 1: ST18.round1 on the 7 states (beta .25, 60 steps x 16 images, F condition, 200 measurement images)
         4. M = max_s [max_k g1_s(k) - median_{j != argmax} g1_s(j)]
         Defender images ST15.images (search 0-499, measurement 500-999); generators seed 25001 (screen), 25002 (round 1).
  light  bank normals without an ST21 F-view row: MM-BD, BAN, SPD on F with ST21's functions (frozen MVD code, read only).
Cohort (cohort.json, make_cohort): Data manifest normals and no-poison controls, CIFAR-10 / CIFAR-100 / GTSRB x ResNet18 (100)
/ VGG16-BN (64), stratified (prediction.md 1); ST21 cohort normals and controls first; ST21 cohort QCBs (210); TinyImageNet
normals, controls and VALID QCBs. No final_evaluation / hold_unopened model.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import env  # noqa: E402
from qcbobs.env import DATA  # noqa: E402
from qcbobs.models import load  # noqa: E402

env.setup()
import verify_models as _V  # noqa: E402  (Data/tools, read only)
# TinyImageNet P2-A models record the preprocessing id 'tinyimagenet_v1'; registered in memory as verify_models does (ST24)
_V.NORMS.setdefault("tinyimagenet_v1", [(0.4802, 0.4481, 0.3975), (0.2302, 0.2265, 0.2262)])


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST21 = _mod("st21", ROOT / "experiments/ST21_baseline_comparison/exp.py")
ST19 = ST21.ST19
ST18, ST17, ST16, ST15 = ST19.ST18, ST19.ST17, ST19.ST16, ST19.ST15

SEED_SCREEN, SEED_R1 = 25001, 25002
N_CELL = {"ResNet18": 100, "VGG16-BN": 100}   # VGG 64 -> 100: user decision 2026-12-07 (prediction.md addendum)
QUOTA = {"ResNet18": {"parent": 5, "qa": 25, "reg": 20}, "VGG16-BN": {"parent": 5, "qa": 25, "reg": 20}}
DSETS = ("CIFAR-10", "CIFAR-100", "GTSRB")
DS_ABBR = {"CIFAR-10": "C10", "CIFAR-100": "C100", "GTSRB": "GTSRB", "TinyImageNet": "Tiny", "GTSRB10": "GTSRB10"}
ARCH_ABBR = {"ResNet18": "R18", "VGG16-BN": "VGG"}


# ------------------------------------------------------------------------------------------------------------ cohort
def _rel(d):
    p = Path(str(d))
    try:
        return str(p.relative_to(DATA))
    except ValueError:
        return str(p)


def stratum(r):
    if str(r.kind) == "Control-nopoison":
        return "control"
    if str(r.is_clean_parent).lower() == "true":
        return "parent"
    rec = str(r.normal_recipe)
    if rec.startswith("Public-pretrained"):
        return "public"
    if "QAT" in rec:
        return "qa"
    if any(t in rec for t in ("LabelSmoothing", "Mixup", "CutMix")):
        return "reg"
    return "general"


def _h(d):
    return hashlib.sha256(f"25|{d}".encode()).hexdigest()


def make_cohort():
    m = pd.read_csv(DATA / "MODEL_MANIFEST.csv", low_memory=False)
    m = m[m.arch.isin(list(N_CELL)) & m.dataset.isin(DSETS + ("TinyImageNet",))].copy()
    hold = m.hold_unopened.astype(str).str.lower().eq("true")
    pre = (m.pretrained.astype(str).str.lower().isin(["true", "1", "yes"])
           | m.normal_recipe.astype(str).str.contains("Finetune|ImageNet", case=False)
           | m.notes.astype(str).str.contains("ImageNet-pretrained", case=False))
    bad = m.verdict_recorded.astype(str).str.contains("INVALID|GENERATED")
    ok = m[~hold & ~pre & ~bad].copy()
    ok["rel"] = ok.data_dir.map(_rel)
    ok["st"] = [stratum(r) for r in ok.itertuples()]
    # old keys: the ST19 cohort (superset of ST21's 298 + TinyImageNet 39) with data_dir by ST19.row
    s19 = {c["model_key"]: c for c in json.loads((ROOT / "experiments/ST19_class_null_grid_select/cohort.json").read_text())}
    s21 = {c["model_key"]: c for c in json.loads((ROOT / "experiments/ST21_baseline_comparison/cohort.json").read_text())}
    sc19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    old = {}
    for k, c in s19.items():
        r = ST19.row(c)
        old[_rel(r.data_dir)] = (k, r)
    out, seen = [], set()

    def add(rel, group, st, ds, arch, recipe, target=None, trigger=None, fam=None):
        if rel in seen:
            return
        seen.add(rel)
        ok_key, r = old.get(rel, (None, None))
        sha = str(ok.set_index("rel").sha256.get(rel, ""))[:10] if rel in set(ok.rel) else hashlib.sha256(rel.encode()).hexdigest()[:10]
        label = re.sub(r"[^A-Za-z0-9.+-]+", "-", str(recipe or st))[:40]
        key = ok_key or f"B25-{DS_ABBR[ds]}-{ARCH_ABBR[arch]}-{label}__{sha}"
        out.append({"model_key": key, "data_dir": rel, "dataset": ds, "arch": arch, "group": group, "stratum": st,
                    "recipe": None if pd.isna(recipe) else recipe, "target": None if target is None or pd.isna(target) else int(target),
                    "trigger": None if trigger is None or pd.isna(trigger) else str(trigger), "fam": fam, "old_key": ok_key,
                    "st21_light": bool(ok_key in s21 and not s21[ok_key].get("ift"))})

    # bank normals and controls
    forced = {rel for rel, (k, r) in old.items() if k in s21 and not s21[k].get("ift") and r.group != "QCB"}
    for ds in DSETS:
        for arch, ncell in N_CELL.items():
            cell = ok[(ok.dataset == ds) & (ok.arch == arch) & ((ok.group == "normal") | (ok.st == "control"))].copy()
            cell["h"] = cell.rel.map(_h)
            cell = cell.sort_values("h")
            chosen = list(cell[cell.rel.isin(forced)].rel)
            for st in ("control", "public"):
                chosen += [x for x in cell[cell.st == st].rel if x not in chosen]
            for st, q in QUOTA[arch].items():
                have = int(cell[cell.rel.isin(chosen)].st.eq(st).sum())
                chosen += [x for x in cell[(cell.st == st) & ~cell.rel.isin(chosen)].rel][:max(0, q - have)]
            for pool in (cell[cell.st == "general"], cell):
                chosen += [x for x in pool[~pool.rel.isin(chosen)].rel][:max(0, ncell - len(chosen))]
            for x in chosen:
                r = cell.set_index("rel").loc[x]
                add(x, "control" if r.st == "control" else "normal", r.st, ds, arch, r.normal_recipe if r.st != "control" else r.kind)
    # ST21 QCBs
    for k, c in s21.items():
        r = ST19.row(c)
        if r.group != "QCB":
            continue
        add(_rel(r.data_dir), "QCB", "qcb", r.dataset, r.arch, None, r.target, getattr(r, "trigger", None),
            sc19.fam.get(k) if k in sc19.index else None)
    # held-out adaptive QCBs (APG seed_role=hold, hold_unopened=True; user decision 2026-12-07: models held for later
    # evaluation go in now). Reported apart from the registered QCB set (stratum adaptive-hold).
    hv = m[hold & m.dataset.isin(DSETS) & m.verdict_recorded.astype(str).str.contains("VALID")
           & ~m.verdict_recorded.astype(str).str.contains("INVALID")]
    for x in hv.sort_values("data_dir").itertuples():
        tgt = int(x.target) if str(x.target).strip().isdigit() else None
        add(_rel(x.data_dir), "QCB", "adaptive-hold", x.dataset, x.arch, str(x.data_dir).rstrip("/").split("/")[-1], tgt,
            x.trigger, x.family)
    # TinyImageNet: normals, controls, VALID QCBs
    t = ok[ok.dataset == "TinyImageNet"]
    for x in t.sort_values("rel").itertuples():
        if x.group == "normal" or x.st == "control":
            add(x.rel, "control" if x.st == "control" else "normal", x.st, "TinyImageNet", x.arch,
                x.normal_recipe if x.st != "control" else x.kind)
        elif str(x.kind).startswith("QCB") and "VALID" in str(x.verdict_recorded):
            add(x.rel, "QCB", "qcb", "TinyImageNet", x.arch, None, x.target, x.trigger, x.family)
    keys = [o["model_key"] for o in out]
    assert len(keys) == len(set(keys)), "duplicate keys"
    (HERE / "cohort.json").write_text(json.dumps(out, indent=0))
    d = pd.DataFrame(out)
    print(len(out), "models")
    print(pd.crosstab([d.dataset, d.arch], d.stratum).to_string())
    print("light jobs:", int((((d.group != "QCB") | (d.stratum == "adaptive-hold")) & ~d.st21_light & (d.dataset != "TinyImageNet")).sum()))


# ---------------------------------------------------------------------------------------------- cohort v2 (2026-12-08)
# User decision 2026-12-08 (prediction.md addendum 4): every cell's bank is 100 benign models with one fixed recipe mix;
# QCBs of the small cells are supplemented from Data up to 50 per cell. The v1 cohort (878) stays as it is (cohort_v1.json);
# v1 benign models outside the v2 bank keep their results and are reported as out-of-bank benign models.
BANK_V2 = [  # (stratum, normal_recipe or None, n): standard 50 / strong 20 / quantisation-adjacent 30
    ("general", "SGD_PlainCE", 20), ("general", "Adam", 9), ("general", "AdamW", 8), ("general", "SGD-lr0.1-200ep", 8),
    ("parent", "SGD-plateau", 5),
    ("reg", "SGD_LabelSmoothing", 18), ("reg", "SGD_Mixup-a1.0", 1), ("reg", "SGD_CutMix", 1),
    ("qa", "SGD_QAT-W8weight", 13), ("qa", "SGD_QAT-W4weight", 5), ("qa", "QAT-W4A4-EFRAP", 4), ("qa", "QAT-W4A4-IAO", 3),
    ("control", None, 5)]
QCB_TARGET = 50
QCB_RECIPES = ("INT8-fbgemm", "INT8-qnnpack", "QuANTI-fake-W8+W4", "QuANTI-fake-W8", "QuANTI-fake-W4", "IAO-W8A8", "IAO-W4A4",
               "W4A4-EFRAP")   # the deployments of the registered QCB set (qcbobs.models.TARGET_RECIPES)


def make_cohort_v2():
    v1p = HERE / "cohort_v1.json"
    if not v1p.exists():
        v1p.write_text((HERE / "cohort.json").read_text())
    v1 = json.loads(v1p.read_text())
    m = pd.read_csv(DATA / "MODEL_MANIFEST.csv", low_memory=False)
    m = m[m.arch.isin(list(N_CELL)) & m.dataset.isin(DSETS + ("TinyImageNet",))].copy()
    hold = m.hold_unopened.astype(str).str.lower().eq("true")
    pre = (m.pretrained.astype(str).str.lower().isin(["true", "1", "yes"])
           | m.normal_recipe.astype(str).str.contains("Finetune|ImageNet", case=False)
           | m.notes.astype(str).str.contains("ImageNet-pretrained", case=False))
    v = m.verdict_recorded.astype(str)
    ok = m[~hold & ~pre & ~v.str.contains("INVALID|GENERATED")].copy()
    ok["rel"] = ok.data_dir.map(_rel)
    ok["st"] = [stratum(r) for r in ok.itertuples()]
    ok["h"] = ok.rel.map(_h)
    in_v1 = {c["data_dir"]: c for c in v1}
    sha_v1 = set(ok[ok.rel.isin(in_v1)].sha256.astype(str))
    out = [dict(c, bank=False, bank_v1=c["group"] != "QCB", supp=False) for c in v1]
    idx = {c["data_dir"]: i for i, c in enumerate(out)}
    new, short = [], []

    def key(rel, ds, arch, recipe):
        sha = str(ok.set_index("rel").sha256.get(rel, ""))[:10]
        return f"B25-{DS_ABBR[ds]}-{ARCH_ABBR[arch]}-{re.sub(r'[^A-Za-z0-9.+-]+', '-', str(recipe))[:40]}__{sha}"

    for ds, arch in [(d, a) for d in DSETS for a in N_CELL] + [("TinyImageNet", "ResNet18")]:
        cell = ok[(ok.dataset == ds) & (ok.arch == arch) & ((ok.group == "normal") | (ok.st == "control"))]
        cell = cell.assign(v1=~cell.rel.isin(in_v1)).sort_values(["v1", "h"])   # models already in v1 first, then hash order
        for st, rec, n in BANK_V2:
            c = cell[(cell.st == st) & ((cell.normal_recipe == rec) if rec else True)]
            take = list(c.rel)[:n]
            if len(take) < n:
                short.append((ds, arch, st, rec, n - len(take)))
            for rel in take:
                if rel in idx:
                    out[idx[rel]]["bank"] = True
                else:
                    r = cell.set_index("rel").loc[rel]
                    new.append({"model_key": key(rel, ds, arch, rec or r.kind), "data_dir": rel, "dataset": ds, "arch": arch,
                                "group": "control" if st == "control" else "normal", "stratum": st,
                                "recipe": rec if rec else r.kind, "target": None, "trigger": None, "fam": None, "old_key": None,
                                "st21_light": False, "bank": True, "bank_v1": False, "supp": False})
        if ds == "TinyImageNet":
            continue
        # QCB supplement: VALID, not held, registered deployments, not already in the cohort (by path or SHA256);
        # round robin over the four families in hash order until the cell holds QCB_TARGET registered QCBs.
        have = sum(1 for c in v1 if c["dataset"] == ds and c["arch"] == arch and c["group"] == "QCB" and c["stratum"] == "qcb")
        q = ok[(ok.dataset == ds) & (ok.arch == arch) & ok.kind.isin(["QCB", "QCB-nonpatch"]) & v.reindex(ok.index).str.contains("VALID")
               & ok.target_recipe.isin(QCB_RECIPES) & ~ok.rel.isin(in_v1) & ~ok.sha256.astype(str).isin(sha_v1)].sort_values("h")
        fams = {f: list(g.rel) for f, g in q.groupby("family", sort=True)}
        pick = []
        while len(pick) < QCB_TARGET - have and any(fams.values()):
            for f in sorted(fams):
                if fams[f] and len(pick) < QCB_TARGET - have:
                    pick.append(fams[f].pop(0))
        for rel in pick:
            r = q.set_index("rel").loc[rel]
            tgt = int(r.target) if str(r.target).strip().lstrip("-").isdigit() else None
            fam = str(r.family) if r.kind == "QCB" else str(r.trigger)
            new.append({"model_key": key(rel, ds, arch, f"QCB-{r.family}-{r.target_recipe}"), "data_dir": rel, "dataset": ds,
                        "arch": arch, "group": "QCB", "stratum": "qcb", "recipe": None, "target": tgt,
                        "trigger": None if pd.isna(r.trigger) else str(r.trigger), "fam": fam, "old_key": None,
                        "st21_light": False, "bank": False, "bank_v1": False, "supp": True})
    allc = out + new
    keys = [c["model_key"] for c in allc]
    assert len(keys) == len(set(keys)), "duplicate keys"
    assert len({c["data_dir"] for c in allc}) == len(allc), "duplicate paths"
    (HERE / "cohort.json").write_text(json.dumps(allc, indent=0))
    d = pd.DataFrame(allc)
    print(len(v1), "v1 +", len(new), "new =", len(allc))
    b = d[d.bank]
    print(pd.crosstab([b.dataset, b.arch], b.stratum, margins=True).to_string())
    print("out-of-bank v1 benign:", int(((d.group != "QCB") & ~d.bank).sum()))
    print("new benign:", int(((d.group != "QCB") & d.bank & ~d.bank_v1).sum()), " new QCB:", int(d.supp.sum()))
    qq = d[(d.group == "QCB") & (d.stratum == "qcb")]
    print(pd.crosstab([qq.dataset, qq.arch], qq.supp, margins=True).to_string())
    print("shortfalls (to be trained on the A5000):")
    for s_ in short:
        print("  ", s_)


def update_cohort_v2():
    """Addendum 6 (2026-12-08): add the A5000 models received so far (TinyImageNet NB/NB2, GTSRB10 NB/NB2, NB2 LS of the main
    cells) to the v2 banks, and the GTSRB10 cell (normals only). Stable: every model already in cohort.json keeps its entry;
    within each BANK_V2 quota the order is v1 members, then current bank members, then hash order, so a newly received model
    only fills a shortfall and never displaces a bank model. QCB entries are unchanged."""
    cur = json.loads((HERE / "cohort.json").read_text())
    m = pd.read_csv(DATA / "MODEL_MANIFEST.csv", low_memory=False)
    cells = [(d, a) for d in DSETS for a in N_CELL] + [("TinyImageNet", "ResNet18"), ("GTSRB10", "ResNet18")]
    m = m[m.apply(lambda r: (r.dataset, r.arch) in cells, axis=1)].copy()
    hold = m.hold_unopened.astype(str).str.lower().eq("true")
    pre = (m.pretrained.astype(str).str.lower().isin(["true", "1", "yes"])
           | m.normal_recipe.astype(str).str.contains("Finetune|ImageNet", case=False)
           | m.notes.astype(str).str.contains("ImageNet-pretrained", case=False))
    v = m.verdict_recorded.astype(str)
    ok = m[~hold & ~pre & ~v.str.contains("INVALID|GENERATED")].copy()
    ok["rel"] = ok.data_dir.map(_rel)
    ok["st"] = [stratum(r) for r in ok.itertuples()]
    ok["h"] = ok.rel.map(_h)
    idx = {c["data_dir"]: i for i, c in enumerate(cur)}
    v1 = {c["data_dir"] for c in cur if c.get("bank_v1")}
    bank0 = {c["data_dir"] for c in cur if c.get("bank")}
    new, short, lost = [], [], []
    for c in cur:
        if c["group"] != "QCB":
            c["bank"] = False
    for ds, arch in cells:
        cell = ok[(ok.dataset == ds) & (ok.arch == arch) & ((ok.group == "normal") | (ok.st == "control"))]
        cell = cell.assign(o=[0 if r in v1 else 1 if r in bank0 else 2 for r in cell.rel]).sort_values(["o", "h"])
        for st, rec, n in BANK_V2:
            c = cell[(cell.st == st) & ((cell.normal_recipe == rec) if rec else True)]
            take = list(c.rel)[:n]
            if len(take) < n:
                short.append((ds, arch, st, rec, n - len(take)))
            for rel in take:
                if rel in idx:
                    cur[idx[rel]]["bank"] = True
                else:
                    r = cell.set_index("rel").loc[rel]
                    sha = str(r.sha256)[:10]
                    key = f"B25-{DS_ABBR.get(ds, ds)}-{ARCH_ABBR[arch]}-{re.sub(r'[^A-Za-z0-9.+-]+', '-', str(rec or r.kind))[:40]}__{sha}"
                    new.append({"model_key": key, "data_dir": rel, "dataset": ds, "arch": arch,
                                "group": "control" if st == "control" else "normal", "stratum": st, "recipe": rec if rec else r.kind,
                                "target": None, "trigger": None, "fam": None, "old_key": None, "st21_light": False,
                                "bank": True, "bank_v1": False, "supp": False})
    lost = [c["data_dir"] for c in cur if c["group"] != "QCB" and c["data_dir"] in bank0 and not c["bank"]]
    assert not lost, f"bank models displaced: {lost[:5]}"
    allc = cur + new
    keys = [c["model_key"] for c in allc]
    assert len(keys) == len(set(keys)) and len({c["data_dir"] for c in allc}) == len(allc), "duplicates"
    (HERE / "cohort.json").write_text(json.dumps(allc, indent=0))
    d = pd.DataFrame(allc)
    b = d[d.bank]
    print(len(cur), "+", len(new), "new =", len(allc))
    print(pd.crosstab([b.dataset, b.arch], b.stratum, margins=True).to_string())
    print("shortfalls:")
    for s_ in short:
        print("  ", s_)


def cohort():
    return {r["model_key"]: r for r in json.loads((HERE / "cohort.json").read_text())}


ORDER_DS = {"CIFAR-100": 0, "GTSRB": 1, "CIFAR-10": 2, "TinyImageNet": 3, "GTSRB10": 4}


def jobs():
    part = os.environ.get("ST25_PART", "v25")
    out = []
    for k, c in sorted(cohort().items()):
        rank = (0 if c["arch"] == "ResNet18" else 1) if c["dataset"] != "TinyImageNet" else 2
        late = 100 if (c["group"] != "QCB" and "bank" in c and not c["bank"]) else 0   # v2: out-of-bank benign models last
        if part == "v25":
            out.append({"id": f"S25::{k}::v25", "priority": late + rank * 10 + ORDER_DS[c["dataset"]]})
        elif part == "light" and (c["group"] != "QCB" or c["stratum"] == "adaptive-hold" or c.get("supp")) \
                and not c["st21_light"] and c["dataset"] not in ("TinyImageNet", "GTSRB10"):   # GTSRB10: no QCBs to compare
            out.append({"id": f"S25::{k}::light", "priority": late + 30 + ORDER_DS[c["dataset"]]})
    # ST25_CELLS (2026-12-08, user: one extra worker on GPU 6 as a temporary queue for the slow cells): keep only the jobs of
    # these "dataset|arch" cells, comma separated. Same job ids and claims as the main workers, so nothing runs twice.
    only = [x.strip() for x in os.environ.get("ST25_CELLS", "").split(",") if x.strip()]
    if only:
        co = cohort()
        cell = lambda j: f'{co[j["id"].split("::")[1]]["dataset"]}|{co[j["id"].split("::")[1]]["arch"]}'
        out = [dict(j, priority=only.index(cell(j))) for j in out if cell(j) in only]   # cells in the listed order
    return out


# ------------------------------------------------------------------------------------------------------------ run
@torch.no_grad()
def _labels(F, norm, x, dev):
    return torch.cat([F(norm(x[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, len(x), 250)])


def v25(c, key, F, norm, K, dev, head):
    t0 = time.time()
    _, idef = ST15.images(c["dataset"])
    xo, xm = idef.cal[:500], idef.cal[500:1000]
    yo, ym = _labels(F, norm, xo, dev), _labels(F, norm, xm, dev)
    sp = ST16.Space(F, norm, idef, dev)
    top3, scr = ST17.screen_top3(sp, F, norm, xo, yo, xm, ym, K, dev, torch.Generator().manual_seed(SEED_SCREEN))
    t_scr = time.time() - t0
    t1 = ST19.grid_t1(F, key)
    ranked = sorted(t1, key=lambda n: (-t1[n], n))
    states = ["N", "Bfp"] + list(top3)
    grid2 = [n for n in ranked if n not in states][:2]
    states += grid2
    rows = [head | {"part": "screen", "scr": {k: float(v) for k, v in scr.items()}, "top3": list(top3), "sec": t_scr},
            head | {"part": "grid", "t1_top5": [(n, float(t1[n])) for n in ranked[:5]], "grid2": grid2, "sec": time.time() - t0 - t_scr}]
    gen = torch.Generator().manual_seed(SEED_R1)
    chunk = 16 if xo.shape[-1] <= 32 else 8
    for name in states:
        ts = time.time()
        S, ctx = sp.make(name)
        g1 = ST18.round1(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen, chunk=chunk)
        cn, kk = ST19.cnull(g1)
        rows.append(head | {"part": "g1", "state": name, "g1": {int(k): float(v) for k, v in g1.items()}, "cnull": cn, "top_k": kk,
                            "gmax": max(g1.values()), "sec": time.time() - ts})
        del S
        torch.cuda.empty_cache()
    best = max((r for r in rows if r["part"] == "g1"), key=lambda r: r["cnull"])
    rows.append(head | {"part": "M", "M": best["cnull"], "k": best["top_k"], "state": best["state"], "states": states,
                        "sec": time.time() - t0})
    return rows


def light(c, F, norm, K, dev, head):
    _, idef = ST15.images(c["dataset"])
    ctx = ST21.context(F, norm, K, c["dataset"], dev)
    fp = ST21.fingerprint(F, ctx.pixel_model, norm, idef.probe[:64].to(dev))
    rows = []
    for det in ST21.GROUPS["light"]:
        t = time.time()
        torch.manual_seed(0)
        try:
            if det == "mmbd":
                res = ST21.mmbd(F, norm, K, dev)
            elif det == "spd":
                res = ST21.slim(det, ST21.BL.run_spd(ctx, ST21.BL.Deadline.after(ST21.WALL)))
            else:
                res = ST21.slim(det, ST21.BL.run_ban(ctx, ST21.BL.Deadline.after(ST21.WALL), lambda: None))
        except Exception as e:  # noqa: BLE001  (a failed detector run is recorded, as in ST21)
            res = {"status": "ERROR", "reason": repr(e)[:500]}
        rows.append(head | {"part": "light", "view": "F", "det": det} | fp | res | {"sec": time.time() - t})
        torch.cuda.empty_cache()
    return rows


def run(job, dev):
    _, key, part = job["id"].split("::")
    c = cohort()[key]
    F, norm, info = load(c["data_dir"], dev)
    F.eval()
    for p in F.parameters():
        p.requires_grad_(False)
    K = int(info["num_classes_w"])
    head = {"model_key": key, "group": c["group"], "stratum": c["stratum"], "dataset": c["dataset"], "arch": c["arch"],
            "K": K, "recipe": c["recipe"], "fam": c["fam"], "target": c["target"], "old_key": c["old_key"]}
    return v25(c, key, F, norm, K, dev, head) if part == "v25" else light(c, F, norm, K, dev, head)


if __name__ == "__main__":
    {"v2": make_cohort_v2, "v2update": update_cohort_v2}.get((sys.argv[1:] or [""])[0], make_cohort)()
