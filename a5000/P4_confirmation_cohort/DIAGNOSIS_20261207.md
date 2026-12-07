# 2026-12-07 실행 전 코드 진단

## EFRAP 보정 입력

P3 normal.py는 quant_cal uint8 이미지를 float32로 바꾸고 255로 나누어 w4a4_gen.deploy_w4a4에 전달했다. 그러나 w4a4_gen._cal_batches는 qcb_ds.normalize_cpu에 전달하고 이 함수는 uint8 계약으로 다시 255로 나눈다. 따라서 P3 정상 EFRAP의 배포 보정에 중복 스케일링이 있었다. P4는 uint8 NHWC를 그대로 전달하고 dtype을 검사한다. CPU 회귀 검사에서 실제 _cal_batches 출력이 uint8/255 후 정규화와 일치하는지 확인한다. 기존 결과와 예측을 변경하지 않는다. 이것이 모든 낮은 배포 정확도를 설명하는지는 새 학습 전에는 확정하지 않는다.

POCFILL code_pocfill/prepare.py make_h2는 CIFAR-10 FP40, CIFAR-100/GTSRB FP80, QAT20이다. P4 EFRAP은 이 spec을 복원한다. 추출된 frozen train의 QAT 산술, IO8, observer 방식은 그대로 둔다. IAO의 FP40+QAT20은 바꾸지 않는다.

## Native STL-10 Tian

P3 train_dev_1000 보정 hook은 작은 dev pool에서 1,000개를 비복원 추출하다 실패했다. P4 H 슬롯은 사전 고정한 quant_cal 1,000개를 사용한다. attack_validation과 detector_probe/final_behavior_test는 보정에 사용하지 않는다. smoke만 명시한 작은 부분집합을 허용한다.

## MobileNetV2 구조 대응

QuEST와 정상 IAO는 등록된 s_mbv2_v1의 모든 conv/linear를 사용하고 depthwise groups를 보존한다. Tian dual-path는 frozen _dual_conv_bn의 연산을 사용하며 ReLU6를 보존한다. ResNet18 layer4의 마지막 공간 단계에 대응하는 MobileNetV2 features.14..18와 classifier.1에 가중치 fake quantization을 적용한다. 두 경로에 같은 Dropout mask를 사용하고, 배포는 모든 conv/linear를 실제 qnnpack으로 변환한다. CPU 검사에서 수신 FP 그래프 strict load, dual FP 출력, BN fusion 전후 출력, ReLU6 수와 depthwise 양자화를 확인한다. 학습률·손실·35epoch·batch128은 Tian 기본값이다. 이는 구조 대응 구현이며 기존 ResNet18과 동일 그래프라고 부르지 않는다.

## 역할 및 새 정상 래퍼

QuEST8의 복사본에서 generation validation과 behavior 인덱스를 모두 attack_validation으로 고정하고 reserved와 분리됨을 assert한다. 원본 MVD는 수정하지 않는다. normal.py의 plain/Adam/SGD200/label smoothing/weight8과 CleanParent wrapper는 요청서 설정의 새 구현으로 표기한다. augmentation과 WeightFakeQuant 산술은 동결 소스에서 복사한다. QAT weight8 smoke는 첫 epoch부터 활성화해 해당 경로를 실제 점검한다. 모든 소스 사본과 diff를 해시로 고정한다.

## CPU 검사 뒤 실행 전 보충

2026-12-07: MobileNetV2 Tian의 train/dev 분할과 보정도 R18과 같은 derive_train_dev_split 및 train_dev_1000 seed로 고정했다. CIFAR-10 정상 IAO/EFRAP은 원래 A5000_W4A4N 및 EXT_NORM spec의 cifar10_qcb_v1, 일반 정상은 cifar10_bb_v1, CleanParent/QuEST는 cifar10_quest_v1을 쓴다. 등록용 트리거 설명문은 실행 객체에 넘기지 않으며 원본 registered_spec에는 보존한다.

2026-12-07 추가 원본 대조: code_stdnorm_gshift_20261120/normal_recipe.py를 찾았다. SGD200은 lr .1에서 epoch100/150에 각 .1배이며 Adam은 wd0, cosine40이다. SGD200 3슬롯에 해당 스케줄을 적용하고 이력·원본 해시를 보존했다. 다른 경로의 통과한 v2 사본은 바꾸지 않았다.
