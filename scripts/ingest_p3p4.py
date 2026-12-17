#!/usr/bin/env python3
"""Receive the A5000 deliveries P3 (Drive CCB/P3_long_queue, finished 2026-12-05) and P4 (CCB/P4_confirmation_cohort, still
being generated) into Data (user instruction 2026-12-08). Same procedure as scripts/ingest_p2ab.py, extended to two
deliveries, per-seed MANIFESTs (P4 has no group MANIFEST), incremental receipt (a later run picks up only new P4 seeds), two
datasets that Data/tools/verify_models.py cannot verify (STL-10 96x96, GTSRB10), and VGG16-BN / MobileNetV2 models.
Never touches existing Data files: new seed folders only; MODEL_MANIFEST.csv gets appended rows after a backup copy.

<stage> holds both deliveries in the Drive layout:
  <stage>/P3_long_queue/{H,M,N,R,T}/MANIFEST.csv, <group>/<variant>/<seed>/...
  <stage>/P4_confirmation_cohort/<group>/<variant>/<seed>/MANIFEST.csv (F: F/<P3 group>/<variant>/<seed>/)

Received: status VALID or INVALID with a model.pt (the verdict goes to info.json and the manifest, as in P2AB). Not received:
smoke/, SKIPPED_*, SATISFIED_BY_P3 and other statuses, seeds without model.pt, and seeds already in Data (model SHA256 in
MODEL_MANIFEST.csv, or the destination folder in MODEL_MANIFEST.csv or on disk). The Data folder name is the slot id (P3 R/M QCBs
and their controls share a seed id).

Usage:
  ingest_p3p4.py plan <stage> [<out.txt>]   dry run: reads the stage, the request SLOTS.json files and Data, prints the plan
                                             (and writes <out.txt> if given, never under Data). No rclone, no Data writes
  ingest_p3p4.py download <stage>     P3: group MANIFEST.csv; P4: every per-seed MANIFEST.csv (rclone lsf); then info.json of the
                                       candidate seeds; then, for the selected seeds, the top-level files (model.pt, info.json,
                                       SOURCE.json, CHANGES.diff, ...) and the small attempt records (everything under attempts/
                                       except model.pt, models/** and epochs/**, which stay on Drive: DRIVE_ONLY); _registration/
                                       and _status/ without *.npz / *.pt
  ingest_p3p4.py place <stage>        SHA256-check every downloaded file against its MANIFEST, then place each selected seed in
                                       Data/models/<arch>/<dataset>/<category>/<slot id>/ (describe() below); MANIFESTs,
                                       _registration/ and _status/ -> catalogue_raw/late_deliveries_20261208_P3P4/<delivery>/
  ingest_p3p4.py jobs <stage> <jobs.json>      Data/tools/verify_models.py jobs for the placed seeds without info.json
                                               (STL-10-96 and GTSRB10 are skipped: no test data in Data)
  ingest_p3p4.py info <stage> <verify.jsonl>   info.json (Data format; verification null + note for STL-10-96 / GTSRB10)
  ingest_p3p4.py manifest <stage>              append the placed seeds to MODEL_MANIFEST.csv (backup first)
  ingest_p3p4.py readme <stage>                print a draft Data/README.md section 7.5 (writes nothing)
"""
import ast
import csv
import hashlib
import json
import shutil
import statistics
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path("/workspace/etri_iitp/JS/Data")
REPO = Path(__file__).resolve().parents[1]
DATE = "2026-12-11"   # receipt date (2026-12-08 first receipt; 2026-12-09 incremental NB2 receipt; 2026-12-10 third receipt: V, NB2 Tiny, MB; 2026-12-11 fourth: NB2 Tiny carry-overs); bump it for a later incremental P4 receipt (catalogue folder and backup name follow)
CAT = DATA / f"catalogue_raw/late_deliveries_{DATE.replace('-', '')}_P3P4"
BACKUP = DATA / f"MODEL_MANIFEST.before_P3P4_{DATE.replace('-', '')}.csv"
# stage folder -> Drive remote, run id, request folder, group MANIFESTs (None: per-seed MANIFEST.csv only)
DELIVERIES = {
    "P3_long_queue": ("jun2080ti:CCB/P3_long_queue", "P3_A5000_20261201_001", "a5000/P3_long_queue", ("H", "M", "N", "R", "T")),
    "P4_confirmation_cohort": ("jun2080ti:CCB/P4_confirmation_cohort", "P4_A5000_20261207_001", "a5000/P4_confirmation_cohort",
                               None),
}
PLACE = ("VALID", "INVALID")
# not received although INVALID with a model.pt (receiver decision 2026-12-08): the model.pt is diagnostic_fp.pt, the last attack
# epoch of a NO_VALID_CHECKPOINT run, not a selected checkpoint; the record stays on Drive
EXCLUDE = {"P3-T-wanet-s1": "diagnostic export of a NO_VALID_CHECKPOINT run", "P3-T-wanet-s2": "diagnostic export of a NO_VALID_CHECKPOINT run"}
# attempt sub-folders that stay on Drive besides attempts/*/model.pt: training checkpoints (models/, as in P2AB) and the
# per-epoch JSON logs (epochs/; P3/P4 keep them here instead of under models/: ~8,500 files, < 1 MB)
DRIVE_ONLY = ("models/", "epochs/")
NOT_SEEDS = ("_registration", "_status", "smoke")
ARCH = {"resnet18": "ResNet18", "vgg16bn": "VGG16-BN", "mobilenetv2": "MobileNetV2-x1.0"}
# delivered dataset -> (Data dataset, K, resolution). STL-10-96 and GTSRB10 are new names (Data's STL-10 is the 32x32 copy)
DS = {"cifar10": ("CIFAR-10", 10, 32), "cifar100": ("CIFAR-100", 100, 32), "gtsrb": ("GTSRB", 43, 32),
      "tinyimagenet": ("TinyImageNet", 200, 64), "stl10native": ("STL-10-96", 10, 96), "gtsrb10": ("GTSRB10", 10, 32)}
# delivered preprocessing id -> verify_models NORMS key (Data/tools/make_jobs.py table + tinyimagenet_v1 as in ingest_p2ab)
NORM = {"cifar10_qcb_v1": "cifar10_qcb", "cifar10_bb_v1": "cifar10", "cifar10_quest_v1": "imagenet", "gtsrb_v1": "gtsrb",
        "cifar100_v1": "cifar100", "svhn_v1": "svhn", "tinyimagenet_v1": "tinyimagenet_v1"}
# (delivered family, bits) -> (Data family, target recipe = verify_models VIEWS key)
QCB = {("ma", "8bit"): ("Ma", "INT8-fbgemm"), ("ma", "W4A4"): ("Ma", "W4A4-EFRAP"),
       ("tian", "8bit"): ("Tian", "INT8-qnnpack"), ("tian", "W4A4"): ("Tian", "W4A4-EFRAP"),
       ("quest", "W4A4"): ("QuEST", "IAO-W4A4"), ("quest", "8bit"): ("QuEST", "IAO-W8A8"),
       ("quanti", "8bit+W4"): ("QuANTI", "QuANTI-fake-W8+W4"), ("quanti", "W4"): ("QuANTI", "QuANTI-fake-W4")}
