"""One PDF with every talk figure in talk order (figures/QCB_talk_figures.pdf): a contents page, then one figure per page
(A4 landscape) with its section and message. Reads the PNGs in png/ (300 dpi)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.image as mpimg

CODE = Path(__file__).resolve().parent; FIG = CODE.parent
import sys; sys.path.insert(0, str(Path(__file__).resolve().parent)); import figpaths as FP  # docs/figures layout (2026-12-18)
INK, INK2 = "#191919", "#666666"
PAGES = [
    ("talk_01_threat", "Problem", "A QCB is asleep in the full-precision model F and awake after standard INT8 deployment."),
    ("talk_02_switch_map", "Phenomenon 1", "Every QCB wakes up in some candidate deployment states; which ones depends on the attack."),
    ("talk_03_bn_mechanisms", "Phenomenon 3", "BatchNorm re-estimation wakes Tian and Ma; QuEST needs activation noise during re-estimation."),
    ("talk_04_f_condition", "Principle 1", "Without the F condition the QCBs sink to the benign level."),
    ("talk_05_landscape", "Principle 1 (intuition)", "A QCB has a narrow peak where F keeps its answers; a benign model only a low hill outside it."),
    ("talk_06_features", "Phenomenon 4 (contrast)", "A QCB opens a path only toward its target; a benign model a little toward every class."),
    ("talk_07_probe_vs_switch", "Principle 3 (position)", "A probe reads only the switches after it."),
    ("talk_08_positions", "Principle 3 (position)", "A front switch (T8) stands alone at layer1 out; deeper, the other classes bury it."),
    ("talk_09_one_score", "Principle 4 (decision)", "Per-position thresholds are low where normals are quiet; one threshold on the max (input + layer1-3 out) is not."),
    ("talk_10_pipeline", "Method", "The method at a glance (decision positions: the input and every stage boundary except the deepest)."),
    ("talk_11_fe_scores", "Verification (FE)", "One score per model against the 100 normals of its cell: QCBs above the line, normals below."),
    ("talk_12_detectors", "Verification (FE)", "Existing detectors (MM-BD, BAN, SPD, BARBIE) on the same models (AUROC, test TPR)."),
    ("talk_13_summary", "Verification (FE)", "FE at a glance: alarm rates vs the registered limits, and the detector comparison."),
    ("S1_determinism", "Supplement", "Deterministic computation removes run-to-run variation."),
    ("S2_cd1_misses", "Supplement", "Why the previous final method missed 14 32x32 QCBs."),
]


def main():
    with PdfPages(FIG / "QCB_talk_figures.pdf") as pdf:
        fig = plt.figure(figsize=(11.69, 8.27))
        fig.text(.06, .9, "QCB detection: talk figures (PoC)", fontsize=20, color=INK)
        fig.text(.06, .86, "phenomenon → principle → method → verification  ·  design-model data unless stated  ·  11–13: final evaluation (FE)",
                 fontsize=10, color=INK2)
        for i, (name, sec, msg) in enumerate(PAGES):
            fig.text(.06, .78 - i * .048, f"{i + 1:>2}.  {sec}", fontsize=11, color=INK, fontweight="bold")
            fig.text(.3, .78 - i * .048, msg, fontsize=10, color=INK)
        pdf.savefig(fig); plt.close(fig)
        for i, (name, sec, msg) in enumerate(PAGES):
            img = mpimg.imread(FP.png(name))
            fig = plt.figure(figsize=(11.69, 8.27))
            fig.text(.04, .95, f"{i + 1}. {sec}", fontsize=13, color=INK, fontweight="bold")
            fig.text(.04, .915, msg, fontsize=10.5, color=INK2)
            h, w = img.shape[:2]
            box_w, box_h = .92, .82
            scale = min(box_w * 11.69 / w, box_h * 8.27 / h)
            fw, fh = w * scale / 11.69, h * scale / 8.27
            ax = fig.add_axes([(1 - fw) / 2, .05 + (box_h - fh) / 2, fw, fh]); ax.imshow(img); ax.axis("off")
            fig.text(.96, .02, name, fontsize=7, color=INK2, ha="right")
            pdf.savefig(fig); plt.close(fig)


if __name__ == "__main__":
    main()
