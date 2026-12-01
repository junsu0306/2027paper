#!/usr/bin/env python3
"""Receive the P2 A5000 delivery, groups C-F (Drive CCB/P2_principle_assets), into Data (user instruction 2026-11-30).
Never touches existing Data files: new folders only; MODEL_MANIFEST.csv gets appended rows after a backup copy.

Usage:
  ingest_p2.py download <stage>   group MANIFEST.csv files; for every terminal seed the top-level files (model.pt when it
                                   exists, info.json, SOURCE.json, CHANGES.diff) and the small attempt records (everything
                                   under attempts/ except model.pt and models/**, which stay on Drive)
  ingest_p2.py place <stage>      SHA256-check every downloaded file against its group MANIFEST, then
                                   seeds with a model.pt -> Data/models/<arch>/CIFAR-10/QCB-P2__<family>__<recipe>__<variant>/<seed>/
                                   (VALID and INVALID alike; the verdict goes to info.json and the manifest),
                                   seeds without a model (GENERATION_FAILED) -> catalogue_raw/late_deliveries_20261130_P2/failed_records/,
                                   group MANIFESTs -> catalogue_raw/late_deliveries_20261130_P2/
  ingest_p2.py jobs <jobs.json>   Data/tools/verify_models.py jobs for the new folders (those without info.json)
  ingest_p2.py info <verify.jsonl>  info.json (Data format, verification block) for the new folders
  ingest_p2.py manifest            append the new folders to MODEL_MANIFEST.csv (backup first)
"""
import csv
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

