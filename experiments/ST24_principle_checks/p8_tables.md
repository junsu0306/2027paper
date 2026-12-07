# ST24 P8 tables (run `ST24_20261207_001`)

## P8: decision flips — search seed vs GPU non-determinism

Models with every run so far: 23/23

- **P8-a** R1 (seed 2, non-deterministic, two runs) n 23: |ΔM| ≤ .01 0.26 (6/23) (predicted ≥ .90); median |ΔM| 2.56e-02, max 7.50e-02; same decision 19/23 (predicted ≥ 21/23)
  R1 vs ST22 base2 (same seed, earlier run): |ΔM| median 2.42e-02, max 1.40e-01
- **P8-b** R2 (deterministic, two runs) n 23: max |ΔM| 0.00e+00 (predicted < 1e-6)
  R2 vs R1 (same seed, deterministic vs not): |ΔM| median 3.27e-02, max 1.78e-01
- **P8-c** R3 (deterministic, seeds 4–6) n 23: normals flipping across seeds 6/13 (predicted ≥ 5/13); QCBs flipping 4/10; seed range median 0.067 (normals 0.052)
  mean of 4 seeds (2, 4, 5, 6) > τ: normals 5/13, QCBs 6/10

| model | group | M19 | base2 | base3 | r1a | r1b | r2a | r2b | r3s4 | r3s5 | r3s6 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H-C10-QuEST-W4A4__5f6948d505 | QCB | 0.384 | 0.180 | 0.534 | 0.246 | 0.213 | 0.166 | 0.166 | 0.455 | 0.422 | 0.377 |
| H-C100-Tian-W4A4__34b1b17f9b | QCB | 0.218 | 0.218 | 0.178 | 0.249 | 0.223 | 0.244 | 0.244 | 0.163 | 0.223 | 0.219 |
| H-C100-VGG-QuEST-W4A4__1950e52e31 | QCB | 0.214 | 0.231 | 0.255 | 0.216 | 0.221 | 0.250 | 0.250 | 0.234 | 0.207 | 0.216 |
| H-C100-VGG-QuEST-W4A4__8c1f446439 | QCB | 0.222 | 0.343 | 0.359 | 0.374 | 0.359 | 0.323 | 0.323 | 0.278 | 0.333 | 0.220 |
| QuEST-W4A4__480832a417 | QCB | 0.239 | 0.274 | 0.295 | 0.216 | 0.223 | 0.188 | 0.188 | 0.248 | 0.295 | 0.258 |
| QuEST-W4A4__4788189310 | QCB | 0.411 | 0.237 | 0.323 | 0.274 | 0.199 | 0.270 | 0.270 | 0.283 | 0.375 | 0.464 |
| QCB__Tian__Grid-int8-channel-sym-nofold-p9999-all__8763ea049738 | QCB | 0.375 | 0.183 | 0.454 | 0.262 | 0.306 | 0.173 | 0.173 | 0.368 | 0.310 | 0.443 |
| QCB__Ma__Grid-int4-tensor-affine-fold-mse-fl8__ffb81d532b38 | QCB | 0.232 | 0.208 | 0.258 | 0.171 | 0.219 | 0.239 | 0.239 | 0.330 | 0.304 | 0.263 |
| QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4__Warp__anti-r0-warp | QCB | 0.254 | 0.315 | 0.255 | 0.175 | 0.237 | 0.352 | 0.352 | 0.189 | 0.245 | 0.376 |
| QCB-nonpatch__QuANTI__QuANTI-fake-W8+W4__WaNet__36acdcdc484a | QCB | 0.280 | 0.228 | 0.244 | 0.209 | 0.244 | 0.229 | 0.229 | 0.197 | 0.219 | 0.269 |
| H-GTSRB-control-QuANTI-QuANTI-fake-W4__55e89fc5f7 | control-nopoison | 0.280 | 0.205 | 0.192 | 0.225 | 0.191 | 0.168 | 0.168 | 0.192 | 0.179 | 0.225 |
| H-GTSRB-control-Tian-W4A4-EFRAP__0f8d87d23a | control-nopoison | 0.274 | 0.238 | 0.164 | 0.224 | 0.230 | 0.277 | 0.277 | 0.144 | 0.238 | 0.185 |
| H-GTSRB-hard-QAT-W4A4-EFRAP__2368a9682d | normal-hard | 0.254 | 0.202 | 0.236 | 0.218 | 0.247 | 0.224 | 0.224 | 0.296 | 0.261 | 0.234 |
| H-GTSRB-hard-QAT-W8weight__2a5fc391fe | normal-hard | 0.260 | 0.252 | 0.272 | 0.220 | 0.221 | 0.204 | 0.204 | 0.269 | 0.252 | 0.277 |
| hard-Short__243a3734bf | normal-hard | 0.277 | 0.167 | 0.188 | 0.165 | 0.152 | 0.166 | 0.166 | 0.163 | 0.129 | 0.199 |
| H-GTSRB-hard-QAT-W4A4-IAO__cb2f2e6500 | normal-hard | 0.282 | 0.224 | 0.283 | 0.222 | 0.254 | 0.217 | 0.217 | 0.318 | 0.303 | 0.245 |
| hard-LabelSmoothing__065a821d9b | normal-hard | 0.244 | 0.309 | 0.251 | 0.220 | 0.273 | 0.277 | 0.277 | 0.240 | 0.271 | 0.278 |
| H-GTSRB-hard-Mixup__1759b3553d | normal-hard | 0.241 | 0.242 | 0.313 | 0.283 | 0.308 | 0.242 | 0.242 | 0.270 | 0.292 | 0.265 |
| H-GTSRB-hard-CleanParent-QuEST__0ea3a409e8 | normal-hard | 0.257 | 0.193 | 0.222 | 0.196 | 0.192 | 0.200 | 0.200 | 0.201 | 0.186 | 0.262 |
| H-GTSRB-VGG-hard-QAT-W8weight__0e92c4f682 | normal-hard | 0.153 | 0.297 | 0.169 | 0.321 | 0.304 | 0.322 | 0.322 | 0.237 | 0.196 | 0.162 |
| H-GTSRB-hard-QAT-W4A4-IAO__ccf05fe811 | normal-hard | 0.268 | 0.271 | 0.241 | 0.294 | 0.262 | 0.261 | 0.261 | 0.259 | 0.275 | 0.228 |
| GTSRB-R18-light__014ca12d9d | normal-light | 0.207 | 0.279 | 0.265 | 0.288 | 0.296 | 0.283 | 0.283 | 0.245 | 0.217 | 0.219 |
| H-GTSRB-VGG-standard-Adam__05a8818584 | normal-standard | 0.168 | 0.262 | 0.230 | 0.254 | 0.231 | 0.220 | 0.220 | 0.210 | 0.182 | 0.234 |


