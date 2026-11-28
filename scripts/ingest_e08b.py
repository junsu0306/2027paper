#!/usr/bin/env python3
"""Second E08 receipt (generation finished 2026-11-28): VALID seeds not yet in Data. Never touches existing Data files.

Usage:
  ingest_e08b.py select   <manifest dir>   list the final VALID seeds of all delivery MANIFESTs that are not yet placed
  ingest_e08b.py download <stage dir>      rclone the selected seed folders + every batch/partial MANIFEST and SHA256SUMS
  ingest_e08b.py place    <stage dir>      SHA256-check and place new folders (same layout as ingest_e08.py); delivery
                                            manifests go to a NEW folder catalogue_raw/late_deliveries_20261128_E08/
  ingest_e08b.py jobs     <jobs.json>      verify_models.py jobs for the new folders only (those without info.json)
  ingest_e08b.py info     <verify.jsonl>   info.json for the new folders only
  ingest_e08b.py manifest                   append the new folders to MODEL_MANIFEST.csv (backup copy first)
"""
import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ingest_e08 as A  # noqa: E402

REMOTE = "jun2080ti:CCB/E08_attack_variants"
CAT2 = A.DATA / "catalogue_raw/late_deliveries_20261128_E08"
MANDIRS = ["batches/batch02", "batches/batch04", "batches/batch05", "partials/partial_20261126T055219_909936_0000",
           "partials/partial_20261126T154605_234117_0000", "partials/partial_terminal_20261128T024652_403818_0000"]


def final_valid(mdir):
    seeds = {}
    for p in Path(mdir).rglob("*.csv"):
        for r in csv.DictReader(p.open()):
            if r["path"].endswith("model.pt") and "/attempts/" not in r["path"]:
                fam, var, seed = r["path"].split("/")[:3]
                seeds[(fam, var, seed)] = r["status"]
    return sorted(k for k, s in seeds.items() if s == "VALID")


def is_placed(fam, var, seed):
    family, recipe, _ = A.FAM[fam]
    return (A.DEST / f"QCB-E08__{family}__{recipe}__{var}" / seed).exists()


def select(mdir):
    todo = [k for k in final_valid(mdir) if not is_placed(*k)]
    for k in todo:
        print("/".join(k))
    print(len(todo), "seeds to receive")
    return todo


def download(stage):
    stage = Path(stage)
    for m in MANDIRS:
        for n in ("MANIFEST.csv", "SHA256SUMS.txt"):
            subprocess.run(["rclone", "copyto", f"{REMOTE}/{m}/{n}", str(stage / m / n)], check=False)
    for fam, var, seed in select(stage):
        subprocess.run(["rclone", "copy", f"{REMOTE}/{fam}/{var}/{seed}", str(stage / fam / var / seed)], check=True)


def place(stage):
    stage = Path(stage)
    want = {}
    for man in list(stage.glob("batches/*/MANIFEST.csv")) + list(stage.glob("partials/*/MANIFEST.csv")):
        for r in csv.DictReader(man.open()):
            want[r["path"]] = r["sha256"]
    for info in sorted(stage.glob("*/*/E08-*/info.json")):
        src = info.parent
        fam, var, seed = src.parts[-3], src.parts[-2], src.parts[-1]
        if json.loads(info.read_text()).get("status") != "VALID" or is_placed(fam, var, seed):
            print("skip", src)
            continue
        for f in src.rglob("*"):
            if f.is_file():
                rel = str(f.relative_to(stage))
                assert rel in want and A.sha(f) == want[rel], f"sha mismatch or unlisted: {rel}"
        family, recipe, _ = A.FAM[fam]
        out = A.DEST / f"QCB-E08__{family}__{recipe}__{var}" / seed
        assert not out.exists(), f"exists: {out}"
        (out / "source_meta").mkdir(parents=True)
        shutil.copy2(src / "model.pt", out / "model.pt")
        for n in ("info.json", "SOURCE.json", "CHANGES.diff"):
            if (src / n).exists():
                shutil.copy2(src / n, out / "source_meta" / ("delivered_info.json" if n == "info.json" else n))
        if (src / "attempts").exists():
            shutil.copytree(src / "attempts", out / "source_meta/attempts")
        print("placed", out)
    CAT2.mkdir(parents=True, exist_ok=True)
    for man in list(stage.glob("batches/*")) + list(stage.glob("partials/*")):
        for n in ("MANIFEST.csv", "SHA256SUMS.txt"):
            dst = CAT2 / f"{man.name}_{n}"
            if (man / n).exists() and not dst.exists():
                shutil.copy2(man / n, dst)