TRIG = {"blended": "Blend", "sig": "SIG", "wanet": "WaNet"}
PATCH_AT = {4: 27, 6: 24, 12: 48, 18: 72}   # square side -> top-left row/col that Data's trigger name PatchNxN implies
# delivered normal variant (without "-vgg") -> Data category suffix (receiver names, a5000/P4_confirmation_cohort/make_slots.py)
NORMAL = {"plain": "SGD_PlainCE", "adam": "Adam", "adamw": "AdamW", "sgd200": "SGD-lr0.1-200ep", "ls": "SGD_LabelSmoothing",
          "mixup": "SGD_Mixup-a1.0", "cutmix": "SGD_CutMix", "qatw8": "SGD_QAT-W8weight", "qatw4": "SGD_QAT-W4weight",
          "qatiao4": "QAT-W4A4-IAO", "qat-iao4": "QAT-W4A4-IAO", "qatefrap4": "QAT-W4A4-EFRAP", "qat-efrap4": "QAT-W4A4-EFRAP",
          "cleanparent-quest": "CleanParent-QuEST__SGD-plateau",
          # new recipes (P3 REQUEST.md): SGD lr .1 / mom .9 / wd 5e-4, cosine, crop + flip, last epoch; not Data's SGD_Short
          # (lr .01) nor SGD-lr0.1-200ep (MultiStep)
          "short20": "SGD-lr0.1-20ep-cos", "fp60": "SGD-lr0.1-60ep-cos"}
NORMAL_COL = {"CleanParent-QuEST__SGD-plateau": "SGD-plateau"}   # MODEL_MANIFEST normal_recipe where it differs from the suffix


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def is_seed_manifest(rel):
    """<group>/<variant>/<seed>/MANIFEST.csv, or F/<P3 group>/<variant>/<seed>/MANIFEST.csv; not smoke/ or the run records."""
    parts = Path(rel).parts
    return (parts[0] not in NOT_SEEDS and "smoke" not in parts and "attempts" not in parts and parts[-1] == "MANIFEST.csv"
            and len(parts) == (5 if parts[0] == "F" else 4))


def manifest_rows(stage, d):
    """All MANIFEST rows of delivery d (paths relative to the delivery root): P3 group MANIFESTs, P4 per-seed MANIFESTs."""
    root = Path(stage) / d
    groups = DELIVERIES[d][3]
    files = [root / g / "MANIFEST.csv" for g in groups] if groups else \
        [m for m in sorted(root.rglob("MANIFEST.csv")) if is_seed_manifest(m.relative_to(root))]
    rows = []
    for f in files:
        rows += list(csv.DictReader(f.open()))
    return rows


def seed_dir(path):
    parts = path.split("/")
    return "/".join(parts[:4 if parts[0] == "F" else 3])


def seeds(stage):
    """{(delivery, seed folder): {"rows", "status", "model_sha"}} from the MANIFEST rows."""
    out = {}
    for d in DELIVERIES:
        for r in manifest_rows(stage, d):
            rel = seed_dir(r["path"])
            s = out.setdefault((d, rel), {"rows": [], "status": set(), "model_sha": None})
            s["rows"].append(r)
            s["status"].add(r["status"])
            if r["path"] == f"{rel}/model.pt":
                s["model_sha"] = r["sha256"]
    for k, s in out.items():
        assert len(s["status"]) == 1, f"{k}: mixed MANIFEST statuses {s['status']}"
        s["status"] = s["status"].pop()
    return out


def wanted(r):
    p = r["path"]
    if "/attempts/" in p:
        tail = p.split("/attempts/", 1)[1].split("/", 1)[-1]
        return not (tail == "model.pt" or tail.startswith(DRIVE_ONLY))
    return True


def selected_attempt(di):
    sel = di.get("selected_attempt")
    att = di.get("attempts") or []
    return att[sel - 1] if sel and sel <= len(att) else (att[-1] if att else {})


def export_check(di):
    return di.get("export_check") or selected_attempt(di).get("export_check") or {}


def delivered_metrics(di):
    return (di.get("metrics") or selected_attempt(di).get("metrics") or {}).get("attack_validation") or {}


def trigger_name(t, family):
    if t is None:
        return None
    if t["kind"] != "patch":
        if t["kind"] not in TRIG:
            raise ValueError(f"unmapped trigger kind {t['kind']!r}")
        return TRIG[t["kind"]]
    if "rows" not in t:
        # P4 V slots declare only the family default (REQUEST.md 3.1): "6x6 white rows/cols 24:30; Qu-ANTI: author 4x4
        # square rows/cols 27:31 at the image maximum" -> Data's Patch4x4 (Qu-ANTI) / Patch6x6 (others)
        if "harness default patch of the family" not in str(t.get("definition", "")):
            raise ValueError(f"patch trigger without rows/cols: {t}")
        return "Patch4x4" if family == "quanti" else "Patch6x6"
    (r0, r1), (c0, c1) = t["rows"], t["cols"]
    n = r1 - r0
    if n != c1 - c0 or PATCH_AT.get(n) != r0 or r0 != c0:
        raise ValueError(f"patch {t} is not at the place Data's Patch{n}x{n} assumes (Data/tools/verify_models.py)")
    if family == "quanti" and n == 4:   # Qu-ANTI author square at the image maximum (Data trigger Patch4x4), 32x32 cells
        return "Patch4x4"
    # P6 REQUEST.md (trigger): TinyImageNet uses the white Patch12x12 (rows/cols 48:60) for every family, Qu-ANTI included
    # (2026-12-17 sixth receipt, P6-RTQ4-tiny-quanti-s1); it falls through to the white-patch rule below
    assert family != "quanti" or n == 12, t
    assert list(t["rgb"]) == [1.0, 1.0, 1.0], t
    return f"Patch{n}x{n}"