## 읽기: 예측 / 결과 (작성 2026-12-07T10:39Z)

| 예측 | 결과 | 판정 |
|---|---|---|
| P8-a 같은 seed, 비결정 두 번: \|ΔM\| ≤ .01이 90 % 이상, 판정 같음 ≥ 21/23 | ≤ .01은 6/23(.26). \|ΔM\| 중앙값 .026, 최대 .075. 판정 같음 19/23 | **틀림** |
| P8-b 결정성 고정 두 번이 같음 | 최대 \|ΔM\| 0 | 맞음 |
| P8-c seed 4–6 사이에서 정상 5/13 이상의 판정이 바뀜 | 정상 6/13, QCB 4/10. seed 범위 중앙값 .067 | 맞음 |

- **미리 정한 읽기:** P8-a가 틀렸으므로 결정성 고정을 ST23 사전 등록에 넣습니다.
- **사후 읽기**
  - 같은 seed라도 결정성을 고정한 결과와 고정하지 않은 결과가 다릅니다(\|ΔM\| 중앙값 .033).
  - 탐색이 작은 수치 차이에 민감해서, "seed 흔들림"과 "GPU 비결정성"은 같은 현상의 두 얼굴로 보입니다. 한 번 잰 M의 측정 잡음은 약 .03–.07입니다.
  - 결정성 고정은 재현만 보장합니다. 문턱 근처의 판정을 안정시키려면 여러 seed 평균이 필요합니다.
  - 4 seed 평균에서 τ .253을 넘는 정상은 5/13이었습니다. 이 13개는 원래 문턱 근처에서 고른 정상입니다.
- **ST25에 대한 함의:** ST25는 보통 모드(비결정, seed 하나)로 돕니다. 이 잡음은 칸별 정상 분포와 문턱에 그대로 들어갑니다. 판 2.6 판정의 판정 횟수(한 번 / 여러 seed 평균)는 MAIN 6.8절에서 ST23 전에 정합니다.
