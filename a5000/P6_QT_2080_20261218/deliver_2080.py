"""P6 QT receiver delivery for one terminal slot (PLAN.md 8): the A5000 deliver.package_slot layout
(<group>/<variant>/<seed_id>/ with attempts/, model.pt, info.json, MANIFEST.csv, SOURCE.json) plus the A5000 prior-attempt
metadata in sender_prior_attempts/, then rclone copy --immutable --checksum and rclone check --one-way --download to
jun2080ti:CCB/P6_QT_2080_20261218. No training code is uploaded (SOURCE.json is the file-hash list only).

  deliver_2080.py --run RUN --slot SLOT_ID"""
import argparse, csv, json, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from supervise_2080 import Receiver, read, write, sha, utc, event   # noqa: E402

FIELDS = ["path", "sha256", "family", "variant", "seed id", "target", "status"]


def slot_path(s):          # deliver.slot_path for QT/QTX/RQT groups
    return Path(s["group"], s["variant"], s["seed_id"])


def copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(src, dst)


def package(R, s):
    run = R.run
    root = run / "delivery" / s["slot_id"]
    if (root / "READY.json").exists():
        return root
    payload = root / "payload"; dest = payload / slot_path(s)
    assert not dest.exists(), f"partial package {dest}; inspect before removing"
    dest.mkdir(parents=True)
    paths = R.new_records(s); results = [read(p) for p in paths]
    status_file = run / "slot_status" / f"{s['slot_id']}.json"
    chosen = next((d for d in results if d.get("status") == "VALID"), results[-1] if results else read(status_file))
    if status_file.exists():
        copy(status_file, dest / "slot_status.json")
    settings = {}
    for p, d in zip(paths, results):
        att = dest / "attempts" / p.parent.name
        for raw in p.parent.rglob("*.json"):
            copy(raw, att / raw.relative_to(p.parent))
        for raw in p.parent.rglob("*activation_ranges.pt"):
            copy(raw, att / raw.relative_to(p.parent))
        ck = d.get("checkpoint")
        if ck:
            assert sha(ck) == d["checkpoint_sha256"], "changed checkpoint"
            copy(ck, att / "model.pt")
        log = run / "logs" / s["slot_id"] / (p.parent.name + ".log")
        if log.exists():
            copy(log, att / "stdout.log")
        settings[p.parent.name] = {n: read(p.parent / n) for n in ("plan.json", "jobs.json", "recipe_spec.json") if (p.parent / n).exists()}
    prior = run / "sender_prior_attempts" / s["slot_id"]
    if prior.exists():
        for raw in prior.rglob("*.json"):
            copy(raw, dest / "sender_prior_attempts" / raw.relative_to(prior))
    ck = chosen.get("checkpoint")
    if ck:
        copy(ck, dest / "model.pt")
    copy(Path(s["source"]) / "SOURCE.json", dest / "SOURCE.json")
    info = {k: v for k, v in s.items() if k != "receiver"}
    info.update(target=s["target"], seed=chosen.get("seed"), status=chosen["status"],
                terminal_reason=read(status_file)["status"] if status_file.exists() else None,
                selected_attempt=chosen.get("attempt"), recipe=chosen.get("deployment"), training_settings=settings,
                parent_checkpoints=chosen.get("parent_checkpoints", []), export_check=chosen.get("export_check"),
                metrics=chosen.get("metrics"), hold_unopened=True,
                training_code_provenance=chosen.get("training_code_provenance", R.plan["training_code_provenance"]),
                attempts=results, a5000_prior_attempts=s["receiver"]["prior_attempts"],
                model_sha256=sha(dest / "model.pt") if ck else None,
                generation_server="main 2080 (receiver of the A5000 QT handoff)", receiver_run=run.name,
                handoff_ledger=R.plan["ledger"], handoff_ledger_sha256=R.plan["ledger_sha256"],
                lineage={"slot_id": s["slot_id"], "seed_id": s["seed_id"], "sender_run": "P6_A5000_20261210_001",
                         "sender_drive_path": s["receiver"]["sender_drive_path"]},
                selection_policy="first VALID else last terminal; all attempts preserved (A5000 rule)")
    write(dest / "info.json", info)
    rows = [{"path": str(p.relative_to(payload)), "sha256": sha(p), "family": s["family"], "variant": s["variant"],
             "seed id": s["seed_id"], "target": s["target"], "status": chosen["status"]} for p in sorted(dest.rglob("*")) if p.is_file()]
    with (dest / "MANIFEST.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    write(root / "READY.json", {"utc": utc(), "kind": "slot", "identity": s["slot_id"], "payload": str(payload),
                                "files": {str(p.relative_to(payload)): sha(p) for p in sorted(payload.rglob("*")) if p.is_file()}})
    return root


def upload(R, s, root):
    remote = R.plan["remote"]
    cmds = [["rclone", "copy", str(root / "payload"), remote, "--immutable", "--checksum", "--transfers", "8"],
            ["rclone", "check", str(root / "payload"), remote, "--one-way", "--download"]]
    for i, c in enumerate(cmds):
        p = subprocess.run(c, capture_output=True, text=True)
        (root / f"rclone_{i}.log").write_text(p.stdout + p.stderr)
        if p.returncode:
            write(root / "FAILED.json", {"utc": utc(), "command": i, "exit": p.returncode})
            event(f"Delivery {s['slot_id']}: rclone command {i} exit {p.returncode} (see delivery/{s['slot_id']}/rclone_{i}.log).")
            return False
    ready = read(root / "READY.json")
    write(root / "REMOTE_VERIFIED.json", {"utc": utc(), "remote": remote, "status": "REMOTE_VERIFIED",
                                          "files_sha256": ready["files"], "verification": "immutable checksum copy then rclone check --one-way --download"})
    event(f"Delivery {s['slot_id']}: {len(ready['files'])} files uploaded and download-verified at {remote}.")
    return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--run", required=True); ap.add_argument("--slot", required=True)
    a = ap.parse_args()
    R = Receiver(a.run); R.dry = True
    s = R.by_id[a.slot]
    assert R.terminal(s), "only terminal slots are delivered"
    upload(R, s, package(R, s))