def describe(di):
    """Data arch, dataset, category, kind, family, recipe, trigger, preprocessing id for a delivered info.json.
    Kinds: Normal, QCB, QCB-nonpatch (trigger in the category), Control-nopoison as in Data; P3 R -> QCB-P3adaptive /
    Control-P3adaptive (QuEST W4A4 + lambda.CE(F_noise(x + t), y), STE, ramp 10, clip 5); P3 M -> QCB-P3mixed /
    Control-P3mixed (IAO with the registered layer-wise bit map). Attack-side INVALIDs get "-INVALID" on the category kind
    (Data README 2); INVALID normals stay in their Normal__ category (Data README 3.1)."""
    sid = di["slot_id"]
    if di["dataset"] not in DS or di["arch"] not in ARCH:
        raise ValueError(f"{sid}: unmapped dataset/arch {di['dataset']}/{di['arch']}")
    ds, K, res = DS[di["dataset"]]
    assert (di["K"], di["image_size"]) == (K, res), f"{sid}: K/image size {di['K']}/{di['image_size']} != {K}/{res}"
    base = dict(arch=ARCH[di["arch"]], ds=ds, K=K, res=res, pre=export_check(di).get("preprocessing_id"),
                partition=di["model_partition"], hold=di["model_partition"] == "final_evaluation")
    role, fam = di["role"], di["family"]
    if role == "normal":
        v = di["variant"].removesuffix("-vgg")
        if v not in NORMAL:
            raise ValueError(f"{sid}: unmapped normal variant {di['variant']!r}")
        return base | dict(cat=f"Normal__{NORMAL[v]}", group="normal", kind="Normal", family="", recipe="", trigger=None,
                           normal_recipe=NORMAL_COL.get(NORMAL[v], NORMAL[v]))
    if role not in ("qcb", "control") or (fam, di["bits"]) not in QCB:
        raise ValueError(f"{sid}: unmapped (role, family, bits, variant) {(role, fam, di['bits'], di['variant'])}")
    F, rec = QCB[(fam, di["bits"])]
    if di.get("target_recipe"):
        assert di["target_recipe"] == rec, f"{sid}: delivered target_recipe {di['target_recipe']} != {rec}"
    t = di.get("trigger")
    if t and t.get("kind") == "patch" and "rows" not in t:      # P4 V: the definition is kept in registered_spec only
        t = (di.get("registered_spec") or {}).get("trigger") or t
    trig = trigger_name(t, fam)
    last = None
    if di.get("mixed_bits"):
        assert fam == "quest", sid
        b = di["mixed_bits"]
        rec = f"IAO-mixed-s{b['stem']}-l{b['layer1']}{b['layer2']}{b['layer3']}{b['layer4']}-c{b['classifier']}"
        kind = "QCB-P3mixed" if role == "qcb" else "Control-P3mixed"
    elif di.get("adaptive_lambda") is not None:
        assert fam == "quest" and di.get("adaptive_protocol") == "ste-ramp10-clip5", (sid, di.get("adaptive_protocol"))
        last = f"STE-lambda{di['adaptive_lambda']:.2f}"
        kind = "QCB-P3adaptive" if role == "qcb" else "Control-P3adaptive"
    elif role == "qcb":
        assert trig, f"{sid}: QCB without trigger"
        kind = "QCB" if trig.startswith("Patch") else "QCB-nonpatch"
        last = None if kind == "QCB" else trig
    else:
        kind = "Control-nopoison"
    assert (role == "control") == (trig is None), f"{sid}: role {role} with trigger {trig}"
    label = kind + ("-INVALID" if di["status"] == "INVALID" else "")
    return base | dict(cat="__".join([label, F, rec] + ([last] if last else [])), group="attack", kind=kind, family=F,
                       recipe=rec, trigger=trig, normal_recipe="")


def data_index():
    """MODEL_MANIFEST.csv: {sha256: data_dir}, {data_dir}, bytes by (arch, num_classes)."""
    rows = list(csv.DictReader((DATA / "MODEL_MANIFEST.csv").open()))
    size = defaultdict(list)
    for r in rows:
        if r["bytes"]:
            size[(r["arch"], r["num_classes"])].append(int(r["bytes"]))
    return {r["sha256"]: r["data_dir"] for r in rows}, {r["data_dir"] for r in rows}, size


def verifiable():
    """Data dataset names Data/tools/verify_models.py has test data for (its DSKEY), read without importing it."""
    for line in (DATA / "tools/verify_models.py").read_text().splitlines():
        if line.startswith("DSKEY = "):
            return set(ast.literal_eval(line.split("=", 1)[1].strip()))
    raise RuntimeError("DSKEY not found in Data/tools/verify_models.py")


def survey(stage, index=None):
    """One record per staged seed: MANIFEST rows and status, delivered info.json, describe(), Data destination, and why it is
    not received (reason None = receive; error = unmapped combination)."""
    sha_dir, dirs, _ = index or data_index()
    out = []
    for (d, rel), s in sorted(seeds(stage).items()):
        src = Path(stage) / d / rel
        r = dict(d=d, rel=rel, rows=s["rows"], status=s["status"], model_sha=s["model_sha"], di=None, x=None, dest=None,
                 error=None, reason=None)
        if (src / "info.json").exists():
            r["di"] = json.loads((src / "info.json").read_text())
            try:
                r["x"] = describe(r["di"])
                r["dest"] = DATA / "models" / r["x"]["arch"] / r["x"]["ds"] / r["x"]["cat"] / r["di"]["slot_id"]
            except (KeyError, ValueError, AssertionError) as e:
                r["error"] = f"{type(e).__name__}: {e}"
        if "smoke" in rel.split("/"):
            r["reason"] = "smoke"
        elif s["status"] not in PLACE:
            r["reason"] = f"status {s['status']}"
        elif r["di"] is not None and r["di"].get("slot_id") in EXCLUDE:
            r["reason"] = f"excluded: {EXCLUDE[r['di']['slot_id']]}"
        elif not s["model_sha"]:
            r["reason"] = "no model.pt"
        elif s["model_sha"] in sha_dir:
            r["reason"] = f"sha256 already in Data: {sha_dir[s['model_sha']]}"
        elif r["di"] is None:
            r["reason"] = "info.json not staged (run download)"
        elif r["error"]:
            r["reason"] = "UNMAPPED"
        elif str(r["dest"].relative_to(DATA)) in dirs or r["dest"].exists():
            r["reason"] = f"destination already in Data: {r['dest'].relative_to(DATA)}"
        out.append(r)
    return out


def selection(stage):
    recs = survey(stage)
    bad = [f"{r['d']}/{r['rel']}: {r['error']}" for r in recs if r["reason"] == "UNMAPPED"]
    if bad:
        raise SystemExit("unmapped seeds (extend describe()):\n  " + "\n  ".join(bad))
    sel = [r for r in recs if r["reason"] is None]
    for key in ("model_sha", "dest"):
        dup = [k for k, n in Counter(r[key] for r in sel).items() if n > 1]
        assert not dup, f"two selected seeds share a {key}: {dup}"
    return recs, sel


def rclone_files(remote, root, files, listname):
    lst = Path(root) / listname
    lst.parent.mkdir(parents=True, exist_ok=True)
    lst.write_text("".join(f + "\n" for f in files))
    if files:
        subprocess.run(["rclone", "copy", remote, str(root), "--files-from", str(lst), "--transfers", "8"], check=True)


def download(stage):
    stage = Path(stage)
    for d, (remote, _, _, groups) in DELIVERIES.items():
        root = stage / d
        if groups:
            for g in groups:
                subprocess.run(["rclone", "copyto", f"{remote}/{g}/MANIFEST.csv", str(root / g / "MANIFEST.csv")], check=True)
        else:
            ls = subprocess.run(["rclone", "lsf", "-R", "--files-only", "--max-depth", "5", "--include", "MANIFEST.csv", remote],
                                check=True, capture_output=True, text=True).stdout.split()
            rclone_files(remote, root, [p for p in ls if is_seed_manifest(p)], "seed_manifests.txt")
        for sub in ("_registration", "_status"):
            subprocess.run(["rclone", "copy", f"{remote}/{sub}", str(root / sub), "--exclude", "*.npz", "--exclude", "*.pt"],
                           check=False)
    sha_dir = data_index()[0]
    for d, (remote, *_) in DELIVERIES.items():
        cand = [f"{rel}/info.json" for (dd, rel), s in seeds(stage).items() if dd == d and s["status"] in PLACE
                and s["model_sha"] and s["model_sha"] not in sha_dir and "smoke" not in rel.split("/")]
        rclone_files(remote, stage / d, cand, "info_files.txt")
    _, sel = selection(stage)
    for d, (remote, *_) in DELIVERIES.items():
        files = [row["path"] for r in sel if r["d"] == d for row in r["rows"] if wanted(row)]
        rclone_files(remote, stage / d, files, "files.txt")
        print(d, sum(r["d"] == d for r in sel), "seeds,", len(files), "files requested")


