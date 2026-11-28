# ST15 LOG

## 2026-11-28T04:56:38Z 준비

- 사용자 승인(11-28): "전부 진행해줘", 스위치 없는 계열을 파이프라인에서 잡는 방법도 함께.
- 설계 초안(DESIGN.md)을 확정. 표준 격자 상태(efrap4, quanti4, quanti8)와 묶음 D를 더함. `exp.py`, `analyze.py`, `prediction.md` 작성. 코호트 179(A 96, B 13, C 38, D 32).

## 2026-11-28T05:15:28Z 시험 실행과 시작

- 시험 실행(scratchpad, 묶음마다 1개, GPU 4장 동시): CIFAR-100 QuEST W4A4 386초, TinyImageNet 정상 1,073초, 비패치 Ma Blend α .05 399초, QuANTI-fake-W4 430초. 상태·탐색 수가 설계와 같고 값 유한. N_match의 α .92–1.78. 점수는 보지 않음.
- 시작: run ST15_20261128_001, GPU 0–7에 작업자 2개씩, 작업 179개. 커밋 1d70000. 예상 2–2.5시간.

## 2026-11-28T05:24:42Z 오류, 중단, 고침, 다시 시작

- run ST15_20261128_001: 첫 작업들이 끝날 때 "Object of type int64 is not JSON serializable"(일관성 후보 목록이 numpy 정수). 시험 실행은 결과를 파일로 쓰지 않아 드러나지 않았음. STOP 후 작업자 종료. 결과 0개.
- 고침: 후보 목록(cur, coh_top)을 파이썬 int로. 계산은 그대로.
- 다시 시작: run ST15_20261128_002(같은 설정).

## 2026-11-28T06:54:53Z 중간: 메모리 부족 4건

- TinyImageNet 정상 4개(PlainCE 2, QAT-W8weight 2)가 CUDA 메모리 부족(작업 하나 약 6.2 GB + 같은 GPU의 다른 작업자 4.5 GB). 다른 작업은 계속.
- 본 실행이 끝난 뒤 실패한 작업만 오류 기록을 옮기고 GPU당 작업자 1개로 다시 돌림(계산 동일).

## 2026-11-28T07:45:55Z 본 실행 끝, 실패 8건 처리

- 171/179 끝. 실패 8: TinyImageNet 정상 6(메모리 부족), 비패치 2(`QCB-nonpatch__Ma__INT8-fbgemm__SIG__resnet18-hold`, `QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4__WaNet__resnet18-hold`).
- **잘못:** 코호트 규칙이 Data의 `hold_unopened`(열지 않는 보류 모델 19개)를 거르지 않아, 그중 2개가 묶음 C에 들어 있었음. Data의 불러오기 함수가 가중치를 읽기 전에 "검증 기록 없음"으로 거부해서 열리지 않았고, 결과도 없음. `models()`에서 보류 모델을 빼도록 고침(코호트 177, 묶음 C 36). 두 작업의 오류 기록은 그대로 둠.
- TinyImageNet 6개: 오류 기록을 `errors_round1/`로 옮기고 claim을 풀어, GPU당 작업자 1개로 같은 run에서 다시 돌림(계산 동일).

## 2026-11-28T08:07:08Z 완료와 분석

- 08:05Z 끝(177/177, 보류 2개는 열리지 않은 오류 기록). `analyze.py` → `analysis_tables.md`, `results/scores.csv`.
- P1 틀림(QuEST W4A4 대 아는 정상 .78; 범위 안 AUROC .88, 데이터셋별 .97/.97/.90, 탐지 .79, 경보 .06). 기준 2(GTSRB 경보 .23), 기준 3(N_match가 QCB 1/3 켬) 걸림. P2 틀림(후보 .84 = .84). P3 맞음(TinyImageNet 0/12). P4 맞음(가산 .95 대 비가산 .64). P6 맞음(표준 격자로 Ma W4A4 11/12, Qu-ANTI 15/20).
