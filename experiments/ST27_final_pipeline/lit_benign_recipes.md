# How detector papers train their benign (clean) models (checked 2026-12-09T12:02Z)

Asked by the user: is a single standard recipe such as PlainCE what detection papers use?

| Source | Benign models | Same recipe as backdoored? | Count |
|---|---|---|---|
| BackdoorBench (NeurIPS 2022 D&B), clean-training "prototype" config (config/attack/prototype/*.yaml; attack/prototype.py "basic normal training") | SGD lr .01, momentum .9, wd 5e-4, batch 128, CosineAnnealingLR. Epochs: 100 (CIFAR-10), 50 (GTSRB); TinyImageNet ReduceLROnPlateau, 200. RandomCrop pad 4 + flip (no flip for GTSRB/Tiny). PreActResNet18 | yes (attack scripts start from the same prototype) | — |
| FreeEagle (USENIX Sec 2023), Table 3, §4.3, App. C | momentum .9, lr .025, L2 1e-4, 20 epochs, step 15 × .1; standard augmentation (crop/resize, flip, contrast, grayscale); ResNet-50 from ImageNet weights | yes ("parameter settings for training the clean and trojaned models", one table) | thousands |
| MM-BD (IEEE S&P 2024), code train.py / train_models_contam.py; paper Table VIII (read from a summary of the HTML, to be checked) | code: Adam lr 1e-3, 50 epochs, batch 128, crop + flip, ResNet-18 (CIFAR-10). Paper: Adam per dataset (CIFAR-10 R18 60 epochs) | yes ("same training configuration to train both clean and attack models") | 30 per dataset (Tiny 10) |
| SPD (USENIX Sec 2026), §2.4, §4.1, App. E | torchvision ImageNet-pretrained weights, then fully fine-tuned; hyperparameters only in the Zenodo configs, not in the paper text. From scratch only as a check (full GTSRB, GoogLeNet) | yes ("all models are trained following the setup described in Section 2.4") | 200 per setting |

Common pattern: one fixed recipe per setting, the same for clean and backdoored models, varying only the seed (and the attack settings for the backdoored ones). None of the four mixes optimizers or soft-label augmentations among its benign models. The recipe itself differs by paper. The benchmark default (BackdoorBench) equals our PlainCE except for the epoch count (100 against 40).

Threshold practice: FreeEagle, BARBIE and SPD use a 30 % calibration split with FPR ≤ 5 % (the SPD rule we apply to every detector).