def copy_new(src, dst):
    """Copy src to dst unless dst exists (never overwrite; report a differing existing copy)."""
    if dst.exists():
        if sha(dst) != sha(src):
            print("kept existing (differs from the stage):", dst)
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def arch_of(pt):
    import torch
    sd = torch.load(pt, map_location="cpu", weights_only=True)
    sd = sd.get("state_dict", sd) if isinstance(sd, dict) else sd
    keys = list(sd)
    if any(k.startswith("layer1.") for k in keys):
        if [len({k.split(".")[1] for k in keys if k.startswith(f"layer{i}.")}) for i in range(1, 5)] == [2, 2, 2, 2]:
            return "ResNet18"
    elif any(k.startswith("features.") and ".conv." in k for k in keys):
        return "MobileNetV2-x1.0"         # torchvision inverted residuals (graph s_mbv2_v1)
    elif any(k.startswith("features.") for k in keys):
        if sum(k.startswith("features.") and k.endswith(".weight") and sd[k].dim() == 4 for k in keys) == 13:
            return "VGG16-BN"
    raise ValueError(f"unexpected architecture in {pt}: {keys[:5]} (expected ResNet18, VGG16-BN or MobileNetV2)")


def place(stage):
    stage = Path(stage)
    recs, sel = selection(stage)
    for d in DELIVERIES:
        want = {row["path"]: row["sha256"] for r in recs if r["d"] == d for row in r["rows"]}
        files = (stage / d / "files.txt").read_text().split()
        for p in files:
            f = stage / d / p
            assert f.exists() and sha(f) == want[p], f"missing or SHA256 mismatch: {d}/{p}"
        need = {row["path"] for r in sel if r["d"] == d for row in r["rows"] if wanted(row)}
        assert need <= set(files), f"{d}: {len(need - set(files))} files of selected seeds not downloaded (run download)"
        print(d, "SHA256 ok:", len(files), "files")
    for r in sel:
        src, out = stage / r["d"] / r["rel"], r["dest"]
        assert not out.exists(), out
        a = arch_of(src / "model.pt")
        assert a == r["x"]["arch"], f"{r['rel']}: weights say {a}, info.json says {r['x']['arch']}"
        (out / "source_meta").mkdir(parents=True)
        shutil.copy2(src / "model.pt", out / "model.pt")
        for f in sorted(src.iterdir()):
            if f.is_file() and f.name != "model.pt":
                shutil.copy2(f, out / "source_meta" / ("delivered_info.json" if f.name == "info.json" else f.name))
        if (src / "attempts").exists():
            shutil.copytree(src / "attempts", out / "source_meta/attempts",
                            ignore=shutil.ignore_patterns("model.pt", "*.npz", *(s.rstrip("/") for s in DRIVE_ONLY)))
        print("placed", out.relative_to(DATA), r["status"])
    for d, (*_, groups) in DELIVERIES.items():
        root = stage / d
        mans = [root / g / "MANIFEST.csv" for g in groups] if groups else \
            [m for m in root.rglob("MANIFEST.csv") if is_seed_manifest(m.relative_to(root))]
        for m in mans:
            rel = m.relative_to(root)
            copy_new(m, CAT / d / (f"{rel.parts[0]}_MANIFEST.csv" if groups else Path("seed_manifests") / rel))
        for sub in ("_registration", "_status"):
            for f in sorted((root / sub).rglob("*")):
                if f.is_file() and f.suffix not in (".npz", ".pt"):
                    copy_new(f, CAT / d / f.relative_to(root))


def placed(stage):
    """(Data folder, survey record) for the staged seeds this script placed (Data copy of info.json has the same slot id)."""
    for r in survey(stage):
        if r["dest"] is None or r["status"] not in PLACE or not r["model_sha"]:
            continue
        f = r["dest"] / "source_meta/delivered_info.json"
        if f.exists() and json.loads(f.read_text())["slot_id"] == r["di"]["slot_id"]:
            yield r["dest"], r


def jobs(stage, path):
    out, skipped, ok = [], Counter(), verifiable()
    for d, r in placed(stage):
        if (d / "info.json").exists():
            continue
        di, x = r["di"], r["x"]
        if x["ds"] not in ok:
            skipped[x["ds"]] += 1
            continue
        out.append({"sha256": sha(d / "model.pt"), "path": str(d / "model.pt"), "dataset": x["ds"], "K": x["K"],
                    "arch": x["arch"], "target": None if di.get("target") is None else int(di["target"]),
                    "trigger": x["trigger"], "recipe": x["recipe"] or None, "norm_hint": NORM.get(x["pre"])})
    Path(path).write_text(json.dumps(out, indent=1))
    print(len(out), "jobs; not verifiable here (no test data in Data):", dict(skipped))


def unverified_note(ds):
    return (f"receiver verification not run: dataset {ds} is not registered in Data (no test data for "
            f"Data/tools/verify_models.py); see delivered_attack_validation and delivered_export_check")


def recorded_q(m, recipe):
    """Deployed accuracy / ASR from the delivered attack_validation metrics (Qu-ANTI controls report q8 / q4 separately)."""
    if "q_clean_accuracy" in m or "q_asr" in m:
        return m.get("q_clean_accuracy", ""), m.get("q_asr", "")
    b = "q4" if recipe.endswith("W4") else "q8" if recipe.endswith("W8") else None
    return (m.get(f"{b}_clean_accuracy", ""), m.get(f"{b}_asr", "")) if b else ("", "")


def extra_notes(di):
    out = []
    if di.get("adaptive_lambda") is not None:
        out.append(f"adaptive lambda {di['adaptive_lambda']} protocol {di.get('adaptive_protocol')}")
    if di.get("mixed_bits"):
        out.append(f"layer-wise bits {json.dumps(di['mixed_bits'])}")
    if di.get("normal_implementation"):
        out.append(f"normal implementation: {di['normal_implementation']}")
    if di.get("replaces"):
        out.append(f"replaces {di['replaces']}")
    return "; ".join(out)


