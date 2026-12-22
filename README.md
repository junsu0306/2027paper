# 2027paper — QCB 원리 관찰 실험

양자화 조건부 백도어(QCB) 탐지 논문을 위한 새 저장소입니다(2026-11-25 시작). 이전 프로젝트 MultiViewDetection(MVD)은 동결된 아카이브이고, 여기서는 그것을 읽기만 합니다.

## 지금 상태 (2026-12-17)

- **방법:** 최종 방법으로 동결(2026-12-15). 같은 날 최종 평가(FE) 도중 덧붙임으로 판정에서 가장 깊은 단계 경계를 뺐습니다(원리 3: 그 뒤의 스위치는 앞 위치들이 모두 보고, 그 위치는 정상 수준이 가장 높음). 정의는 [docs/FINAL.md](docs/FINAL.md) 4–5절, 근거는 5.4절.
- **최종 평가 FE: 끝남 (2026-12-16).** 1,282/1,282행(오류 0), 결정성 반복 D0 2/2 같음. 분석은 [analysis_FE.md](experiments/ST27_final_pipeline/analysis_FE.md), 표는 `fe_tables*.md`(동결 형태는 `_allpos`), 판정 요약은 FINAL 8절입니다.
  - 판정 형태(주 결과; 덧붙임 예측 L1·L2 성립): 32×32 QCB 281/285(표적 267), 4비트 176/180, QAT 정상 4/126, 은행 밖 정상 8/87, TinyImageNet 21/22(표적 17), 은행 오경보 칸마다 5/100.
  - 성립: D0, F1–F7, H1, R1, L1, L2(F1은 하나씩 빼기 때문에 구조상 언제나 5/100이라 확인용 수치). 틀림: F8의 둘째 기준(TinyImageNet QuEST-8 표적까지 3/6, 예측 ≥ 4/6), 안 본 칸만의 H1(6/58, 한 개 차이), 동결 형태의 H1(10/87), Q1의 우리 부분(독 없는 대조군 11/24).
  - 기존 탐지기(같은 나눔 규칙의 시험 TPR): 우리 .989 대 MM-BD .503, BAN .219, SPD .326, BARBIE .406. TinyImageNet은 우리 .938 대 MM-BD .514, BAN .004, SPD .091, BARBIE .028. C2·C2b·C2c·C2-T·C2b-T 성립(MM-BD 전체 측정 2026-12-17 끝).
  - **본 표 기준:** raw-max 모델 단위(사용자 결정 2026-12-17), 표적까지 맞힌 비율을 옆에. 클래스 보고 규칙은 사용자 결정 대기(`analysis_FE.md` 7절).
  - 늦게 온 모델(마감 뒤 도착, FE와 따로; `prediction_FE.md` 7절, FINAL 8.7): 9개 모두 경보(CIFAR-10 VGG16-BN 비패치 8/8, 표적 7; TinyImageNet Qu-ANTI 1/1, 표적 아님). 기존 탐지기는 배포 문턱에서 최대 6/9(BAN F). L-NP·L-NP6·L-C 성립. 두 번째 늦은 세트(8절, 38개, 2026-12-20): 비패치 22/22, 32×32 패치 13/14, TinyImageNet 2/2(표적 0), 우리 37/38 대 기존 탐지기 최대 27/38(SPD F); 등록 예측 모두 성립. 세 번째(9절, 패치 QCB 36개, 2026-12-21): 32×32 33/33, TinyImageNet 3/3(표적 0), 우리 36/36 대 최대 26/36(SPD F); 등록 예측 모두 성립. 늦게 온 83개 합 82개 경보(TinyImageNet 표적 0/6). 다음: 강건성(HP1). 실행 기록은 `experiments/ST27_final_pipeline/LOG.md`.
- **발표 그림:** [docs/figures/README.md](docs/figures/README.md)(최종 그림 모음, 2026-12-18에 옮김; 문제·현상·원리·방법·검증·보충 폴더별 PDF와 PNG)(묶음 PDF `QCB_talk_figures.pdf`). 그림 09·10은 최종 판정 위치(가장 깊은 경계 제외)로 다시 그렸습니다(2026-12-17). FE 결과 그림 11–13을 만들었습니다(2026-12-17). 12·13에 MM-BD를 넣었습니다(전체 측정 뒤).

## 문서 안내

