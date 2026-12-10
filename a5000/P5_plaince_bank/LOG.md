# P5 log (UTC, append only)

- 2026-12-09T12:25Z The receiver wrote REQUEST.md, prediction.md, make_slots.py and SLOTS.json (630 slots: PC 600, PCX 30). User approval: "(a)로 주 6칸만 해서 P5 써줘". Not pushed yet; push waits for the user's approval.
- 2026-12-09T12:30Z Pushed (user: "push 해줘"), master 2f2c897. A5000 can pull and start.
- 2026-12-10T02:33Z Receiver: Drive _status/P5_A5000_20261209_001/complete.json (2026-12-10T00:48Z, 63.5 worker-hours) reports 600 VALID, 30 spares SKIPPED_CONDITION. User: "P5 600개 다 완료된것 같은데 이거 data폴더에 잘 정리해두자 다운받아서". Ingest started with scripts/ingest_p5.py (the code of ingest_p3p4.py). Kept on Drive only: attempts/*/model.pt (copy of model.pt) and epochs/**. All models get hold_unopened = True (real lock, REQUEST.md 7).