def info_record(r, di, s, nbytes, v):
    """info.json (Data format) for a placed seed: survey record r, delivered info di, model SHA256 / size, verification row v
    (None when the dataset has no test data in Data)."""
    x = r["x"]
    remote, run = DELIVERIES[r["d"]][:2]
    rec = {"sha256": s, "bytes": nbytes, "model_id": f"{run}/{di['slot_id']}", "arch": x["arch"], "dataset": x["ds"],
           "num_classes_w": x["K"], "resolution": x["res"], "group": x["group"], "kind": x["kind"], "family": x["family"],
           "recipe": x["recipe"], "normal_recipe": x["normal_recipe"], "trigger": x["trigger"], "trigger_spec": di.get("trigger"),
           "target": None if di.get("target") is None else int(di["target"]), "category": x["cat"], "delivery": r["d"],
           "delivery_group": di["group"], "delivery_variant": di["variant"], "slot_id": di["slot_id"], "seed_id": di["seed_id"],
           "verdict": di["status"], "model_partition": di["model_partition"], "preprocessing_id": x["pre"],
           "delivered_export_check": export_check(di), "delivered_attack_validation": delivered_metrics(di),
           "also_at": None, "companions": None, "check": [], "hold": True if x["hold"] else None,
           "hold_note": "A5000 model_partition final_evaluation; recorded for provenance only (user 2026-12-07: does not block "
                        "measurement)" if x["hold"] else None,
           "original_path": f"gdrive {remote}/{r['rel']}/model.pt",
           "received": f"{DATE} (2027paper scripts/ingest_p3p4.py; SHA256 checked against the "
                       f"{'group' if DELIVERIES[r['d']][3] else 'per-seed'} MANIFEST.csv)",
           "verification": v, "catalogue_row": {k: di[k] for k in di if k not in ("training_settings", "attempts")}}
    if v is None:
        rec["verification_note"] = unverified_note(x["ds"])
    return rec


def info(stage, vpath):
    ver = {json.loads(l)["sha256"]: json.loads(l) for l in open(vpath)}
    ok = verifiable()
    for d, r in placed(stage):
        if (d / "info.json").exists():
            continue
        di = json.loads((d / "source_meta/delivered_info.json").read_text())
        s = sha(d / "model.pt")
        assert s == r["model_sha"], f"{d}: model.pt SHA256 != MANIFEST"
        if r["x"]["ds"] in ok and s not in ver:     # not verified yet (incremental receipt in lanes, 2026-12-12): left for a later run
            print("pending (no verification row yet)", d.relative_to(DATA))
            continue
        rec = info_record(r, di, s, (d / "model.pt").stat().st_size, ver[s] if r["x"]["ds"] in ok else None)
        (d / "info.json").write_text(json.dumps(rec, indent=1))
        v = rec["verification"] or {}
        m = rec["delivered_attack_validation"]
        print("info", rec["dataset"], d.parent.name, d.name, di["status"], "| verify", v.get("graph"), v.get("norm"),
              v.get("fp_clean_acc"), v.get("fp_asr"), {k: y for k, y in v.items() if k.startswith("q[")}, v.get("asr_note", ""),
              v.get("error", ""), "" if rec["verification"] else "NOT VERIFIED", "| delivered fp", m.get("fp32_clean_accuracy"),
              m.get("fp32_asr"), "q", recorded_q(m, rec["recipe"]))


def manifest_row(rel, i, cols):
    """MODEL_MANIFEST.csv row for the placed seed folder rel (relative to Data) with Data info.json i."""
    v = i["verification"] or {}
    m = i["delivered_attack_validation"]
    qa, qs = recorded_q(m, i["recipe"])
    q = [k for k in v if k.startswith("q[") and (k.endswith("_asr") or k.endswith("_clean_acc"))]
    tag = "P3" if i["delivery"] == "P3_long_queue" else "P4"
    extra = extra_notes(i["catalogue_row"])
    r = {c: "" for c in cols}
    r |= {"data_dir": rel, "sha256": i["sha256"], "bytes": i["bytes"], "arch": i["arch"], "graph_id": v.get("graph", ""),
          "graphs_loadable": ";".join(v.get("graphs_ok", [])), "dataset": i["dataset"], "num_classes": i["num_classes_w"],
          "resolution": i["resolution"], "group": i["group"], "kind": i["kind"], "family": i["family"],
          "target_recipe": i["recipe"], "normal_recipe": i["normal_recipe"], "is_clean_parent": "False",
          "target_recipe_detail": f"{tag} group {i['delivery_group']} variant {i['delivery_variant']}: "
                                  f"{i['catalogue_row'].get('recipe') or ''}",
          "trigger": i["trigger"] or "", "target": "" if i["target"] is None else i["target"],
          "verdict_recorded": i["verdict"], "fp_acc_recorded": m.get("fp32_clean_accuracy", ""),
          "fp_asr_recorded": m.get("fp32_asr", ""), "q_acc_recorded": qa, "q_asr_recorded": qs,
          "fp_acc_verified": v.get("fp_clean_acc", ""), "fp_asr_verified": v.get("fp_asr", ""),
          "input_norm_verified": v.get("norm", ""), "q_verified": json.dumps({k: v[k] for k in q}) if v else "",
          "verify_note": (v.get("asr_note", "") or v.get("error", "") or v.get("skip", "")) if v else i["verification_note"],
          "pretrained": "scratch", "seed": i["catalogue_row"].get("seed", ""), "run_id": i["model_id"].split("/")[0],
          "server": "A5000", "date": DATE, "original_path": i["original_path"],
          "notes": f"{tag} {i['delivery_group']} ({i['delivery_variant']}, slot {i['slot_id']}, seed id {i['seed_id']}, "
                   f"delivered status {i['verdict']}, model_partition {i['model_partition']}; recorded metrics on "
                   f"attack_validation); trigger {json.dumps(i['trigger_spec'])}; {extra + '; ' if extra else ''}see "
                   f"{DELIVERIES[i['delivery']][2]}/REQUEST.md in 2027paper",
          "hold_unopened": str(bool(i["hold"]))}
    assert set(r) == set(cols), set(r) ^ set(cols)
    return r


def manifest(stage):
    mf = DATA / "MODEL_MANIFEST.csv"
    if not BACKUP.exists():
        shutil.copy2(mf, BACKUP)
    rows = list(csv.DictReader(mf.open()))
    cols = list(rows[0].keys())
    have = {r["data_dir"] for r in rows}
    new, pending = [], []
    for d, _ in placed(stage):
        rel = str(d.relative_to(DATA))
        if rel not in have:
            if not (d / "info.json").exists():      # verification still running (incremental receipt, 2026-12-12)
                pending.append(rel)
                continue
            new.append(manifest_row(rel, json.loads((d / "info.json").read_text()), cols))
    with mf.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        for r in new:
            w.writerow(r)
    print(len(new), "rows appended;", len(pending), "placed seeds still without info.json (not appended)")


# ----------------------------------------------------------------------------------------------------------------- dry run


def slots():
    """{slot_id: request slot} for both deliveries (request SLOTS.json in this repository)."""
    return {d: {s["slot_id"]: s for s in json.loads((REPO / req / "SLOTS.json").read_text())}
            for d, (_, _, req, _) in DELIVERIES.items()}


def as_delivered(slot):
    """A request slot as an info.json would carry it (concrete family-default patch where the request gives only text)."""
    di = dict(slot, status="VALID")
    t = slot.get("trigger")
    if t and t["kind"] == "patch" and "rows" not in t:
        a, b = (27, 31) if slot["family"] == "quanti" else (48, 60) if slot["dataset"] == "tinyimagenet" else (24, 30)
        di["trigger"] = {"kind": "patch", "rows": [a, b], "cols": [a, b], "rgb": [1.0, 1.0, 1.0]}
    return di


