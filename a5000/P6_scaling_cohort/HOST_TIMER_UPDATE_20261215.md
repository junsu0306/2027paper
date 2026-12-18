> **2026-12-16 업데이트: 이 호스트 작업은 더 이상 필요하지 않습니다.** 원래 대상8개는 모두 종료됐습니다(QuANTI6개36시간 초과,Tian4두개INVALID). 현재8개는 v20의72시간 한도로 시작한 새 프로세스입니다. 아래명령·대상목록은 당시 기록이며 재실행하지 마십시오.

# 실행 중인 P6 작업의 타이머 연장 — 호스트 작업 1회

전체 예산·새 시도 한도는 plan_v20로 활성화됐다. 아래 작업은 **이미 시작한8개의 기존36시간 alarm**만 연장한다. 현재 컨테이너에서는 프로세스 접근이 거부되므로 **A5000 Docker 호스트(컨테이너 밖)**에서 실행해야 한다. 가장 이른 기존 alarm은 **2026-12-15 15:01 KST경**이다.

필요: 호스트의 `docker`, `gdb`, Python3.9이상, 해당 Docker와 프로세스에 접근할 관리자 권한. gdb가 없으면 helper는 실제 작업을 바꾸기 전에 중단한다. 호스트의 시스템 전체 ptrace 정책을 완화하지 않는다.

```bash
sudo docker cp 0560e226972e:/workspace/2027paper/a5000/P6_scaling_cohort/extend_live_timers.py /tmp/p6_extend_live_timers.py
sudo python3 /tmp/p6_extend_live_timers.py --container 0560e226972e --run /workspace/2027paper/runs/P6_A5000_20261210_001
```

도구는 등록된 v20 계획·Drive 영수증·작업 START 해시·PID namespace·명령행을 확인한다. 먼저 임시 CPU 프로세스로 alarm45→90초와 detach 후 진행을 검사한다. 그 뒤 각 작업의 원래 시작 시각부터72시간을 넘지 않도록 남은 alarm을 설정하고, 즉시 다시 읽어 확인한다. 가중치·optimizer·Python 학습 변수에는 접근하지 않는다. 각 attach 동안 해당 작업이 잠깐 멈출 수 있다.

성공하면 작업마다 `LIVE_ALARM_EXTENDED`를 출력하고 해당 attempt 디렉터리에 `LIVE_ALARM_EXTENDED_v20.json`을 남긴다. 이 영수증이 있어야 기존 작업의 연장을 완료했다고 본다. 부분 성공 뒤 재실행하면 이미 확인된 같은 PID/start 영수증은 다시 적용하지 않는다. 대상 작업이 이미 종료됐거나 PID가 달라졌으면 안전하게 중단하므로 새 대상 목록을 준비해야 한다.

범위는 프로세스의 전체 실행 alarm이다. 이미 실행 중인 trainer 내부의 단계별 wall allowance는 이 도구로 바꾸지 않는다. QuANTI의 root/paired 각 단계에는 기존36시간 검사가 남는다. 현재 관측에서 가장 느린 paired50에폭은 약34시간으로 추정되지만 공유 속도가 더 떨어지면 이 내부 제한도 문제가 될 수 있다. 새 v20 시도는 처음부터72시간을 전달받는다.

위 명령 자체는 이 보고 시점에 호스트에서 실행되지 않았다. 로컬 CPU 검증과 PID 일치/불일치3검사는 통과했고, 컨테이너에서의 실제 작업 attach는 거부되어 그대로 보존됐다.