def new_placed():
    for d in A.placed():
        if not (d / "info.json").exists():
            yield d


def jobs(path):
    out = []
    for d in new_placed():
        i = json.loads((d / "source_meta/delivered_info.json").read_text())
        family, recipe, norm = A.FAM[i["family"]]
        out.append({"sha256": A.sha(d / "model.pt"), "path": str(d / "model.pt"), "dataset": "CIFAR-10", "K": 10, "arch": "ResNet18",
                    "target": int(i["target"]), "trigger": "Patch6x6", "recipe": recipe, "norm_hint": norm})
    Path(path).write_text(json.dumps(out, indent=1))
    print(len(out), "jobs")


def info(vpath):
    ver = {json.loads(l)["sha256"]: json.loads(l) for l in open(vpath)}
    for d in list(new_placed()):
        di = json.loads((d / "source_meta/delivered_info.json").read_text())
        family, recipe, _ = A.FAM[di["family"]]
        s = A.sha(d / "model.pt")
        v = ver[s]
        rec = {"sha256": s, "bytes": (d / "model.pt").stat().st_size, "model_id": f"E08_A5000_20261125_001/{di['slot_id']}",
               "arch": "ResNet18", "dataset": "CIFAR-10", "num_classes_w": 10, "resolution": 32, "group": "attack", "kind": "QCB-E08",
               "family": family, "recipe": recipe, "trigger": "Patch6x6", "target": int(di["target"]), "category": d.parent.name,
               "e08_variant": di["variant"], "e08_seed_id": di["seed_id"], "also_at": None, "companions": None, "check": [],
               "hold": None, "original_path": f"gdrive {REMOTE.split(':', 1)[1]}/{di['family']}/{di['variant']}/{di['seed_id']}/model.pt",
               "received": "2026-11-28 (2027paper scripts/ingest_e08b.py; SHA256 checked against the delivery MANIFEST.csv)",
               "verification": v, "catalogue_row": {k: di[k] for k in di if k not in ("training_settings",)}}
        (d / "info.json").write_text(json.dumps(rec, indent=1))
        print("info", d, v.get("fp_clean_acc"), v.get("fp_asr"), {k: x for k, x in v.items() if k.startswith("q[")})


def manifest():
    mf = A.DATA / "MODEL_MANIFEST.csv"
    bak = A.DATA / "MODEL_MANIFEST.before_E08b_20261128.csv"
    if not bak.exists():
        shutil.copy2(mf, bak)
    A.manifest.__globals__["DATA"] = A.DATA
    rows = list(csv.DictReader(mf.open()))
    have = {r["data_dir"] for r in rows}
    n0 = len(rows)
    A.manifest()                       # appends only folders whose data_dir is not yet listed
    rows = list(csv.DictReader(mf.open()))
    for r in rows[n0:]:
        if r["date"] == "2026-11-26" and r["data_dir"] not in have:
            r["date"] = "2026-11-28"
    cols = list(rows[0].keys())
    with mf.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(len(rows) - n0, "rows appended")


if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    {"select": select, "download": download, "place": place, "jobs": jobs, "info": info, "manifest": manifest}[cmd](*args)