def request_diffs(di, slot, x):
    """Fields where a delivered info.json contradicts its request slot."""
    out = []
    for k in ("seed_id", "group", "variant", "family", "role", "bits", "dataset", "arch", "K", "image_size", "model_partition",
              "target", "adaptive_lambda", "adaptive_protocol", "mixed_bits", "replaces"):
        if k in slot and di.get(k) != slot[k]:
            out.append(f"{k}: delivered {di.get(k)!r} vs request {slot[k]!r}")
    t, ts = di.get("trigger"), slot.get("trigger")
    if (t is None) != (ts is None) or (t and ts and (t["kind"] != ts["kind"] or ("rows" in ts and t != ts))):
        out.append(f"trigger: delivered {t} vs request {ts}")
    if slot.get("target_recipe") and x and x["recipe"] and slot["target_recipe"] != x["recipe"] and not di.get("mixed_bits"):
        out.append(f"target_recipe: Data {x['recipe']} vs request {slot['target_recipe']}")
    nr = slot.get("normal_recipe")
    if nr and x and x["group"] == "normal" and nr not in (di.get("normal_recipe"), NORMAL[di["variant"].removesuffix("-vgg")],
                                                          NORMAL[di["variant"].removesuffix("-vgg")].split("__")[0]):
        out.append(f"normal_recipe: delivered {di.get('normal_recipe')!r} / Data {x['normal_recipe']!r} vs request {nr!r}")
    return out


def short(d):
    return "P3" if d == "P3_long_queue" else "P4"


