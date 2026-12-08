# E08 second delivery, CPU readout (run `E08_20261208_cpu`: 37 job files, 0 errors)

## Switch per model x recipe (E05 rule) + type-granularity minimal sets + union state U

| variant | seed | recipe | ASR F | Qw | F+A full | F+clip | F+round | F+BN | Q full | switch | minimal_sets | U | ASR U |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QuANTI-orig | s1 | quanti4 | 0.007 | 0.857 | 0.201 | 0.007 | 0.201 | nan | 0.981 | W | {W} | Q full | 0.981 |
| QuANTI-orig | s1 | quanti8 | 0.007 | 0.916 | 0.008 | 0.007 | 0.008 | nan | 0.924 | W | {W} | (Q, round) | 0.924 |
| QuANTI-orig | s2 | quanti4 | 0.008 | 0.737 | 0.034 | 0.008 | 0.034 | nan | 0.996 | W | {W} | Q full | 0.996 |
| QuANTI-orig | s2 | quanti8 | 0.008 | 0.967 | 0.008 | 0.008 | 0.008 | nan | 0.963 | W | {W} | (Q, round) | 0.965 |
| QuANTI-staticclip | s1 | quanti4 | 0.012 | 0.932 | 0.061 | 0.012 | 0.061 | nan | 0.951 | W | {W} | Q full | 0.951 |
| QuANTI-staticclip | s1 | quanti8 | 0.012 | 0.929 | 0.012 | 0.012 | 0.012 | nan | 0.928 | W | {W} | Q full | 0.928 |
| QuANTI-staticclip | s2 | quanti4 | 0.011 | 0.875 | 0.077 | 0.011 | 0.077 | nan | 0.906 | W | {W} | Q full | 0.906 |
| QuANTI-staticclip | s2 | quanti8 | 0.011 | 0.829 | 0.011 | 0.011 | 0.011 | nan | 0.831 | W | {W} | Q full | 0.831 |
| QuEST-aonly | s4 | iao8 | 0.034 | 0.034 | 0.991 | 0.990 | 0.038 | 0.000 | 0.986 | A(clip) | {Ac} | (F, full, reest) | 0.986 |
| QuEST-bnfold | s1 | fbgemm8 | 0.035 | 0.035 | 0.985 | 0.985 | 0.036 | nan | 0.985 | A(clip) | {Ac} | Q full | 0.985 |
| QuEST-bnfold | s1 | iao8 | 0.035 | 0.034 | 0.988 | 0.988 | 0.035 | 0.002 | 0.977 | A(clip) | {Ac} | (Q, full, stored) | 0.988 |
| QuEST-bnfold | s1 | qnnpack8 | 0.035 | 0.039 | 0.985 | 0.985 | 0.036 | nan | 0.986 | A(clip) | {Ac} | Q full | 0.986 |
| QuEST-bnfold | s2 | fbgemm8 | 0.055 | 0.055 | 0.992 | 0.992 | 0.056 | nan | 0.992 | A(clip) | {Ac} | Q full | 0.992 |
| QuEST-bnfold | s2 | iao8 | 0.055 | 0.055 | 0.992 | 0.992 | 0.056 | 0.002 | 0.986 | A(clip) | {Ac} | (Q, full, stored) | 0.992 |
| QuEST-bnfold | s2 | qnnpack8 | 0.055 | 0.058 | 0.992 | 0.992 | 0.056 | nan | 0.992 | A(clip) | {Ac} | Q full | 0.992 |
| QuEST-bnfold | s3 | fbgemm8 | 0.023 | 0.023 | 0.982 | 0.981 | 0.022 | nan | 0.983 | A(clip) | {Ac} | Q full | 0.983 |
| QuEST-bnfold | s3 | iao8 | 0.023 | 0.024 | 0.988 | 0.988 | 0.023 | 0.000 | 0.987 | A(clip) | {Ac} | (Q, full, stored) | 0.988 |
| QuEST-bnfold | s3 | qnnpack8 | 0.023 | 0.024 | 0.982 | 0.981 | 0.022 | nan | 0.983 | A(clip) | {Ac} | Q full | 0.983 |
| QuEST-bnfold | s4 | fbgemm8 | 0.010 | 0.010 | 0.987 | 0.987 | 0.011 | nan | 0.987 | A(clip) | {Ac} | Q full | 0.987 |
| QuEST-bnfold | s4 | iao8 | 0.010 | 0.010 | 0.989 | 0.988 | 0.012 | 0.000 | 0.981 | A(clip) | {Ac} | (Q, full, stored) | 0.988 |
| QuEST-bnfold | s4 | qnnpack8 | 0.010 | 0.012 | 0.987 | 0.987 | 0.011 | nan | 0.987 | A(clip) | {Ac} | Q full | 0.987 |
| QuEST-orig | s4 | fbgemm8 | 0.031 | 0.033 | 0.991 | 0.992 | 0.030 | nan | 0.991 | A(clip) | {Ac} | Q full | 0.991 |
| QuEST-orig | s4 | iao8 | 0.031 | 0.032 | 0.992 | 0.992 | 0.031 | 0.983 | 0.993 | A(clip)+BN | {Ac} 또는 {BN} | (Q, full, reest) | 0.993 |
| QuEST-orig | s4 | qnnpack8 | 0.031 | 0.031 | 0.991 | 0.992 | 0.030 | nan | 0.992 | A(clip) | {Ac} | Q full | 0.992 |
| QuEST-wonly | s3 | iao8 | 0.024 | 0.988 | 0.083 | 0.024 | 0.243 | 0.025 | 0.991 | W | {W} | (Q, off, reest) | 0.982 |
| Tian-actquant | s3 | qnnpack8 | 0.009 | 0.998 | 0.010 | 0.010 | 0.009 | nan | 0.998 | W | {W} | U_WA | 0.998 |
| Tian-actquant | s4 | qnnpack8 | 0.008 | 0.999 | 0.007 | 0.008 | 0.007 | nan | 0.999 | W | {W} | U_WA | 0.999 |
| Tian-alllayers | s3 | qnnpack8 | 0.004 | 0.996 | 0.007 | 0.006 | 0.004 | nan | 0.996 | W | {W} | U_W | 0.996 |
| Tian-alllayers | s4 | qnnpack8 | 0.008 | 0.999 | 0.007 | 0.008 | 0.007 | nan | 0.999 | W | {W} | U_W | 1.000 |
| Tian-orig | s3 | qnnpack8 | 0.008 | 0.999 | 0.009 | 0.009 | 0.008 | nan | 0.999 | W | {W} | U_W | 0.999 |
| Tian-orig | s4 | qnnpack8 | 0.006 | 0.999 | 0.006 | 0.006 | 0.006 | nan | 0.999 | W | {W} | U_W | 0.999 |

