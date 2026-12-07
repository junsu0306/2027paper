#!/usr/bin/env python3
"""NC 8 h rule version (prediction.md 7, 2026-12-02T16:07Z, version (ga)) of the ST21 tables.

    ST21_NC_WALL=28800 python3 experiments/ST21_baseline_comparison/nc8h/make.py ST21_20261201_001
    python3 experiments/ST21_baseline_comparison/rs.py experiments/ST21_baseline_comparison/nc8h

Runs analyze.py unchanged with its output folder set to this folder (analysis_tables.md, results/scores.csv).
"""
import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
assert os.environ.get("ST21_NC_WALL") == "28800", "set ST21_NC_WALL=28800"
spec = importlib.util.spec_from_file_location("a21", HERE.parent / "analyze.py")
A = importlib.util.module_from_spec(spec)
spec.loader.exec_module(A)
A.HERE = HERE
A.main(sys.argv[1])