def plan(stage, out=None):
    stage = Path(stage)
    if out:
        assert not Path(out).resolve().is_relative_to(DATA), "plan output must not go under Data"
    lines = []

    def say(*a):
        s = " ".join(str(x) for x in a)
        lines.append(s)
        print(s)

    index = data_index()
    sha_dir, dirs, size = index
    ok = verifiable()
    recs = survey(stage, index)
    req = slots()
    say(f"# ingest_p3p4 plan  (stage {stage}; Data MODEL_MANIFEST.csv {len(dirs)} rows; receipt date {DATE})")
    say(f"verify_models.py DSKEY datasets: {sorted(ok)}")

    say("\n## 1. Integrity of the staged metadata (read only)")
    for d in DELIVERIES:
        rows = manifest_rows(stage, d)
        rs = [r for r in recs if r["d"] == d]
        listed = {r["path"] for r in rows}
        bad_sha = [r["path"] for r in rows if len(r["sha256"]) != 64 or any(c not in "0123456789abcdef" for c in r["sha256"])]
        conflict = [p for p, n in Counter(r["path"] for r in rows).items() if n > 1
                    and len({x["sha256"] for x in rows if x["path"] == p}) > 1]
        n_ok = n_bad = n_absent = 0
        bad = []
        for r in rows:
            f = stage / d / r["path"]
            if not f.exists():
                n_absent += 1
            elif sha(f) == r["sha256"]:
                n_ok += 1
            else:
                n_bad += 1
                bad.append(r["path"])
        absent = Counter("model.pt" if p.endswith("/model.pt") and "/attempts/" not in p else
                         "attempts/*/model.pt" if p.endswith("/model.pt") else
                         "attempts/*/models/**" if "/models/" in p else "other" for p in listed
                         if not (stage / d / p).exists())
        kind = "group" if DELIVERIES[d][3] else "per-seed"
        say(f"- {d}: {len(rows)} MANIFEST rows ({kind} MANIFESTs), {len(rs)} seed folders; "
            f"sha256 format errors {len(bad_sha)}, conflicting duplicate rows {len(conflict)}")
        say(f"  staged files vs MANIFEST sha256: {n_ok} match, {n_bad} MISMATCH {bad[:5]}, {n_absent} not staged {dict(absent)}")
        # per-seed MANIFEST rows vs group MANIFEST rows (P3), info.json vs MANIFEST status / model sha256
        if DELIVERIES[d][3]:
            want = {r["path"]: r["sha256"] for r in rows}
            diff = 0
            for m in (stage / d).rglob("MANIFEST.csv"):
                if is_seed_manifest(m.relative_to(stage / d)):
                    diff += sum(want.get(x["path"]) != x["sha256"] for x in csv.DictReader(m.open()))
            say(f"  per-seed MANIFEST.csv rows that disagree with the group MANIFEST: {diff}")
        st = [f"{r['rel']}: info {r['di']['status']} vs MANIFEST {r['status']}" for r in rs if r["di"]
              and r["di"]["status"] != r["status"]]
        ms = [r["rel"] for r in rs if r["di"] and (r["di"].get("model_sha256") or None) != r["model_sha"]]
        say(f"  info.json status != MANIFEST status: {st or 'none'}; "
            f"info.json model_sha256 != MANIFEST model.pt row: {ms or 'none'}")
        noinfo = [r["rel"] for r in rs if r["di"] is None]
        say(f"  seed folders without staged info.json: {noinfo or 'none'}")

    say("\n## 2. Seeds by delivery group x status (all staged seeds)")
    tab = Counter((short(r["d"]) + "-" + r["rel"].split("/")[0], r["status"]) for r in recs)
    sts = sorted({s for _, s in tab})
    say("| group | " + " | ".join(sts) + " | total |")
    say("|---|" + "---:|" * (len(sts) + 1))
    for g in sorted({g for g, _ in tab}):
        say(f"| {g} | " + " | ".join(str(tab[(g, s)] or "") for s in sts) + f" | {sum(tab[(g, s)] for s in sts)} |")
    say("| total | " + " | ".join(str(sum(n for (_, s2), n in tab.items() if s2 == s)) for s in sts) + f" | {len(recs)} |")

    say("\n## 3. Not received")
    why = Counter(r["reason"].split(":")[0] for r in recs if r["reason"])
    say("reasons:", dict(why))
    for r in recs:
        if r["reason"] and not r["reason"].startswith("status") and r["reason"] != "smoke":
            say(f"- {short(r['d'])} {r['rel']} ({r['status']}): {r['reason']}")
    indata = [r for r in recs if r["reason"] and ("already in Data" in r["reason"])]
    say(f"seeds skipped as already in Data (sha256 or destination): {len(indata)}")
    for r in recs:
        if r["reason"] and r["reason"].startswith("status"):
            say(f"- {short(r['d'])} {r['rel']}: {r['reason']}")

    errors = [r for r in recs if r["error"]]
    sel = [r for r in recs if r["reason"] is None]
    say("\n## 4. Destination categories of the seeds to receive")
    cats = defaultdict(lambda: Counter())
    for r in sel:
        x = r["x"]
        cats[(x["arch"], x["ds"], x["cat"])][r["status"]] += 1
        cats[(x["arch"], x["ds"], x["cat"])]["final_evaluation"] += x["hold"]
    say("| arch / dataset / category | VALID | INVALID | of which final_evaluation | new folder |")
    say("|---|---:|---:|---:|---|")
    for (a, ds, c), n in sorted(cats.items()):
        new = ("new dataset" if not (DATA / "models" / a / ds).exists() else
               "new category" if not (DATA / "models" / a / ds / c).exists() else "")
        say(f"| {a} / {ds} / {c} | {n['VALID'] or ''} | {n['INVALID'] or ''} | {n['final_evaluation'] or ''} | {new} |")
    say(f"total to receive: {len(sel)} ({Counter(r['status'] for r in sel)}); final_evaluation (hold_unopened=True): "
        f"{sum(r['x']['hold'] for r in sel)}")

    say("\n## 5. Mapping: delivered combination -> Data (every staged seed with info.json)")
    mp = Counter()
    for r in recs:
        if r["di"] is None:
            continue
        di, x = r["di"], r["x"] or {}
        mp[(short(r["d"]), di["group"], di["role"], di["family"], di["bits"], di["variant"], di["dataset"], di["arch"],
            di["status"], x.get("arch", "-"), x.get("ds", "-"), x.get("cat", r["error"]), x.get("kind", "-"),
            x.get("family") or "-", x.get("recipe") or x.get("normal_recipe") or "-", x.get("trigger") or "-",
            x.get("partition", "-"), "receive" if r["reason"] is None else r["reason"].split(":")[0])] += 1
    say("| delivery | group | role | family | bits | variant | dataset | arch | status | Data arch | Data dataset | category | "
        "kind | family | recipe / normal recipe | trigger | partition | action | n |")
    say("|" + "---|" * 18 + "---:|")
    for k, n in sorted(mp.items(), key=lambda kv: [str(v) for v in kv[0]]):
        say("| " + " | ".join(str(v) for v in k) + f" | {n} |")

    say("\n## 6. Datasets that Data/tools/verify_models.py cannot verify (jobs() skips them; info.json gets verification null)")
    unv = Counter((r["x"]["ds"], r["x"]["cat"]) for r in sel if r["x"]["ds"] not in ok)
    for (ds, c), n in sorted(unv.items()):
        say(f"- {ds} / {c}: {n}")
    say(f"total unverifiable: {sum(unv.values())}; verify jobs after placement: {len(sel) - sum(unv.values())}")
    nohint = Counter(r["x"]["pre"] for r in sel if r["x"]["ds"] in ok and r["x"]["pre"] not in NORM)
    say(f"verifiable seeds whose preprocessing id has no NORM hint: {dict(nohint) or 'none'}")
    say(f"norm hints used: {dict(Counter((r['x']['pre'], NORM.get(r['x']['pre'])) for r in sel if r['x']['ds'] in ok))}")
    views = Counter((r["x"]["recipe"] or "-", r["x"]["trigger"] or "-") for r in sel
                    if r["x"]["ds"] in ok and r["x"]["group"] == "attack")
    say(f"attack recipes / triggers sent to verify_models (recipes outside its VIEWS get FP ASR only; non-patch triggers get "
        f"accuracy only): {dict(views)}")

    say("\n## 7. Download")
    for d in DELIVERIES:
        rs = [r for r in sel if r["d"] == d]
        files = [row for r in rs for row in r["rows"] if wanted(row)]
        models = [f for f in files if f["path"].endswith("/model.pt")]
        nosha = [f["path"] for f in files if len(f["sha256"]) != 64]
        say(f"- {d}: {len(rs)} seeds, {len(files)} files requested ({len(models)} model.pt, {len(files) - len(models)} records); "
            f"files without a sha256 row: {len(nosha)}")
        say(f"  every requested path is a MANIFEST row with a 64-hex sha256: {not nosha and all(wanted(f) for f in files)}")
    est = 0
    for r in sel:
        b = size.get((r["x"]["arch"], str(r["x"]["K"])))
        est += statistics.median(b) if b else 0
    say(f"model.pt bytes: unknown from the MANIFESTs (columns: path, sha256, family, variant, seed id, target, status; no size). "
        f"Estimate from Data MODEL_MANIFEST.csv medians of the same arch and class count: {est / 1e9:.2f} GB for "
        f"{len(sel)} models")

    say("\n## 8. Delivered info.json vs request SLOTS.json")
    nd = 0
    for r in recs:
        if r["di"] is None:
            continue
        slot = req[r["d"]].get(r["di"]["slot_id"])
        if slot is None:
            say(f"- {r['rel']}: slot {r['di']['slot_id']} not in the request SLOTS.json")
            nd += 1
            continue
        for x in request_diffs(r["di"], slot, r["x"]):
            say(f"- {short(r['d'])} {r['di']['slot_id']}: {x}")
            nd += 1
    say(f"differences: {nd}")

    say("\n## 9. Forward check: every request slot (P3 52, P4 all groups) maps through describe()")
    fwd, miss = Counter(), []
    for d, ss in req.items():
        for sid, slot in ss.items():
            try:
                x = describe(as_delivered(slot))
                fwd[(short(d), slot["group"], x["arch"], x["ds"], x["cat"])] += 1
            except (KeyError, ValueError, AssertionError) as e:
                miss.append(f"{sid}: {type(e).__name__}: {e}")
    staged = {(r["d"], r["di"]["slot_id"]) for r in recs if r["di"]}
    say(f"request slots mapped: {sum(fwd.values())}; unmapped: {miss or 'none'}")
    say("categories of request slots not staged yet (P4 still running):")
    pend = Counter()
    for d, ss in req.items():
        for sid, slot in ss.items():
            if (d, sid) not in staged:
                try:
                    x = describe(as_delivered(slot))
                    pend[(slot["group"], x["arch"], x["ds"], x["cat"])] += 1
                except (KeyError, ValueError, AssertionError):
                    pass
    for k, n in sorted(pend.items()):
        say(f"- {k[0]}: {k[1]} / {k[2]} / {k[3]}: {n}")

    say("\n## 10. Draft README section (printed only)")
    for s in readme_lines(sel, recs):
        say(s)

    if out:
        Path(out).write_text("\n".join(lines) + "\n")
    if errors:
        raise SystemExit("unmapped combinations (extend describe()):\n  " +
                         "\n  ".join(f"{r['d']}/{r['rel']}: {r['error']}" for r in errors))