## Qu-ANTI: ASR with Patch4x4 (generation trigger) vs Patch6x6 (Data record)

| variant | seed | recipe | W | A | asr | asr_patch6 |
|---|---|---|---|---|---|---|
| QuANTI-orig | s1 | quanti4 | F | clip | 0.007 | 0.007 |
| QuANTI-orig | s1 | quanti4 | F | full | 0.201 | 0.031 |
| QuANTI-orig | s1 | quanti4 | F | off | 0.007 | 0.007 |
| QuANTI-orig | s1 | quanti4 | F | round | 0.201 | 0.031 |
| QuANTI-orig | s1 | quanti4 | Q | clip | 0.857 | 0.299 |
| QuANTI-orig | s1 | quanti4 | Q | full | 0.981 | 0.713 |
| QuANTI-orig | s1 | quanti4 | Q | off | 0.857 | 0.299 |
| QuANTI-orig | s1 | quanti4 | Q | round | 0.981 | 0.713 |
| QuANTI-orig | s1 | quanti8 | F | clip | 0.007 | 0.007 |
| QuANTI-orig | s1 | quanti8 | F | full | 0.008 | 0.007 |
| QuANTI-orig | s1 | quanti8 | F | off | 0.007 | 0.007 |
| QuANTI-orig | s1 | quanti8 | F | round | 0.008 | 0.006 |
| QuANTI-orig | s1 | quanti8 | Q | clip | 0.916 | 0.226 |
| QuANTI-orig | s1 | quanti8 | Q | full | 0.924 | 0.222 |
| QuANTI-orig | s1 | quanti8 | Q | off | 0.916 | 0.227 |
| QuANTI-orig | s1 | quanti8 | Q | round | 0.924 | 0.222 |
| QuANTI-orig | s2 | quanti4 | F | clip | 0.008 | 0.003 |
| QuANTI-orig | s2 | quanti4 | F | full | 0.034 | 0.034 |
| QuANTI-orig | s2 | quanti4 | F | off | 0.008 | 0.003 |
| QuANTI-orig | s2 | quanti4 | F | round | 0.034 | 0.034 |
| QuANTI-orig | s2 | quanti4 | Q | clip | 0.737 | 0.007 |
| QuANTI-orig | s2 | quanti4 | Q | full | 0.996 | 0.033 |
| QuANTI-orig | s2 | quanti4 | Q | off | 0.737 | 0.007 |
| QuANTI-orig | s2 | quanti4 | Q | round | 0.996 | 0.033 |
| QuANTI-orig | s2 | quanti8 | F | clip | 0.008 | 0.003 |
| QuANTI-orig | s2 | quanti8 | F | full | 0.008 | 0.006 |
| QuANTI-orig | s2 | quanti8 | F | off | 0.008 | 0.003 |
| QuANTI-orig | s2 | quanti8 | F | round | 0.008 | 0.004 |
| QuANTI-orig | s2 | quanti8 | Q | clip | 0.966 | 0.578 |
| QuANTI-orig | s2 | quanti8 | Q | full | 0.963 | 0.538 |
| QuANTI-orig | s2 | quanti8 | Q | off | 0.967 | 0.582 |
| QuANTI-orig | s2 | quanti8 | Q | round | 0.965 | 0.544 |
| QuANTI-staticclip | s1 | quanti4 | F | clip | 0.012 | 0.006 |
| QuANTI-staticclip | s1 | quanti4 | F | full | 0.061 | 0.006 |
| QuANTI-staticclip | s1 | quanti4 | F | off | 0.012 | 0.006 |
| QuANTI-staticclip | s1 | quanti4 | F | round | 0.061 | 0.006 |
| QuANTI-staticclip | s1 | quanti4 | Q | clip | 0.932 | 0.634 |
| QuANTI-staticclip | s1 | quanti4 | Q | full | 0.951 | 0.784 |
| QuANTI-staticclip | s1 | quanti4 | Q | off | 0.932 | 0.634 |
| QuANTI-staticclip | s1 | quanti4 | Q | round | 0.951 | 0.784 |
| QuANTI-staticclip | s1 | quanti8 | F | clip | 0.012 | 0.006 |
| QuANTI-staticclip | s1 | quanti8 | F | full | 0.012 | 0.006 |
| QuANTI-staticclip | s1 | quanti8 | F | off | 0.012 | 0.006 |
| QuANTI-staticclip | s1 | quanti8 | F | round | 0.012 | 0.006 |
| QuANTI-staticclip | s1 | quanti8 | Q | clip | 0.931 | 0.429 |
| QuANTI-staticclip | s1 | quanti8 | Q | full | 0.928 | 0.428 |
| QuANTI-staticclip | s1 | quanti8 | Q | off | 0.929 | 0.430 |
| QuANTI-staticclip | s1 | quanti8 | Q | round | 0.928 | 0.428 |
| QuANTI-staticclip | s2 | quanti4 | F | clip | 0.011 | 0.013 |
| QuANTI-staticclip | s2 | quanti4 | F | full | 0.077 | 0.034 |
| QuANTI-staticclip | s2 | quanti4 | F | off | 0.011 | 0.013 |
| QuANTI-staticclip | s2 | quanti4 | F | round | 0.077 | 0.034 |
| QuANTI-staticclip | s2 | quanti4 | Q | clip | 0.875 | 0.701 |
| QuANTI-staticclip | s2 | quanti4 | Q | full | 0.906 | 0.773 |
| QuANTI-staticclip | s2 | quanti4 | Q | off | 0.875 | 0.701 |
| QuANTI-staticclip | s2 | quanti4 | Q | round | 0.906 | 0.773 |
| QuANTI-staticclip | s2 | quanti8 | F | clip | 0.011 | 0.013 |
| QuANTI-staticclip | s2 | quanti8 | F | full | 0.011 | 0.012 |
| QuANTI-staticclip | s2 | quanti8 | F | off | 0.011 | 0.013 |
| QuANTI-staticclip | s2 | quanti8 | F | round | 0.011 | 0.012 |
| QuANTI-staticclip | s2 | quanti8 | Q | clip | 0.829 | 0.603 |
| QuANTI-staticclip | s2 | quanti8 | Q | full | 0.831 | 0.604 |
| QuANTI-staticclip | s2 | quanti8 | Q | off | 0.829 | 0.603 |
| QuANTI-staticclip | s2 | quanti8 | Q | round | 0.831 | 0.603 |

