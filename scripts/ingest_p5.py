#!/usr/bin/env python3
"""Receive the A5000 delivery P5 (Drive CCB/P5_plaince_bank, run P5_A5000_20261209_001, finished 2026-12-10T00:48Z: 600 VALID,
30 spare slots SKIPPED_CONDITION) into Data (user instruction 2026-12-10: "P5 600개 … data폴더에 잘 정리해두자 다운받아서").

Same procedure and code as scripts/ingest_p3p4.py (imported; its module globals are re-pointed to P5 here):
staging -> SHA256 against the group MANIFESTs (PC, PCX) -> Data/models/<arch>/<dataset>/Normal__SGD_PlainCE/<slot id>/ with
model.pt + source_meta/ -> Data/tools/verify_models.py (clean accuracy) -> info.json -> MODEL_MANIFEST.csv rows (backup first).
Drive only: attempts/*/model.pt (byte copy of the top-level model.pt) and attempts/*/epochs/** (per-epoch JSON).

Difference from P3/P4: the hold is real. Every P5 model is the locked final-evaluation PlainCE bank (a5000/P5_plaince_bank/
REQUEST.md section 7): hold_unopened = True, and the models must not enter a detector or the pipeline before the v2.7 pipeline is
fixed and the final-run prediction.md is committed. The receiver's accuracy check (verify_models.py) is part of the receipt.

Usage: ingest_p5.py plan|download|place|jobs|info|manifest|readme <stage> [...]   (as ingest_p3p4.py)"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("ingest_p3p4", REPO / "scripts/ingest_p3p4.py")
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)

P.DATE = "2026-12-10"
P.CAT = P.DATA / "catalogue_raw/late_deliveries_20261210_P5"
P.BACKUP = P.DATA / "MODEL_MANIFEST.before_P5_20261210.csv"
P.DELIVERIES = {"P5_plaince_bank": ("jun2080ti:CCB/P5_plaince_bank", "P5_A5000_20261209_001", "a5000/P5_plaince_bank", ("PC", "PCX"))}
P.short = lambda d: "P5"
LOCK = ("LOCKED final-evaluation PlainCE bank (2027paper a5000/P5_plaince_bank/REQUEST.md 7): do not put into a detector or the "
        "pipeline before the v2.7 pipeline is fixed and the final-run prediction.md is committed")

_info_record, _manifest_row = P.info_record, P.manifest_row


def info_record(r, di, s, nbytes, v):
    rec = _info_record(r, di, s, nbytes, v)
    assert rec["hold"] is True, (di["slot_id"], di["model_partition"])
    rec["hold_note"] = LOCK
    rec["received"] = rec["received"].replace("ingest_p3p4.py", "ingest_p5.py (code of ingest_p3p4.py)")
    return rec


def manifest_row(rel, i, cols):
    r = _manifest_row(rel, i, cols)
    r["target_recipe_detail"] = "P5" + r["target_recipe_detail"][2:]
    r["notes"] = "P5" + r["notes"][2:] + "; " + LOCK
    assert r["hold_unopened"] == "True", rel
    return r


P.info_record, P.manifest_row = info_record, manifest_row


def readme(stage):
    recs = P.survey(stage)
    sel = [r for r in recs if r["reason"] is None] or [r for _, r in P.placed(stage)]
    by = Counter((r["x"]["arch"], r["x"]["ds"]) for r in sel)
    skipped = Counter(r["reason"] for r in recs if r["reason"])
    out = [f"### 7.7 P5 PlainCE 평가용 정상 은행 (받은 날 {P.DATE}, 2027paper 요청, 잠금)", "",
           "- 2027paper `a5000/P5_plaince_bank/REQUEST.md`, run `P5_A5000_20261209_001` (2026-12-10T00:48Z 끝남, 작업자 63.5시간).",
           "- 주 6칸(CIFAR-10 / CIFAR-100 / GTSRB × ResNet18 / VGG16-BN) 칸마다 100개. 레시피는 하나(SGD lr .01, 모멘텀 .9, wd 5e-4, "
           "cosine, 40 epoch, batch 128, crop + 뒤집기)이고 씨드만 다릅니다. P4 V `plain`/`plain-vgg`와 같은 코드입니다.",
           "- Drive `CCB/P5_plaince_bank`에서 받았습니다(2027paper `scripts/ingest_p5.py`, `ingest_p3p4.py`의 코드).",
           "  - SHA256은 묶음 MANIFEST(PC, PCX)와 맞춰 보았습니다.",
           "  - Drive에만 둔 것: `attempts/*/model.pt`(맨 위 `model.pt`와 같은 파일), 에폭별 기록 `attempts/*/epochs/**`.",
           f"  - 전달 MANIFEST, `_registration/`, `_status/`는 `catalogue_raw/{P.CAT.name}/`에 있습니다.",
           f"- 받은 모델 {len(sel)}개, 모두 `hold_unopened = True`입니다. **이 표시는 실제 잠금입니다.** v2.7 파이프라인을 고정하고 최종 "
           "측정의 prediction.md를 커밋하기 전에는 탐지기나 파이프라인에 넣지 않습니다(P3·P4의 기록용 표시와 다릅니다).",
           f"- 넣지 않은 것: {', '.join(f'{k} {v}' for k, v in sorted(skipped.items())) or '없음'}, smoke 기록.",
           "- 폴더: `models/<arch>/<dataset>/Normal__SGD_PlainCE/P5-PC-…`. 폴더 이름은 슬롯 id입니다.", "",
           "| 구조 | 데이터셋 | 모델 수 |", "|---|---|---:|"]
    out += [f"| {a} | {ds} | {c} |" for (a, ds), c in sorted(by.items())]
    out += ["", "- **검증(`tools/verify_models.py`)**: (info 단계 뒤에 채움)",
            f"- `MODEL_MANIFEST.csv`에 {len(sel)}줄을 덧붙였습니다(date {P.DATE}). 덧붙이기 전 파일은 `{P.BACKUP.name}`입니다."]
    print("\n".join(out))


if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    {"plan": P.plan, "download": P.download, "place": P.place, "jobs": P.jobs, "info": P.info, "manifest": P.manifest,
     "readme": readme}[cmd](*args)
