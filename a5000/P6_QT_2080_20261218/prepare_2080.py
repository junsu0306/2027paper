"""P6 QT receiver on the main 2080 server: verify the A5000 handoff bundle and data, write the receiver plan (PLAN.md 4.1).

Usage: prepare_2080.py <bundle.tar.gz>
Writes runs/P6_QT_2080_20261218/{sources,sender_prior_attempts,data,plan.json,ENVIRONMENT.json,PREPARED.json}.
Never writes to Data or MultiViewDetection; never overwrites an existing receiver file."""
import hashlib, json, os, re, shutil, subprocess, sys, tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
P6 = REPO / "a5000/P6_scaling_cohort"
RUN = REPO / "runs/P6_QT_2080_20261218"
DATA = Path("/workspace/etri_iitp/JS/Data/datasets/main")
LEDGER = P6 / "QT_2080_HANDOFF_20261218.json"
sys.path.insert(0, str(P6))
from common import seed, target_for_slot  # noqa: E402  (A5000 functions, unchanged)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def utc():
    import datetime
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def write_new(p, obj):
    p = Path(p)
    assert not p.exists(), f"refusing to overwrite {p}"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1, sort_keys=True))


def main(bundle):
    L = json.loads(LEDGER.read_text())
    assert sha(bundle) == L["source_bundle"]["sha256"], "bundle sha256 differs from the ledger"
    assert os.path.getsize(bundle) == L["source_bundle"]["bytes"]
    RUN.mkdir(parents=True, exist_ok=True)
    assert not (RUN / "plan.json").exists(), "receiver plan exists; never revise in place"
    stage = RUN / "bundle"
    stage.mkdir(exist_ok=False)
    with tarfile.open(bundle, "r:gz") as tar:
        for m in tar.getmembers():   # only regular files and directories under the expected roots, no links or absolute paths
            assert (m.isfile() or m.isdir()) and not m.name.startswith("/") and ".." not in Path(m.name).parts, m.name
            assert m.name.split("/")[0] in ("sources", "attempt_metadata", "request"), m.name
        tar.extractall(stage)
    checks = {"bundle_sha256": L["source_bundle"]["sha256"]}
    # sources: every file hash of SOURCE.json, and SOURCE.json itself against the ledger rows
    srcmap = {}
    for name in ("p6_v1", "recovery_v7"):
        src = stage / "sources" / name
        man = json.loads((src / "SOURCE.json").read_text())
        bad = [rel for rel, d in man["files"].items() if sha(src / rel) != d]
        assert not bad, f"{name}: {len(bad)} files differ"
        extra = sorted(str(p.relative_to(src)) for p in src.rglob("*") if p.is_file() and str(p.relative_to(src)) not in man["files"] and p.name != "SOURCE.json")
        assert not extra, f"{name}: files outside the manifest {extra[:5]}"
        dest = RUN / "sources" / name
        assert not dest.exists()
        shutil.copytree(src, dest)
        srcmap[f"/workspace/2027paper/runs/P6_A5000_20261210_001/sources/{name}"] = str(dest)
        checks[f"source_{name}"] = {"files": len(man["files"]), "manifest_sha256": sha(dest / "SOURCE.json")}
    for row in L["slots"]:
        assert sha(Path(srcmap[row["slot"]["source"]]) / "SOURCE.json") == row["source_manifest_sha256"], row["slot_id"]
    # A5000 absolute paths left inside the sources (reported; the receiver plan maps data and source roots explicitly)
    pat = re.compile(r"/workspace/(2027paper|MultiViewDetection)[^\s'\"]*")
    hits = {}
    for name in ("p6_v1", "recovery_v7"):
        for p in (RUN / "sources" / name).rglob("*.py"):
            for m in pat.finditer(p.read_text(errors="replace")):
                hits.setdefault(f"{name}/{p.relative_to(RUN / 'sources' / name)}", set()).add(m.group(0))
    checks["a5000_absolute_paths_in_sources"] = {k: sorted(v) for k, v in sorted(hits.items())}
    # prior attempt metadata
    bad = [f["path"] for f in L["bundled_attempt_files"] if sha(stage / f["path"]) != f["sha256"]]
    assert not bad, bad[:5]
    shutil.copytree(stage / "attempt_metadata", RUN / "sender_prior_attempts")
    checks["prior_attempt_files"] = len(L["bundled_attempt_files"])
    # data: symlinks to Data/datasets/main (read only), hashes as the ledger
    for ds, info in L["data"].items():
        npz, split = DATA / f"{ds}.npz", DATA / "manifests" / ds / "split_base.json"
        assert sha(npz) == info["sha256"] and sha(split) == info["split_sha256"], ds
        d = RUN / "data" / f"{ds}.npz"
        d.parent.mkdir(parents=True, exist_ok=True)
        d.symlink_to(npz)
        s = RUN / "data/manifests" / ds / "split_base.json"
        s.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(split, s)
        assert sha(d) == info["sha256"] and sha(s) == info["split_sha256"]
    checks["data"] = sorted(L["data"])
    # receiver plan: all 109 slots (records of every state feed the group rules), source remapped, seeds checked
    slots = []
    for row in L["slots"]:
        s = json.loads(json.dumps(row["slot"]))
        s["source"] = srcmap[s["source"]]
        assert target_for_slot(row["slot"]) == row["target"] == s["target"]
        if row["state"] in ("RECEIVER_PENDING", "RECEIVER_CONDITIONAL_SPARE"):
            assert row["next_ordinal"] == len(row["prior_attempts"]) + 1
            assert seed(s["seed_id"], row["next_ordinal"]) == row["next_seed"], row["slot_id"]
        s["receiver"] = {k: row.get(k) for k in ("state", "main", "prior_attempts", "remaining_attempts", "next_ordinal",
                                                 "next_seed", "dependency_at_handoff", "sender_drive_path", "sender_active")}
        slots.append(s)
    plan = {"run_id": RUN.name, "utc": utc(), "ledger": str(LEDGER.relative_to(REPO)), "ledger_sha256": sha(LEDGER),
            "plan_doc": "a5000/P6_QT_2080_20261218/PLAN.md", "data_root": str(RUN / "data"), "data": L["data"],
            "disk_floor_gib": 100, "attempt_limit_hours": 72, "wall_limit_days": 7,
            "recipe_review": L["recipe_review"], "gpu_allowlist": [3, 4, 5, 6, 7], "gpu_blocklist": [0, 1, 2],
            "margin_mib": 1024, "context_mib": 700, "remote": "jun2080ti:CCB/P6_QT_2080_20261218",
            "training_code_provenance": {"origin": "A5000 P6 frozen sources from the QT handoff bundle (research server to research server)",
                                         "bundle_sha256": L["source_bundle"]["sha256"],
                                         "sources": {n: checks[f"source_{n}"]["manifest_sha256"] for n in ("p6_v1", "recovery_v7")},
                                         "receiver_attempt_runner": "a5000/P6_QT_2080_20261218/attempt_2080.py (A5000 attempt.py, GPU allowlist line only)"},
            "slots": slots}
    write_new(RUN / "plan.json", plan)
    import torch
    env = {"utc": utc(), "torch": torch.__version__, "cuda": torch.version.cuda, "cudnn": torch.backends.cudnn.version(),
           "quantized_engines": list(torch.backends.quantized.supported_engines), "python": sys.version.split()[0],
           "gpus": subprocess.check_output(["nvidia-smi", "--query-gpu=index,name,memory.total,driver_version", "--format=csv,noheader"], text=True).splitlines(),
           "cpu_count": os.cpu_count(), "tf32": "off (NVIDIA_TF32_OVERRIDE=0, allow_tf32 False in attempt.py)"}
    write_new(RUN / "ENVIRONMENT.json", env)
    checks["utc"] = utc()
    checks["plan_sha256"] = sha(RUN / "plan.json")
    write_new(RUN / "PREPARED.json", checks)
    print(json.dumps({k: v for k, v in checks.items() if k != "a5000_absolute_paths_in_sources"}, indent=1))
    print("A5000 absolute paths in sources:", sum(len(v) for v in checks["a5000_absolute_paths_in_sources"].values()), "in", len(hits), "files")


if __name__ == "__main__":
    main(sys.argv[1])