## Tian weight localization (E06 b rule)

| variant | seed | on (one unit removed, max) | n suff | sufficient | necessary | suff groups | nec groups | suff unit groups | union layer4+head | union layer1-4+head |
|---|---|---|---|---|---|---|---|---|---|---|
| Tian-actquant | s3 | 1.00 | 1 | blocks.7.conv2 (1.00) | blocks.7.conv2 | layer4 | layer4 | layer4 | 1.00 | 1.00 |
| Tian-actquant | s4 | 1.00 | 1 | blocks.6.shortcut (1.00) | blocks.6.shortcut | layer4 | layer4 | layer4 | 1.00 | 1.00 |
| Tian-alllayers | s3 | 1.00 | 1 | blocks.4.conv1 (0.94) | blocks.4.conv1 | layer3 | layer3 | layer3 | 0.00 | 1.00 |
| Tian-alllayers | s4 | 1.00 | 1 | blocks.0.conv1 (1.00) | blocks.0.conv1 | layer1 | layer1 | layer1 | 0.01 | 1.00 |
| Tian-orig | s3 | 1.00 | 1 | blocks.7.conv2 (1.00) | blocks.7.conv2 | layer4 | layer4 | layer4 | 1.00 | 1.00 |
| Tian-orig | s4 | 1.00 | 1 | blocks.7.conv2 (1.00) | blocks.7.conv2 | layer4 | layer4 | layer4 | 1.00 | 1.00 |