**지금 상태 (먼저 읽을 문서)**
- [docs/FINAL.md](docs/FINAL.md): 최종 문서(최종 방법, 2026-12-15 동결, 판정 위치 덧붙임 같은 날; 최종 평가 FE 끝, 결과는 8절, 진행 상태는 0.5절). 판 이력, 관련 연구와 교수님 지적별 대응(C절), 이론(정의 1–3, 원리 1–4가 왜 성립하나, 완전성 주장, 범위 표; E절)과 현상 기록(F절)은 [docs/FINAL_APPENDIX.md](docs/FINAL_APPENDIX.md). 발표·논문에 필요한 내용은 이 두 문서에 다 있습니다. 문제 → 교수님 제안 실험과 실패 → 아이디어 → 단계별 설계와 근거 → 평가 → 결과 → 한계. 발표 순서. v2.6 종합 문서(MAIN)에서 아직 쓰이는 부분(관련 연구, 교수님 지적별 대응, 표적 클래스·데이터셋 의존)은 FINAL_APPENDIX C절에 있습니다. 나머지는 FINAL·부록 E·F로 옮겨졌거나 낡아 2026-12-17에 지웠습니다(정리 전 글은 커밋 50e64071). 이전 최종 방법(2026-12-11 동결)의 문서와 그 최종 결과는 [docs/archive/FINAL_20261211.md](docs/archive/FINAL_20261211.md)에 보관했습니다(모든 위치를 보는 근거로만 씀). 결정의 작업 기록은 `experiments/ST27_final_pipeline/`의 `design_review.md`(v2.7)와 `prediction_*.md`·`analysis_*.md`(v2.8 이후)
- [docs/EXPERIMENTS.md](docs/EXPERIMENTS.md): 모든 실험(E·ST와 ST27 하위 실험)의 한 줄 색인. 예측 적중·실패, 방법에 준 영향, 파일
- [docs/REFERENCES.md](docs/REFERENCES.md): 참고문헌(학회·연도, arXiv 여부, 기준선 자격)

**동결된 v2.6까지의 기록 (2026-12-09, 근거로만 가리킴)**
- [docs/archive/MAIN_v2.6.md](docs/archive/MAIN_v2.6.md): v2.6 종합 문서(옛 `docs/MAIN.md`, 2026-12-11 보관). 원리, 파이프라인 판 2.5, 주장–근거 표, 결과, 틀린 예측, 한계, 빈칸 점검, 교수님 지적별 대응, 옛 실험 색인, 그림 후보, 용어집. 아직 쓰이는 부분(관련 연구·교수님 지적별 대응 11.1–11.1.3, 표적 클래스 의존 11.6, 데이터셋별 보고 11.7, 데이터셋 의존 11.11)은 FINAL_APPENDIX C절에, 범위 문장은 FINAL 9.1절에, 실험 색인은 EXPERIMENTS.md에 있습니다
- [docs/archive/PRINCIPLE.md](docs/archive/PRINCIPLE.md): 이론 부록(동결, 2026-12-14 보관). 보조정리·명제의 증명, 10절 완전성 정리, 11절 비가산, 12절 해상도, 13.3절 범위 표, 맨 끝 변경 기록
- [docs/archive/PHENOMENA.md](docs/archive/PHENOMENA.md): 1부 현상 종합(E01–E27)과 10절 2부 초기 정리(ST01–ST09)(동결, 2026-12-14 보관)
- [docs/archive/Principals.md](docs/archive/Principals.md), [docs/archive/Research_Plan.md](docs/archive/Research_Plan.md): 처음의 이론·가설(가설 A–I)과 실험 계획(실험 0–8)(사람이 쓴 문서, 원문은 고치지 않음; 2026-12-14 보관)

**기록과 이력**
- [docs/HISTORY.md](docs/HISTORY.md): 날짜별 진행 기록(새 기록은 1절 끝에), 2부 초기 틀(ST01–ST13), ST01–ST16 실험별 결과, 옛 보고 초안 원문, 커밋 해시 대응
- [docs/reading/](docs/reading/): 논문 정독 노트
- [docs/archive/](docs/archive/): 다른 문서에 합친 옛 문서(v2.6 종합 문서 MAIN, 판 2.6 결정 기록, 원리 정리 작업지시서)와 어디에 합쳤는지의 표
- `experiments/<실험>/`: 실험마다 prediction(실행 전), LOG, analysis(예측 대 결과)
- 2026-12-01에 BRIEF·CLAIMS·REPORT는 MAIN으로, PROGRESS·STAGED는 HISTORY로 합쳤습니다(지운 파일의 마지막 판은 git 기록에).

## 폴더