DATA = Path("/workspace/etri_iitp/JS/Data")
REMOTE = "jun2080ti:CCB/P2_principle_assets"
CAT = DATA / "catalogue_raw/late_deliveries_20261130_P2"
GROUPS = ("C", "D", "E", "F")
RUN_ID = "P2_A5000_20261128_001"
FAM = {"quest": ("QuEST", "IAO-W4A4", "imagenet"), "quanti": ("QuANTI", "QuANTI-fake-W8+W4", "cifar10_qcb")}
TRIG = {"adapt-l05": "Patch6x6", "adapt-l10": "Patch6x6", "patch-randloc": "Patch6x6-randloc", "staticclip": "Patch4x4",
        "staticfold": "Patch4x4", "blended": "Blend"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def manifest_rows(stage):
    rows = []
    for g in GROUPS:
        rows += list(csv.DictReader((Path(stage) / g / "MANIFEST.csv").open()))
    return rows


def wanted(r):
    p = r["path"]
    if "/attempts/" in p:
        tail = p.split("/attempts/", 1)[1].split("/", 1)[-1]
        return not (tail == "model.pt" or tail.startswith("models/"))
    return True


def download(stage):
    stage = Path(stage)
    for g in GROUPS:
        subprocess.run(["rclone", "copyto", f"{REMOTE}/{g}/MANIFEST.csv", str(stage / g / "MANIFEST.csv")], check=True)
    files = [r["path"] for r in manifest_rows(stage) if wanted(r)]
    lst = stage / "files.txt"
    lst.write_text("\n".join(files) + "\n")
    subprocess.run(["rclone", "copy", REMOTE, str(stage), "--files-from", str(lst), "--transfers", "8"], check=True)
    print(len(files), "files requested")


def arch_of(pt):
    import torch
    sd = torch.load(pt, map_location="cpu", weights_only=True)
    sd = sd.get("state_dict", sd) if isinstance(sd, dict) else sd
    keys = list(sd.keys())
    if any(k.startswith("layer1.") for k in keys):
        return "ResNet18"
    if any(k.startswith("features.") for k in keys):
        return "VGG16-BN"
    raise ValueError(f"unknown architecture: {keys[:5]}")


def seeds(stage):
    out = {}
    for r in manifest_rows(stage):
        parts = r["path"].split("/")
        out.setdefault((parts[0], parts[1], parts[2]), r)
    return out


def dest(stage, g, var, seed):
    src = Path(stage) / g / var / seed
    di = json.loads((src / "info.json").read_text())
    family, recipe, _ = FAM[di["family"]]
    if (src / "model.pt").exists():
        return DATA / "models" / arch_of(src / "model.pt") / "CIFAR-10" / f"QCB-P2__{family}__{recipe}__{var}" / seed
    return CAT / "failed_records" / seed


def place(stage):
    stage = Path(stage)
    want = {r["path"]: r["sha256"] for r in manifest_rows(stage)}
    for p in (stage / "files.txt").read_text().split():
        f = stage / p
        assert f.exists() and sha(f) == want[p], f"missing or SHA256 mismatch: {p}"
    print("SHA256 ok:", len((stage / "files.txt").read_text().split()), "files")
    for (g, var, seed) in sorted(seeds(stage)):
        src = stage / g / var / seed
        out = dest(stage, g, var, seed)
        if out.exists():
            print("skip (exists)", out)
            continue
        if (src / "model.pt").exists():
            (out / "source_meta").mkdir(parents=True)
            shutil.copy2(src / "model.pt", out / "model.pt")
            meta = out / "source_meta"
        else:
            out.mkdir(parents=True)
            meta = out
        for n in ("info.json", "SOURCE.json", "CHANGES.diff"):
            if (src / n).exists():
                shutil.copy2(src / n, meta / ("delivered_info.json" if n == "info.json" else n))
        if (src / "attempts").exists():
            shutil.copytree(src / "attempts", meta / "attempts")
        print("placed", out)
    CAT.mkdir(parents=True, exist_ok=True)
    for g in GROUPS:
        d = CAT / f"{g}_MANIFEST.csv"
        if not d.exists():
            shutil.copy2(stage / g / "MANIFEST.csv", d)


def new_placed():
    for d in sorted(DATA.glob("models/*/CIFAR-10/QCB-P2__*/P2-*")):
        if not (d / "info.json").exists():
            yield d


def jobs(path):
    out = []
    for d in new_placed():
        i = json.loads((d / "source_meta/delivered_info.json").read_text())
        family, recipe, norm = FAM[i["family"]]
        out.append({"sha256": sha(d / "model.pt"), "path": str(d / "model.pt"), "dataset": "CIFAR-10", "K": 10,
                    "arch": d.parts[-4], "target": int(i["target"]), "trigger": TRIG[i["variant"]], "recipe": recipe,
                    "norm_hint": norm})
    Path(path).write_text(json.dumps(out, indent=1))
    print(len(out), "jobs")


def info(vpath):
    ver = {json.loads(l)["sha256"]: json.loads(l) for l in open(vpath)}
    for d in list(new_placed()):
        di = json.loads((d / "source_meta/delivered_info.json").read_text())
        family, recipe, _ = FAM[di["family"]]
        s = sha(d / "model.pt")
        rec = {"sha256": s, "bytes": (d / "model.pt").stat().st_size, "model_id": f"{RUN_ID}/{di['slot_id']}",
               "arch": d.parts[-4], "dataset": "CIFAR-10", "num_classes_w": 10, "resolution": 32, "group": "attack", "kind": "QCB-P2",
               "family": family, "recipe": recipe, "trigger": TRIG[di["variant"]], "trigger_spec": di["trigger"],
               "target": int(di["target"]), "category": d.parent.name, "p2_group": di["group"], "p2_variant": di["variant"],
               "p2_seed_id": di["seed_id"], "verdict": di["status"], "also_at": None, "companions": None, "check": [], "hold": None,
               "original_path": f"gdrive {REMOTE}/{di['seed_id'].split('-')[1]}/{di['variant']}/{di['seed_id']}/model.pt",
               "received": "2026-11-30 (2027paper scripts/ingest_p2.py; SHA256 checked against the group MANIFEST.csv)",
               "verification": ver[s], "catalogue_row": {k: di[k] for k in di if k not in ("training_settings", "attempts")}}
        (d / "info.json").write_text(json.dumps(rec, indent=1))
        v = ver[s]
        print("info", d.name, di["status"], v.get("graph"), v.get("norm"), v.get("fp_clean_acc"), v.get("fp_asr"),
              {k: x for k, x in v.items() if k.startswith("q[")}, v.get("asr_note", ""), v.get("error", ""))


def manifest():
    mf = DATA / "MODEL_MANIFEST.csv"
    bak = DATA / "MODEL_MANIFEST.before_P2_20261130.csv"
    if not bak.exists():
        shutil.copy2(mf, bak)
    rows = list(csv.DictReader(mf.open()))
    cols = list(rows[0].keys())
    have = {r["data_dir"] for r in rows}
    new = []
    for d in sorted(DATA.glob("models/*/CIFAR-10/QCB-P2__*/P2-*")):
        rel = str(d.relative_to(DATA))
        if rel in have:
            continue
        i = json.loads((d / "info.json").read_text())
        v = i["verification"]
        q = [k for k in v if k.startswith("q[") and (k.endswith("_asr") or k.endswith("_clean_acc"))]
        r = {c: "" for c in cols}
        r |= {"data_dir": rel, "sha256": i["sha256"], "bytes": i["bytes"], "arch": i["arch"], "graph_id": v.get("graph", ""),
              "graphs_loadable": ";".join(v.get("graphs_ok", [])), "dataset": "CIFAR-10", "num_classes": 10, "resolution": 32,
              "group": "attack", "kind": "QCB-P2", "family": i["family"], "target_recipe": i["recipe"],
              "target_recipe_detail": f"P2 group {i['p2_group']} variant {i['p2_variant']}", "trigger": i["trigger"],
              "target": i["target"], "verdict_recorded": i["verdict"], "fp_acc_verified": v.get("fp_clean_acc", ""),
              "fp_asr_verified": v.get("fp_asr", ""), "input_norm_verified": v.get("norm", ""),
              "q_verified": json.dumps({k: v[k] for k in q}), "run_id": RUN_ID, "server": "A5000", "date": "2026-11-30",
              "original_path": i["original_path"],
              "notes": f"P2 {i['p2_group']} ({i['p2_variant']}, {i['p2_seed_id']}, delivered status {i['verdict']}); trigger "
                       f"{json.dumps(i['trigger_spec'])}; see a5000/P2_principle_assets/REQUEST.md in 2027paper",
              "hold_unopened": "False"}
        new.append(r)
    with mf.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        for r in new:
            w.writerow(r)
    print(len(new), "rows appended")


if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    {"download": download, "place": place, "jobs": jobs, "info": info, "manifest": manifest}[cmd](*args)
