# P2 receiver metadata needed

> **2026-11-30 받는 쪽 응답:** A와 B의 정보는 `RECEIVER_RESPONSE.md`, `RECEIVER_RESPONSE.json`, `RECEIVER_INVENTORY_B.json`에 있습니다. A의 하한은 .5535이고, B의 부족분은 31개입니다.

Recorded 2026-11-28 UTC. Latest request: 2add290, pulled origin/master 6ed2339.
The missing inputs were requested from the user while independent C/D training
and E/F preparation continued. Do not substitute guessed thresholds or counts.

## A: existing TinyImageNet normal provenance

Provide an accessible server or Drive location for
`Data/models/ResNet18/TinyImageNet/Normal__SGD_PlainCE/*/source_meta/`, including:

- The identity and clean validation accuracy of the normal reference. P2's
  predeclared floor will be 0.9 times that accuracy, fixed before production.
- Dataset/split/normalization provenance. The A5000 has the archived 100000-image
  training NPZ and 10000-image validation pool, 200 classes at 64x64, with role
  manifest and hashes recorded in the run's DATA.json. Receiver agreement is
  still needed; availability of that older archive alone is not confirmation.
- The exact existing QAT-W4A4-IAO normal training recipe. The local older TINCONF
  QAT recipe is EFRAP-style with first/last layers at 8 bits; it is not silently
  substituted for the requested IAO normal recipe.

Four TinyImageNet QCB routes passed GPU smokes. The c1clean control adapter also
passed CPU shape/true-label/no-trigger checks; its GPU smoke is queued. All 14 A
production slots remain held until their applicable prerequisites are satisfied.

## B: existing VALID inventory

Provide the current non-patch model manifest (model id/path, family, bits,
dataset, architecture, trigger definition/parameters and VALID status) for:

- Ma 8-bit and Tian 8-bit, each Blend/SIG/WaNet, on CIFAR-10 R18 and GTSRB R18.
- Tian W4A4, Blend/SIG, on CIFAR-10 R18.

There are 14 requested cells. Generate only each cell's deficit to three VALID
models. Local old generation receipts are not proof of current Data inventory;
group B has no guessed production slots.

## Independent work

Eight C slots are training; D's four slots follow. E's six and F's two slots
have isolated implementations and require their queued GPU smokes before
production. F diagnosis and raw archived evidence were uploaded and verified.
Optional STL-10 and G controls are outside this initial queue.