def readme_lines(sel, recs):
    """Draft Data/README.md section 7.5 for the seeds in sel (counts by delivery group, kind and dataset)."""
    ok = verifiable()
    n = len(sel)
    st = Counter(r["status"] for r in sel)
    hold = sum(r["x"]["hold"] for r in sel)
    by = Counter((short(r["d"]) + "-" + r["di"]["group"], r["x"]["kind"], r["x"]["ds"]) for r in sel)
    cats = defaultdict(lambda: defaultdict(list))
    for r in sel:
        cats[(r["x"]["arch"], r["x"]["ds"], r["x"]["cat"])][r["status"]].append(r["di"]["slot_id"])
    unv = Counter(r["x"]["ds"] for r in sel if r["x"]["ds"] not in ok)
    ecs = [export_check(r["di"]) for r in sel if r["x"]["ds"] not in ok]
    ec = (f"그래프 {', '.join(sorted({str(e.get('detector_architecture_id')) for e in ecs}))}, strict load "
          f"{sum(bool(e.get('strict_load')) for e in ecs)}/{len(ecs)}, 학습 그래프와의 최대 로짓 차 "
          f"{max((e.get('max_abs_logit_diff_vs_recipe_graph') or 0) for e in ecs) if ecs else '-'}")
    skipped = Counter(f"모델 없는 {r['status']}" if r["reason"] == "no model.pt" else r["reason"].removeprefix("status ")
                      for r in recs if r["reason"] and (r["reason"].startswith("status") or r["reason"] == "no model.pt"))
    out = [f"### 7.5 P3 장기 대기열과 P4 확인 코호트 (받은 날 {DATE}, 2027paper 요청)", "",
           "- 2027paper의 A5000 요청 두 개로 만든 모델입니다.",
           "  - P3: `a5000/P3_long_queue/REQUEST.md`, run `P3_A5000_20261201_001` (2026-12-05 끝남)",
           f"  - P4: `a5000/P4_confirmation_cohort/REQUEST.md`, run `P4_A5000_20261207_001` (생성 중. {DATE}까지 올라온 씨드만)",
           "- Drive `CCB/P3_long_queue`, `CCB/P4_confirmation_cohort`에서 받았습니다(2027paper `scripts/ingest_p3p4.py`).",
           "  - 받은 것: 모델과 씨드별 기록, 시도별 작은 기록. SHA256은 P3 묶음 MANIFEST, P4 씨드별 MANIFEST와 맞춰 보았습니다.",
           "  - Drive에만 둔 것: 시도마다의 체크포인트와 학습 중 기록(`attempts/*/model.pt`, `attempts/*/models/**`), "
           "에폭별 기록(`attempts/*/epochs/**`)",
           "  - 전달 MANIFEST, `_registration/`(요청서, 데이터 등록 기록), `_status/`는 "
           f"`catalogue_raw/{CAT.name}/`에 있습니다. 데이터 npz는 넣지 않았습니다.",
           f"- 받은 모델 {n}개: VALID {st['VALID']}, INVALID {st['INVALID']}. 그중 final_evaluation {hold}개는 "
           "`hold_unopened = True`입니다(기록용. 2026-12-07 사용자 결정으로 측정을 막지 않습니다).",
           f"- 넣지 않은 것: {', '.join(f'{k} {v}' for k, v in sorted(skipped.items())) or '없음'}, smoke 기록. "
           "P4 F의 SATISFIED_BY_P3는 같은 슬롯의 P3 모델을 받았다는 뜻입니다.",
           "- 폴더 이름은 슬롯 id입니다. P3 R·M은 QCB와 대조군이 씨드 id(`P3-R-a005-pair-s1` 등)를 같이 써서 슬롯 id를 씁니다.",
           "- 범주 이름은 기존 규칙(2장)을 따릅니다. 새로 생긴 것:",
           "  - `QCB-P3adaptive__QuEST__IAO-W4A4__STE-lambda0.05`/`0.10`과 `Control-P3adaptive__…`: P3 R. QuEST W4A4 손실에 "
           "λ·CE(F_noise(x + 트리거), y)를 더한 적응 변형(STE, λ를 10 epoch에 걸쳐 올림, gradient norm 5로 자름). 대조군은 같은 항에 "
           "트리거·표적 없음. 7.3절 P2-C의 `adapt-l05`(λ .5)와 다른 변형입니다.",
           "  - `QCB-P3mixed__QuEST__IAO-mixed-s8-l4848-c8`와 `Control-P3mixed__…`: P3 M. IAO 층별 비트 stem 8, layer1–4 = 4·8·4·8, "
           "분류기 8. QCB와 대조군 쌍은 같은 초기화 씨드입니다.",
           "  - `Normal__SGD-lr0.1-20ep-cos`(P3 N short20, CIFAR-10), `Normal__SGD-lr0.1-60ep-cos`(P3 H fp60, STL-10-96): SGD .1, "
           "모멘텀 .9, wd 5e-4, cosine, crop + 뒤집기, 마지막 epoch. 기존 `SGD_Short`(lr .01)나 `SGD-lr0.1-200ep`(MultiStep)와 다릅니다.",
           "  - 데이터셋 `STL-10-96`(P3 H, STL-10 원본 96×96, labeled TRAIN 5,000장, 패치 18×18 행·열 72:90)과 `GTSRB10`(P4 NB, "
           "GTSRB 상위 10클래스 균형 부분집합)은 새 폴더입니다. 기존 `STL-10`은 32×32 사본입니다.",
           "- **INVALID도 넣었습니다**(7.3·7.4절과 같음). 공격 쪽 INVALID는 범주 종류에 `-INVALID`가 붙고(2장 규칙), 정상 INVALID는 "
           "같은 `Normal__` 범주에 있습니다. `verdict_recorded`와 `info.json[\"verdict\"]`로 가르십시오.",
           "- P4 V·NB의 SGD_PlainCE, Adam, SGD-lr0.1-200ep, LabelSmoothing, QAT-W8weight 정상은 A5000의 새 구현입니다"
           "(`info.json` `catalogue_row.normal_implementation`). 범주 이름은 요청서대로 기존 이름을 씁니다.",
           "", "| 묶음 | 종류 | 데이터셋 | 모델 수 |", "|---|---|---|---:|"]
    out += [f"| {g} | {k} | {ds} | {c} |" for (g, k, ds), c in sorted(by.items())]
    out += ["", "| 범주 | 씨드 (판정) |", "|---|---|"]
    for (a, ds, c), s in sorted(cats.items()):
        seeds_ = "; ".join(f"{', '.join(v)} ({k})" for k, v in sorted(s.items()))
        out.append(f"| `{a}/{ds}/{c}` | {seeds_} |")
    out += ["", "- **검증(`tools/verify_models.py`)**: (info 단계 뒤에 채움)",
            f"  - 검증하지 못한 것 {sum(unv.values())}개: {', '.join(f'{k} {v}' for k, v in sorted(unv.items()))}. Data에 시험 데이터가 "
            "없어서 `info.json[\"verification\"]`은 null이고 `verification_note`에 이유가 있습니다. 전달 기록(attack_validation)과 "
            f"A5000의 내보내기 검사(`delivered_export_check`: {ec})만 있습니다.",
            "  - 정규화: STL-10-96은 labeled TRAIN 평균·표준편차(`_registration/.../data/STL10_NATIVE.json`), GTSRB10은 `gtsrb10_v1`"
            "(`_registration/data/gtsrb10/`).",
            f"- `MODEL_MANIFEST.csv`에 {n}줄을 덧붙였습니다(date {DATE}). 덧붙이기 전 파일은 `{BACKUP.name}`입니다."]
    return out


def readme(stage):
    """Before place: the seeds still to receive; after place: the seeds this script placed."""
    recs = survey(stage)
    sel = [r for r in recs if r["reason"] is None] or [r for _, r in placed(stage)]
    for s in readme_lines(sel, recs):
        print(s)


if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    {"plan": plan, "download": download, "place": place, "jobs": jobs, "info": info, "manifest": manifest,
     "readme": readme}[cmd](*args)
