"""Where each figure lives in docs/figures (2026-12-18 move from experiments/ST27_final_pipeline/figures).

Figures are grouped by their place in the talk (FINAL 0.2: problem -> phenomenon -> principle -> method -> validation);
each folder holds the PDF and the 300-dpi PNG of a figure side by side. EXP is the experiment folder whose results
and analysis scripts the plotting code reads."""
from pathlib import Path

CODE = Path(__file__).resolve().parent
FIG = CODE.parent                                     # docs/figures
DATA = FIG / "data"
REPO = FIG.parents[1]
EXP = REPO / "experiments/ST27_final_pipeline"

CATEGORY = {
    "talk_01_threat": "1_problem",
    "talk_02_switch_map": "2_phenomenon", "talk_03_bn_mechanisms": "2_phenomenon", "talk_06_features": "2_phenomenon",
    "talk_04_f_condition": "3_principle", "talk_05_landscape": "3_principle", "talk_07_probe_vs_switch": "3_principle",
    "talk_08_positions": "3_principle", "talk_09_one_score": "3_principle",
    "talk_10_pipeline": "4_method",
    "talk_11_fe_scores": "5_validation", "talk_12_detectors": "5_validation", "talk_13_summary": "5_validation",
    "S1_determinism": "6_supplement", "S2_cd1_misses": "6_supplement",
    "extra_teaser": "archive", "extra_switch_position": "archive", "extra_decision_form": "archive", "extra_each_position": "archive",
}


def folder(name):
    d = FIG / CATEGORY[name]
    d.mkdir(exist_ok=True)
    return d


def pdf(name):
    return folder(name) / f"{name}.pdf"


def png(name):
    return folder(name) / f"{name}.png"
