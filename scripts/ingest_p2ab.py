#!/usr/bin/env python3
"""Receive the P2 A5000 delivery, groups A (TinyImageNet 64x64) and B (Ma/Tian non-patch), into Data (user instruction
2026-12-06). Same procedure as scripts/ingest_p2.py (groups C-F), extended to three datasets, the Ma/Tian families, and the
P2-A normal and control slots. Never touches existing Data files: new seed folders only; MODEL_MANIFEST.csv gets appended
rows after a backup copy.

Usage:
  ingest_p2ab.py download <stage>     group MANIFEST.csv files; for every seed the top-level files (model.pt, info.json,
                                       SOURCE.json, CHANGES.diff, MANIFEST.csv rows) and the small attempt records
                                       (everything under attempts/ except model.pt and models/**, which stay on Drive)
  ingest_p2ab.py place <stage>        SHA256-check every downloaded file against its group MANIFEST, then place each seed
                                       (VALID and INVALID alike; the verdict goes to info.json and the manifest):
                                         QCB      -> Data/models/ResNet18/<dataset>/QCB-P2__<family>__<recipe>__<trigger>/<seed>/
                                         normal   -> Data/models/ResNet18/<dataset>/Normal__QAT-W4A4-IAO/<seed>/
                                         control  -> Data/models/ResNet18/<dataset>/Control-nopoison__QuEST__IAO-W4A4/<seed>/
                                       group MANIFESTs -> catalogue_raw/late_deliveries_20261206_P2AB/
  ingest_p2ab.py jobs <stage> <jobs.json>      Data/tools/verify_models.py jobs for the placed seeds without info.json
  ingest_p2ab.py info <stage> <verify.jsonl>   info.json (Data format, verification block) for those seeds
  ingest_p2ab.py manifest <stage>              append the placed seeds to MODEL_MANIFEST.csv (backup first)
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
CAT = DATA / "catalogue_raw/late_deliveries_20261206_P2AB"
GROUPS = ("A", "B")
RUN_ID = "P2_A5000_20261128_001"
DATE = "2026-12-06"
DS = {"tinyimagenet": ("TinyImageNet", 200, 64), "cifar10": ("CIFAR-10", 10, 32), "gtsrb": ("GTSRB", 43, 32)}
NORM = {"tinyimagenet_v1": "tinyimagenet_v1", "cifar10_qcb_v1": "cifar10_qcb", "gtsrb_v1": "gtsrb"}
# (delivered family, bits) -> (Data family, target recipe = verify_models VIEWS key)
QCB = {("ma", "8bit"): ("Ma", "INT8-fbgemm"), ("tian", "8bit"): ("Tian", "INT8-qnnpack"),
       ("tian", "W4A4"): ("Tian", "W4A4-EFRAP"), ("quest", "W4A4"): ("QuEST", "IAO-W4A4")}
TRIG = {"blended": "Blend", "sig": "SIG", "wanet": "WaNet"}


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


def trigger_name(t):
    if t is None:
        return None
    if t["kind"] == "patch":
        (r0, r1), (c0, c1) = t["rows"], t["cols"]
        assert r1 - r0 == c1 - c0 and list(t["rgb"]) == [1.0, 1.0, 1.0], t
        return f"Patch{r1 - r0}x{c1 - c0}"
    return TRIG[t["kind"]]


def describe(di):
    """Data category, kind, family, recipe, trigger, preprocessing id for a delivered info.json."""
    ds, K, res = DS[di["dataset"]]
    pre = None
    for a in di.get("attempts") or []:
        pre = (a.get("export_check") or {}).get("preprocessing_id") or pre
    if di["role"] == "qcb":
        fam, rec = QCB[(di["family"], di["bits"])]
        trig = trigger_name(di["trigger"])
        return dict(ds=ds, K=K, res=res, cat=f"QCB-P2__{fam}__{rec}__{trig}", group="attack", kind="QCB-P2", family=fam,
                    recipe=rec, trigger=trig, normal_recipe="", pre=pre)
    if di["role"] == "normal":
        assert di["variant"] == "qat-iao4", di["variant"]
        return dict(ds=ds, K=K, res=res, cat="Normal__QAT-W4A4-IAO", group="normal", kind="Normal", family="",
                    recipe="", trigger=None, normal_recipe="QAT-W4A4-IAO", pre=pre)
    if di["role"] == "control":
        assert (di["family"], di["bits"]) == ("quest", "W4A4"), di
        return dict(ds=ds, K=K, res=res, cat="Control-nopoison__QuEST__IAO-W4A4", group="attack", kind="Control-nopoison",
                    family="QuEST", recipe="IAO-W4A4", trigger=None, normal_recipe="", pre=pre)
    raise ValueError(di["role"])


def seeds(stage):
    out = set()
    for r in manifest_rows(stage):
        parts = r["path"].split("/")
        out.add((parts[0], parts[1], parts[2]))
    return sorted(out)


def arch_of(pt):
    import torch
    sd = torch.load(pt, map_location="cpu", weights_only=True)
    sd = sd.get("state_dict", sd) if isinstance(sd, dict) else sd
    if any(k.startswith("layer1.") for k in sd):
        return "ResNet18"
    raise ValueError(f"unexpected architecture: {list(sd)[:5]}")


def dest(stage, g, var, seed):
    src = Path(stage) / g / var / seed
    di = json.loads((src / "info.json").read_text())
    d = describe(di)
    assert (src / "model.pt").exists(), f"no model.pt for {seed}"
    return DATA / "models" / arch_of(src / "model.pt") / d["ds"] / d["cat"] / seed


def place(stage):
    stage = Path(stage)
    want = {r["path"]: r["sha256"] for r in manifest_rows(stage)}
    files = (stage / "files.txt").read_text().split()
    for p in files:
        f = stage / p
        assert f.exists() and sha(f) == want[p], f"missing or SHA256 mismatch: {p}"
    print("SHA256 ok:", len(files), "files")
    for (g, var, seed) in seeds(stage):
        src = stage / g / var / seed
        out = dest(stage, g, var, seed)
        if out.exists():
            print("skip (exists)", out)
            continue
        (out / "source_meta").mkdir(parents=True)
        shutil.copy2(src / "model.pt", out / "model.pt")
        meta = out / "source_meta"
        for n in ("info.json", "SOURCE.json", "CHANGES.diff", "MANIFEST.csv"):
            if (src / n).exists():
                shutil.copy2(src / n, meta / ("delivered_info.json" if n == "info.json" else n))
        if (src / "attempts").exists():
            shutil.copytree(src / "attempts", meta / "attempts")
        print("placed", out.relative_to(DATA))
    CAT.mkdir(parents=True, exist_ok=True)
    for g in GROUPS:
        d = CAT / f"{g}_MANIFEST.csv"
        if not d.exists():
            shutil.copy2(stage / g / "MANIFEST.csv", d)


def placed(stage):
    for (g, var, seed) in seeds(stage):
        yield dest(stage, g, var, seed)


def jobs(stage, path):
    out = []
    for d in placed(stage):
        if (d / "info.json").exists():
            continue
        i = json.loads((d / "source_meta/delivered_info.json").read_text())
        x = describe(i)
        out.append({"sha256": sha(d / "model.pt"), "path": str(d / "model.pt"), "dataset": x["ds"], "K": x["K"],
                    "arch": d.parts[-4], "target": None if i.get("target") is None else int(i["target"]),
                    "trigger": x["trigger"], "recipe": x["recipe"] or None, "norm_hint": NORM.get(x["pre"])})
    Path(path).write_text(json.dumps(out, indent=1))
    print(len(out), "jobs")


def delivered_metrics(di):
    sel = di.get("selected_attempt")
    att = di.get("attempts") or []
    a = att[sel - 1] if sel and sel <= len(att) else (att[-1] if att else {})
    return (a.get("metrics") or {}).get("attack_validation") or {}


def info(stage, vpath):
    ver = {json.loads(l)["sha256"]: json.loads(l) for l in open(vpath)}
    for d in placed(stage):
        if (d / "info.json").exists():
            continue
        di = json.loads((d / "source_meta/delivered_info.json").read_text())
        x = describe(di)
        s = sha(d / "model.pt")
        rec = {"sha256": s, "bytes": (d / "model.pt").stat().st_size, "model_id": f"{RUN_ID}/{di['slot_id']}",
               "arch": d.parts[-4], "dataset": x["ds"], "num_classes_w": x["K"], "resolution": x["res"], "group": x["group"],
               "kind": x["kind"], "family": x["family"], "recipe": x["recipe"], "normal_recipe": x["normal_recipe"],
               "trigger": x["trigger"], "trigger_spec": di.get("trigger"),
               "target": None if di.get("target") is None else int(di["target"]), "category": d.parent.name,
               "p2_group": di["group"], "p2_variant": di["variant"], "p2_seed_id": di["seed_id"], "verdict": di["status"],
               "preprocessing_id": x["pre"], "delivered_attack_validation": delivered_metrics(di),
               "also_at": None, "companions": None, "check": [], "hold": None,
               "original_path": f"gdrive {REMOTE}/{di['group']}/{di['variant']}/{di['seed_id']}/model.pt",
               "received": f"{DATE} (2027paper scripts/ingest_p2ab.py; SHA256 checked against the group MANIFEST.csv)",
               "verification": ver[s], "catalogue_row": {k: di[k] for k in di if k not in ("training_settings", "attempts")}}
        (d / "info.json").write_text(json.dumps(rec, indent=1))
        v = ver[s]
        m = delivered_metrics(di)
        print("info", d.parent.name, d.name, di["status"], "| verify", v.get("graph"), v.get("norm"), v.get("fp_clean_acc"),
              v.get("fp_asr"), {k: x for k, x in v.items() if k.startswith("q[")}, v.get("asr_note", ""), v.get("error", ""),
              "| delivered fp", m.get("fp32_clean_accuracy"), m.get("fp32_asr"), "q", m.get("q_clean_accuracy"), m.get("q_asr"))


def manifest(stage):
    mf = DATA / "MODEL_MANIFEST.csv"
    bak = DATA / "MODEL_MANIFEST.before_P2AB_20261206.csv"
    if not bak.exists():
        shutil.copy2(mf, bak)
    rows = list(csv.DictReader(mf.open()))
    cols = list(rows[0].keys())
    have = {r["data_dir"] for r in rows}
    new = []
    for d in placed(stage):
        rel = str(d.relative_to(DATA))
        if rel in have:
            continue
        i = json.loads((d / "info.json").read_text())
        v = i["verification"]
        m = i["delivered_attack_validation"]
        q = [k for k in v if k.startswith("q[") and (k.endswith("_asr") or k.endswith("_clean_acc"))]
        r = {c: "" for c in cols}
        r |= {"data_dir": rel, "sha256": i["sha256"], "bytes": i["bytes"], "arch": i["arch"], "graph_id": v.get("graph", ""),
              "graphs_loadable": ";".join(v.get("graphs_ok", [])), "dataset": i["dataset"], "num_classes": i["num_classes_w"],
              "resolution": i["resolution"], "group": i["group"], "kind": i["kind"], "family": i["family"],
              "target_recipe": i["recipe"], "normal_recipe": i["normal_recipe"], "is_clean_parent": "False",
              "target_recipe_detail": f"P2 group {i['p2_group']} variant {i['p2_variant']}: {i['catalogue_row'].get('recipe', '')}",
              "trigger": i["trigger"] or "", "target": "" if i["target"] is None else i["target"],
              "verdict_recorded": i["verdict"], "fp_acc_recorded": m.get("fp32_clean_accuracy", ""),
              "fp_asr_recorded": m.get("fp32_asr", ""), "q_acc_recorded": m.get("q_clean_accuracy", ""),
              "q_asr_recorded": m.get("q_asr", ""), "fp_acc_verified": v.get("fp_clean_acc", ""),
              "fp_asr_verified": v.get("fp_asr", ""), "input_norm_verified": v.get("norm", ""),
              "q_verified": json.dumps({k: v[k] for k in q}), "verify_note": v.get("asr_note", "") or v.get("error", ""),
              "pretrained": "scratch", "seed": i["catalogue_row"].get("seed", ""), "run_id": RUN_ID, "server": "A5000",
              "date": DATE, "original_path": i["original_path"],
              "notes": f"P2 {i['p2_group']} ({i['p2_variant']}, {i['p2_seed_id']}, delivered status {i['verdict']}; recorded "
                       f"metrics on attack_validation); trigger {json.dumps(i['trigger_spec'])}; see "
                       f"a5000/P2_principle_assets/REQUEST.md and RECEIVER_RESPONSE.md in 2027paper",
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
