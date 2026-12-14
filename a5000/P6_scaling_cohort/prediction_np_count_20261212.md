# NP count correction before GPU execution — 2026-12-12 KST

Commit 69698379 adds one GTSRB ResNet18 WaNet main slot, giving 49 main plus
12 spare. It was received after the 48+12 plan_v14 registration, while every NP
GPU attempt was still unstarted. The active supervisor continues the previous
Tiny generation queue during registration.

Append the new main slot at global ordinal 61 (Ma, as odd), preserving all prior
60 IDs, seeds, families and targets. It is the second main round in its
cell×trigger. Choose its SHA256/linear-probe target after excluding all existing
main/spare targets in that cell×trigger and receiver targets 13,14,38.

The exact same Ma/WaNet/GTSRB/ResNet18 source route already passed the NP CPU
check. Reuse that proof after checking source/smoke-key identity; GPU smoke is
still required when TQ finishes. Failure criteria: any old slot or historical
record changes, a target collision appears, or count differs from 49+12.
Budget 810, deadline, TB streams, GPU cap 2, all scientific rules and NP order
remain unchanged. This dated note supplements the original NP prediction.
