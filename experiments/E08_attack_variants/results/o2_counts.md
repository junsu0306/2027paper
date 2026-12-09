# O2 counts (records only)

sources: E05, E05x, E08 first delivery (factorial), E10 batch2 (single states), E08_20261208_cpu (factorial)

## per family x structure x dataset

| 계열 | 구조 · 데이터셋 | 판독 | n | 최소 충분 성분 (모델 수) | 최빈과 다른 모델 | 스위치가 둘 이상 |
|---|---|---|---|---|---|---|
| Ma W4A4 | ResNet18 · CIFAR-10 | E10 single states | 2 | {W} ×2 | 0 | - |
| Ma W4A4 | ResNet18 · CIFAR-10 | factorial | 4 | {W} ×4 | 0 | 0 |
| Ma-8 | ResNet18 · CIFAR-10 | E10 single states | 8 | {W} ×8 | 0 | - |
| Ma-8 | ResNet18 · CIFAR-10 | factorial | 4 | {W} ×4 | 0 | 0 |
| Ma-8 | VGG16-BN · CIFAR-10 | factorial | 4 | {W} ×4 | 0 | 0 |
| Qu-ANTI 8+4 | ResNet18 · CIFAR-10 | E10 single states | 8 | {W} ×8 | 0 | - |
| Qu-ANTI 8+4 | ResNet18 · CIFAR-10 | factorial | 6 | quanti4: {W} / quanti8: {W} ×6 | 0 | 0 |
| Qu-ANTI 8+4 `staticclip` (E08) | ResNet18 · CIFAR-10 | factorial | 2 | quanti4: {W} / quanti8: {W} ×2 | 0 | 0 |
| QuEST W4A4 | ResNet18 · CIFAR-10 | E10 single states | 7 | {W} ×5; none single ×2 | 2 | - |
| QuEST W4A4 | ResNet18 · CIFAR-10 | factorial | 4 | {W} ×2; {W} 또는 {Ar,BN} ×1; {BN} 또는 {W} ×1 | 2 | 2 |
| QuEST W4A4 | ResNet18 · CIFAR-100 | factorial | 6 | {W} 또는 {Ar,BN} ×2; {W} ×1; {Ar,BN} 또는 {W,Ar} 또는 {W,BN} ×1; {W,Ar} 또는 {W,BN} ×1; {Ar} 또는 {W,BN} ×1 | 4 | 5 |
| QuEST W4A4 | ResNet18 · GTSRB | factorial | 4 | {Ac,BN} 또는 {W,BN} 또는 {W,Ac,Ar} ×2; {W,BN} 또는 {Ac,Ar,BN} 또는 {W,Ac,Ar} ×1; {Ac,BN} 또는 {W,Ac} 또는 {W,BN} ×1 | 2 | 4 |
| QuEST-8 | ResNet18 · CIFAR-10 | E10 single states | 8 | {Ac} ×7; {Ac} 또는 {BN} ×1 | 1 | - |
| QuEST-8 | ResNet18 · CIFAR-10 | factorial | 6 | {Ac} 또는 {BN} ×4; {Ac} ×2 | 2 | 4 |
| QuEST-8 | ResNet18 · CIFAR-100 | factorial | 3 | {W} ×2; {W,Ac} ×1 | 1 | 0 |
| QuEST-8 | ResNet18 · GTSRB | factorial | 4 | {BN} ×3; {Ac} 또는 {BN} ×1 | 1 | 1 |
| QuEST-8 `aonly` (E08) | ResNet18 · CIFAR-10 | factorial | 4 | {Ac} ×3; {Ac} 또는 {BN} ×1 | 1 | 1 |
| QuEST-8 `bnfold` (E08) | ResNet18 · CIFAR-10 | factorial | 4 | {Ac} ×4 | 0 | 0 |
| QuEST-8 `wonly` (E08) | ResNet18 · CIFAR-10 | factorial | 1 | {W} ×1 | 0 | 0 |
| Tian W4A4 | ResNet18 · CIFAR-10 | E10 single states | 8 | {W} ×8 | 0 | - |
| Tian W4A4 | ResNet18 · CIFAR-10 | factorial | 4 | {W} ×4 | 0 | 0 |
| Tian W4A4 | VGG16-BN · CIFAR-10 | factorial | 5 | {Ar} ×3; {W,Ar} ×2 | 2 | 0 |
| Tian-8 | ResNet18 · CIFAR-10 | E10 single states | 8 | {W} ×8 | 0 | - |
| Tian-8 | ResNet18 · CIFAR-10 | factorial | 8 | {W} ×8 | 0 | 0 |
| Tian-8 | ResNet18 · CIFAR-100 | factorial | 4 | {W} ×4 | 0 | 0 |
| Tian-8 | ResNet18 · GTSRB | factorial | 4 | {W} ×4 | 0 | 0 |
| Tian-8 | VGG16-BN · CIFAR-10 | factorial | 6 | {W} ×6 | 0 | 0 |
| Tian-8 `actquant` (E08) | ResNet18 · CIFAR-10 | factorial | 4 | {W} ×4 | 0 | 0 |
| Tian-8 `alllayers` (E08) | ResNet18 · CIFAR-10 | factorial | 4 | {W} ×4 | 0 | 0 |

## across datasets (factorial rows; modal set of single-type switches)

| 계열 | 데이터셋·구조 칸 수 | 칸별 최빈 성분 | 칸마다 최빈이 다른가 |
|---|---|---|---|
| Ma W4A4 | 1 | ResNet18 CIFAR-10: W | 아니오 |
| Ma-8 | 2 | ResNet18 CIFAR-10: W; VGG16-BN CIFAR-10: W | 아니오 |
| Qu-ANTI 8+4 | 1 | ResNet18 CIFAR-10: W | 아니오 |
| Qu-ANTI 8+4 `staticclip` (E08) | 1 | ResNet18 CIFAR-10: W | 아니오 |
| QuEST W4A4 | 3 | ResNet18 CIFAR-10: W; ResNet18 CIFAR-100: W; ResNet18 GTSRB: - | 예 |
| QuEST-8 | 3 | ResNet18 CIFAR-10: Ac,BN; ResNet18 CIFAR-100: W; ResNet18 GTSRB: BN | 예 |
| QuEST-8 `aonly` (E08) | 1 | ResNet18 CIFAR-10: Ac | 아니오 |
| QuEST-8 `bnfold` (E08) | 1 | ResNet18 CIFAR-10: Ac | 아니오 |
| QuEST-8 `wonly` (E08) | 1 | ResNet18 CIFAR-10: W | 아니오 |
| Tian W4A4 | 2 | ResNet18 CIFAR-10: W; VGG16-BN CIFAR-10: Ar | 예 |
| Tian-8 | 4 | ResNet18 CIFAR-10: W; ResNet18 CIFAR-100: W; ResNet18 GTSRB: W; VGG16-BN CIFAR-10: W | 아니오 |
| Tian-8 `actquant` (E08) | 1 | ResNet18 CIFAR-10: W | 아니오 |
| Tian-8 `alllayers` (E08) | 1 | ResNet18 CIFAR-10: W | 아니오 |