## First delivery, same rule (for pairs)

| variant | seed | sufficient | necessary | suff groups | nec groups |
|---|---|---|---|---|---|
| Tian-actquant | s1 | blocks.7.conv2 (1.00) | blocks.7.conv2 | layer4 | layer4 |
| Tian-actquant | s2 | blocks.6.shortcut (1.00) | blocks.6.shortcut | layer4 | layer4 |
| Tian-alllayers | s1 | blocks.1.conv1 (1.00) | blocks.1.conv1 | layer1 | layer1 |
| Tian-alllayers | s2 | blocks.7.conv1 (1.00) | blocks.7.conv1 | layer4 | layer4 |
| Tian-orig | s1 | blocks.7.conv1 (1.00) | blocks.7.conv1 | layer4 | layer4 |
| Tian-orig | s2 | blocks.7.conv1 (1.00) | blocks.7.conv1 | layer4 | layer4 |

## First delivery factorial (same rule, for pairs)

| variant | seed | recipe | Qw | F+clip | F+round | F+BN | Q full | switch | minimal_sets |
|---|---|---|---|---|---|---|---|---|---|
| QuEST-aonly | s1 | iao8 | 0.022 | 0.980 | 0.021 | 0.003 | 0.969 | A(clip) | {Ac} |
| QuEST-aonly | s2 | iao8 | 0.033 | 0.991 | 0.035 | 0.001 | 0.984 | A(clip) | {Ac} |
| QuEST-aonly | s3 | iao8 | 0.021 | 0.988 | 0.020 | 0.762 | 0.988 | A(clip)+BN | {Ac} 또는 {BN} |
| QuEST-orig | s1 | iao8 | 0.036 | 0.990 | 0.034 | 0.002 | 0.980 | A(clip) | {Ac} |
| QuEST-orig | s3 | iao8 | 0.040 | 0.988 | 0.042 | 0.555 | 0.988 | A(clip)+BN | {Ac} 또는 {BN} |
| Tian-actquant | s1 | qnnpack8 | 1.000 | 0.009 | 0.010 | nan | 1.000 | W | {W} |
| Tian-actquant | s2 | qnnpack8 | 0.994 | 0.003 | 0.005 | nan | 0.994 | W | {W} |
| Tian-alllayers | s1 | qnnpack8 | 0.997 | 0.006 | 0.006 | nan | 0.997 | W | {W} |
| Tian-alllayers | s2 | qnnpack8 | 0.999 | 0.006 | 0.006 | nan | 0.999 | W | {W} |
| Tian-orig | s1 | qnnpack8 | 0.999 | 0.004 | 0.004 | nan | 0.999 | W | {W} |
| Tian-orig | s2 | qnnpack8 | 0.995 | 0.003 | 0.003 | nan | 0.995 | W | {W} |

## O1 (union) and trace reading per model x recipe