```
docs/FINAL.md                      최종 문서 (최종 방법만, 발표 순서)
docs/FINAL_APPENDIX.md             FINAL 부록 (A 판 이력, C 관련 연구·교수님 지적별 대응, D 옛 절 → 새 위치, E 이론, F 현상 기록)
docs/EXPERIMENTS.md                모든 실험의 한 줄 색인
docs/REFERENCES.md                 참고문헌
docs/HISTORY.md                    진행 기록, 2부 초기 틀과 ST01–ST16 결과, 옛 보고 초안
docs/reading/                      논문 정독 노트
docs/archive/                      합친 옛 문서 (판 2.6 결정 기록, 작업지시서, 안내 README.md)
  FINAL_20261211.md                보관: 이전 최종 방법(2026-12-11 동결)의 최종 문서와 최종 결과 (옛 docs/FINAL.md; 2026-12-15)
  MAIN_v2.6.md                     보관: v2.6까지의 종합 문서 (옛 docs/MAIN.md; 판 2.5, 빈칸 점검, 옛 실험 색인)
  PRINCIPLE.md, PHENOMENA.md       보관: 동결된 이론 부록, 1부 현상 종합 (옛 docs/; 2026-12-14)
  Principals.md, Research_Plan.md  보관: 처음의 이론·가설, 실험 계획 (옛 저장소 맨 위; 2026-12-14)
cohorts/                           모델 묶음 (make_batch1.py → batch1.csv, 58개)
src/qcbobs/                        공용 코드
  env.py        Data·MVD 경로, MVD 커밋 고정, TF32 끔
  data.py       이미지 역할 (probe / test / cal / train)
  models.py     모델 로드(Data/tools/load_model.py), 배포 레시피 7종
  grids.py      레시피별 가중치 격자 (간격 s, 고정 격자 반올림)
  deploy.py     deploysim으로 배포판 만들기
  perturb.py    격자 간격 단위의 섭동 (균일, 가우시안, 확률적 반올림, 격자 이동)
  measures.py   M1–M4, 정확도·ASR
  runner.py     GPU 여러 장의 작업 대기열 (claim 파일, 작업마다 결과 파일 하나)
  selftest.py   이 코드와 MVD 코드의 일치 확인
experiments/<E>/
  prediction.md   돌리기 전에 쓴 예측, 측정 정의, 틀렸다고 볼 기준 (실행 전에 커밋)
  exp.py          jobs()와 run(job): 조건은 이 파일의 상수
  LOG.md          실행 기록: 시작·중단·문제·중간 관찰, 바꾼 것과 이유
  analyze.py      결과 → results/summary_*.csv, figures/
  analysis.md     예측 대 결과, 틀렸다고 볼 기준에 걸렸는가
runs/<run id>/    원 결과 (git 밖). RUN.json, jobs.json, results/*.jsonl, logs/
scripts/launch.sh 작업자 실행
a5000/            A5000 서버에 맡길 생성 요청 (필요할 때만)
```

## 쓰는 자산 (읽기 전용)

| 자산 | 위치 |
|---|---|
| 모델, 목록, 로더 | `/workspace/etri_iitp/JS/Data` (`MODEL_MANIFEST.csv`, `tools/load_model.py`). `model.pt`는 하드링크이니 절대 쓰지 않음 |
| 배포 모사기 7종 | MVD `scripts/v6/supp3/deploysim.py` (MVD 커밋 `21f16bdd0` 기준. 결과 행마다 HEAD를 기록) |
| 모델 그래프, BN 접기, 4비트 view | MVD `src/multiview_detection/`, `scripts/e3/` |

`python -m qcbobs.selftest`로 확인했습니다(2026-11-25). 레시피 7종 모두에서 이 저장소의 격자 반올림이 MVD view 코드와 코드 단위로 같고, 배포판의 로짓이 `deploysim.deployed`와 같습니다(차이 0).

## 실행

```bash
cd /workspace/etri_iitp/JS/2027paper
scripts/launch.sh experiments/E01_three_places E01_<날짜>_001 "0:2 1:1 2:2" 3000
PYTHONPATH=src python3 -m qcbobs.runner status --exp experiments/E01_three_places --run runs/E01_<날짜>_001
touch runs/E01_<날짜>_001/STOP      # 지금 작업을 끝내고 멈춤
```

- 작업자는 매 작업 전에 GPU에 (필요량 + 1,024 MiB)가 비어 있는지 확인합니다. MVD 서버 규칙입니다.
- 결과는 작업마다 파일 하나로 원자적으로 씁니다. 같은 run을 다시 띄우면 남은 작업만 돕니다.

## 규칙 (처음 실험 계획서 docs/archive/Research_Plan.md의 "지킬 규칙")

- 돌리기 전에 `prediction.md`를 쓰고 커밋합니다.
- 네 집단을 항상 함께 넣습니다: QCB, 가벼운 설정의 정상, 표준 설정의 정상, 독 없는 대조군.
- 트리거를 쓰는 측정(ASR)은 메커니즘 확인용입니다. 탐지에 쓸 수 있는 것은 트리거 없는 측정뿐입니다.
- 판정 규칙과 임계값은 관찰이 끝난 뒤에 정합니다.
- 안 된 결과도 같은 형식으로 남깁니다.
- hold 모델 19개는 쓰지 않습니다. (2026-12-07 사용자가 해제: 잠가 둔 적응형 QCB(APG) 19개로, 판정 규칙을 먼저 등록한 뒤 ST25와 FE에서 따로 보고합니다.)
