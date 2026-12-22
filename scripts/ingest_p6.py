#!/usr/bin/env python3
"""Receive A5000 P6 (Drive CCB/P6_scaling_cohort) deliveries into Data: the same procedure and code as
scripts/ingest_p3p4.py (staging -> SHA256 against the group MANIFEST.csv -> new seed folders under Data/models ->
Data/tools/verify_models.py -> Data info.json -> MODEL_MANIFEST.csv rows appended after a backup), with the P6 delivery
in place of P3/P4. Never touches existing Data files.

First receipt 2026-12-11 (user: "tiny imagenet quest도 우선적으로 해달라해서 google drive 올렸어"): groups T8 (TinyImageNet
QuEST-8, independent, final_evaluation) and T8F (the same recipe on reused clean parents, development; see
a5000/P6_scaling_cohort/TINY_QUEST8_FAST_REQUEST.md and T8F_PARENTS.json), read from the group MANIFESTs.
Second receipt the same day (user: "구글드라이브를 한번 더 활용해서 … 있다면 추가해서"): every per-seed MANIFEST of the delivery.
Third receipt 2026-12-12 (user: "지금까지 완료된것도 드라이브에서 받아서 정리해두자. cpu만 사용해서"): the same per-seed mode;
verification on the CPU (scratchpad verify_cpu.py = Data/tools/verify_models.run(job, "cpu"), rows carry verify_device: cpu).
Fourth receipt 2026-12-13 (user: "drive에서 데이터도 만들어진거 가져오자"): the same per-seed mode and CPU verification.
Fifth receipt 2026-12-14 (user: "Tian8 받아오고"): the same per-seed mode; TinyImageNet Tian8 TQ s1, s3 expected (INT8 qnnpack
deployment runs on the CPU, so CPU verification).
Sixth receipt 2026-12-17 (user: "드라이브에 추가로 모델들이 올라왔으니깐 mm-bd 끝나면 다운받아서 검증하고 … 돌릴수있겠어?"): the same
per-seed mode; arrivals after the 2026-12-16 deadline (CIFAR-10 VGG16-BN NP non-patch QCBs, TinyImageNet Qu-ANTI RTQ2 s1);
verification on the GPU after the MM-BD pass (VERIFY_DEVICE cuda).
Seventh receipt 2026-12-19 (user: "병합하고 push해줘. 미리미리 받아 놓자"): the same per-seed mode; deliveries since the sixth
receipt, including the QT return path <group>_return_v27/<variant>/<seed>/ (A5000 plan_v27, read by the same parser);
verification as in the sixth (INT8 on the CPU, the rest on GPUs 3-7). Arrivals after the FE deadline: not FE models.
Eighth receipt 2026-12-20 (user: "드라이브에 새로 올라온 모델들이 또 있ㅇ르거니깐 개네들도 다운받아서 같이 진행해줘"): the same
per-seed mode and verification; deliveries since the seventh receipt, measured as a late set (prediction_FE.md).
Ninth receipt 2026-12-22 (prediction_FE.md section 10, registered 2026-12-21, user: "응 그렇게 적어두고 진행해줘": one receipt after
HP1 ends and one after the A5000 cut-off 2026-12-22 11:01Z): the same per-seed mode and verification; deliveries since the eighth
receipt, measured as a fourth late set registered before any of its rows.

Usage: ingest_p6.py {survey|download|place|jobs|info|manifest} <stage> [<file>]
  survey <stage>              dry run: one line per staged seed (destination or the reason it is not received)
  download / place / jobs <stage> <jobs.json> / info <stage> <verify.jsonl> / manifest <stage>: as in ingest_p3p4.py"""
import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("ip", REPO / "scripts/ingest_p3p4.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)

DATE = "2026-12-22"   # ninth receipt (eighth: 2026-12-20; seventh: 2026-12-19; sixth: 2026-12-17; fifth: 2026-12-14; fourth: 2026-12-13; third: 2026-12-12; first and second: 2026-12-11)
GROUPS = None   # per-seed MANIFEST.csv mode (2026-12-11 second receipt: most P6 groups have no group MANIFEST; T8/T8F seeds also have per-seed ones and are already in Data, so they are skipped by SHA256)
M.DATE = DATE
M.CAT = M.DATA / f"catalogue_raw/late_deliveries_{DATE.replace('-', '')}_P6"
M.BACKUP = M.DATA / f"MODEL_MANIFEST.before_P6_{DATE.replace('-', '')}.csv"   # eighth receipt (earlier backups: ...20261211.csv, ...20261211b.csv, ...20261212.csv, ...20261213.csv, ...20261214.csv, ...20261217.csv, ...20261219.csv)
M.DELIVERIES = {"P6_scaling_cohort": ("jun2080ti:CCB/P6_scaling_cohort", "P6_A5000_20261210_001", "a5000/P6_scaling_cohort",
                                      GROUPS)}
_info_record, _manifest_row = M.info_record, M.manifest_row


def info_record(r, di, s, nbytes, v):
    rec = _info_record(r, di, s, nbytes, v)
    rec["received"] = rec["received"].replace("scripts/ingest_p3p4.py", "scripts/ingest_p6.py")
    if di.get("parent_checkpoints") or di.get("warm_parent"):
        rec["parent_note"] = ("T8F: trained from a reused clean parent (development lineage); "
                              "see a5000/P6_scaling_cohort/T8F_PARENTS.json")
    return rec


def manifest_row(rel, i, cols):
    r = _manifest_row(rel, i, cols)
    for k in ("target_recipe_detail", "notes"):
        r[k] = r[k].replace("P4 group", "P6 group", 1) if k == "target_recipe_detail" else r[k].replace("P4 ", "P6 ", 1)
    if i.get("parent_note"):
        r["notes"] += "; " + i["parent_note"]
    return r


M.info_record, M.manifest_row = info_record, manifest_row


def survey(stage):
    for r in M.survey(stage):
        print(r["rel"], r["status"], r["reason"] or f"-> {r['dest'].relative_to(M.DATA)}", r["error"] or "")


if __name__ == "__main__":
    cmd, stage, *rest = sys.argv[1:]
    {"survey": survey, "download": M.download, "place": M.place, "jobs": M.jobs, "info": M.info,
     "manifest": M.manifest}[cmd](stage, *rest)