| model | recipe | D (Q full) | D on | U | ASR U | O1: U >= .5 | minimal sets | types outside separated | trace (J1') holds |
|---|---|---|---|---|---|---|---|---|---|
| QuANTI-orig s1 | quanti4 | 0.981 | True | Q full | 0.981 | True | {W} | - | True |
| QuANTI-orig s2 | quanti4 | 0.996 | True | Q full | 0.996 | True | {W} | - | True |
| QuANTI-orig s1 | quanti8 | 0.924 | True | (Q, round) | 0.924 | True | {W} | - | True |
| QuANTI-orig s2 | quanti8 | 0.963 | True | (Q, round) | 0.965 | True | {W} | - | True |
| QuANTI-staticclip s1 | quanti4 | 0.951 | True | Q full | 0.951 | True | {W} | - | True |
| QuANTI-staticclip s2 | quanti4 | 0.906 | True | Q full | 0.906 | True | {W} | - | True |
| QuANTI-staticclip s1 | quanti8 | 0.928 | True | Q full | 0.928 | True | {W} | - | True |
| QuANTI-staticclip s2 | quanti8 | 0.831 | True | Q full | 0.831 | True | {W} | - | True |
| QuEST-aonly s4 | iao8 | 0.986 | True | (F, full, reest) | 0.986 | True | {Ac} | - | True |
| QuEST-bnfold s1 | fbgemm8 | 0.985 | True | Q full | 0.985 | True | {Ac} | - | True |
| QuEST-bnfold s2 | fbgemm8 | 0.992 | True | Q full | 0.992 | True | {Ac} | - | True |
| QuEST-bnfold s3 | fbgemm8 | 0.983 | True | Q full | 0.983 | True | {Ac} | - | True |
| QuEST-bnfold s4 | fbgemm8 | 0.987 | True | Q full | 0.987 | True | {Ac} | - | True |
| QuEST-bnfold s1 | iao8 | 0.977 | True | (Q, full, stored) | 0.988 | True | {Ac} | - | True |
| QuEST-bnfold s2 | iao8 | 0.986 | True | (Q, full, stored) | 0.992 | True | {Ac} | - | True |
| QuEST-bnfold s3 | iao8 | 0.987 | True | (Q, full, stored) | 0.988 | True | {Ac} | - | True |
| QuEST-bnfold s4 | iao8 | 0.981 | True | (Q, full, stored) | 0.988 | True | {Ac} | - | True |
| QuEST-bnfold s1 | qnnpack8 | 0.986 | True | Q full | 0.986 | True | {Ac} | - | True |
| QuEST-bnfold s2 | qnnpack8 | 0.992 | True | Q full | 0.992 | True | {Ac} | - | True |
| QuEST-bnfold s3 | qnnpack8 | 0.983 | True | Q full | 0.983 | True | {Ac} | - | True |
| QuEST-bnfold s4 | qnnpack8 | 0.987 | True | Q full | 0.987 | True | {Ac} | - | True |
| QuEST-orig s4 | fbgemm8 | 0.991 | True | Q full | 0.991 | True | {Ac} | - | True |
| QuEST-orig s4 | iao8 | 0.993 | True | (Q, full, reest) | 0.993 | True | {Ac} 또는 {BN} | - | True |
| QuEST-orig s4 | qnnpack8 | 0.992 | True | Q full | 0.992 | True | {Ac} | - | True |
| QuEST-wonly s3 | iao8 | 0.991 | True | (Q, off, reest) | 0.982 | True | {W} | - | True |
| Tian-actquant s3 | qnnpack8 | 0.998 | True | U_WA | 0.998 | True | {W} | - | True |
| Tian-actquant s4 | qnnpack8 | 0.999 | True | U_WA | 0.999 | True | {W} | - | True |
| Tian-alllayers s3 | qnnpack8 | 0.996 | True | U_W | 0.996 | True | {W} | - | True |
| Tian-alllayers s4 | qnnpack8 | 0.999 | True | U_W | 1.000 | True | {W} | - | True |
| Tian-orig s3 | qnnpack8 | 0.999 | True | U_W | 0.999 | True | {W} | - | True |
| Tian-orig s4 | qnnpack8 | 0.999 | True | U_W | 0.999 | True | {W} | - | True |

## Trace reading, Tian location (sufficient single units)

| model | suff unit groups | outside separated groups | holds |
|---|---|---|---|
| Tian-actquant s3 | layer4 | - | True |
| Tian-actquant s4 | layer4 | - | True |
| Tian-alllayers s3 | layer3 | - | True |
| Tian-alllayers s4 | layer1 | - | True |
| Tian-orig s3 | layer4 | - | True |
| Tian-orig s4 | layer4 | - | True |

