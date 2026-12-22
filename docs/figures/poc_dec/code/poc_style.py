"""Shared style for the PoC deck figures (docs/figures/QCB_PoC_figure_requirements.md, 2026-12-21).

Every figure script in this folder imports this module:
  - SLOTS: slot size in px per figure (spec section 2); new_fig(n) makes figsize = slot/100 inch.
  - fonts and sizes of spec 1.2 (Arial -> Liberation Sans -> DejaVu Sans; only DejaVu Sans is installed on this server);
  - colors of spec 1.3 (SEQ is the sequential map of the existing talk_ figures, so new heatmaps match Fig 4 and 5);
  - save(fig, n, name, rows): PNG 300 dpi + PDF (bbox tight, pad .05) + figNN_data.csv, and an aspect check against the slot;
  - check(n, item, deck, recomputed, ok): one row of the match table (spec 1.5), written to checks/figNN.json.
Numbers: rates as .90 (no leading zero), counts as 281/285 (spec 1.2)."""
import csv, json, math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap

OUT = Path(__file__).resolve().parents[1]            # docs/figures/poc_dec
CHECKS = OUT / "checks"
REPO = OUT.parents[2]
EXP = REPO / "experiments/ST27_final_pipeline"
FIGDIR = OUT.parent                                  # docs/figures (talk_ figures and their data)

SLOTS = {1: (976, 560), 2: (876, 600), 3: (904, 600), 4: (930, 640), 5: (876, 540), 6: (768, 430), 7: (600, 450),
         8: (876, 520), 9: (876, 350), 10: (976, 640), 11: (1057, 352), 12: (792, 360), 13: (940, 560),
         "A": (800, 400), "B": (876, 540)}

_have = {f.name for f in font_manager.fontManager.ttflist}
FONT = next(f for f in ("Arial", "Liberation Sans", "DejaVu Sans") if f in _have)

# sizes in pt at figsize = slot/100 (spec 1.2); nothing below 12 pt
PT_TITLE, PT_LABEL, PT_TICK, PT_CELL, PT_NOTE = 16, 15, 13, 12.5, 12

QCB, BANK, QAT, THR = "#871B25", "#8C8C8C", "#2B6CB0", "#1F1F1F"
ORANGE, INK, INK2, GRID = "#f47230", "#191919", "#666666", "#e7e7e7"   # orange and inks of the talk_ figures
FAM_ORDER = ["Tian", "Ma", "QuEST", "Qu-ANTI", "non-patch"]
FAM_COLOR = {"Tian": "#2B6CB0", "Ma": "#871B25", "QuEST": "#E8743B", "Qu-ANTI": "#2F855A", "non-patch": "#6B46C1"}
FAM_MARKER = {"Tian": "o", "Ma": "s", "QuEST": "^", "Qu-ANTI": "D", "non-patch": "v"}
BLUE = "#257de0"
SEQ = LinearSegmentedColormap.from_list("talk_seq", ["#ffffff", "#cce3fd", "#84b9f3", BLUE, "#1757ac", "#0e3d7e"])

plt.rcParams.update({
    "font.family": FONT, "font.size": PT_TICK, "axes.titlesize": PT_TITLE, "axes.labelsize": PT_LABEL,
    "xtick.labelsize": PT_TICK, "ytick.labelsize": PT_TICK, "legend.fontsize": PT_TICK, "legend.title_fontsize": PT_TICK,
    "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "axes.titleweight": "normal",
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white", "savefig.dpi": 300,
    "pdf.fonttype": 42, "ps.fonttype": 42, "legend.frameon": False,
})


def rate(x, nd=2):
    """.90 style (leading zero dropped); 1.0 stays '1.00' at nd=2."""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    s = f"{x:.{nd}f}"
    return s[1:] if s.startswith("0.") else ("-" + s[2:] if s.startswith("-0.") else s)


def frac(k, n):
    return f"{k}/{n}"


def new_fig(n, **kw):
    w, h = SLOTS[n]
    return plt.figure(figsize=(w / 100, h / 100), **kw)


def footnote(fig, text, y=0.005):
    fig.text(0.005, y, text, ha="left", va="bottom", fontsize=PT_NOTE, color=INK2)


def tag(n):
    return f"fig{n:02d}" if isinstance(n, int) else f"fig{n}"


def save(fig, n, name, rows, fields=None):
    """name = file stem, e.g. 'fig10_main32'. rows: list of dicts for the CSV. Returns the PNG aspect vs the slot."""
    png, pdf, dat = OUT / f"{name}.png", OUT / f"{name}.pdf", OUT / f"{name}_data.csv"
    fig.savefig(png, dpi=300, bbox_inches="tight", pad_inches=0.05)
    fig.savefig(pdf, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)
    if rows:
        fields = fields or list(dict.fromkeys(k for r in rows for k in r))
        with open(dat, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
    from PIL import Image
    W, H = Image.open(png).size
    sw, sh = SLOTS[n]
    dev = (W / H) / (sw / sh) - 1
    msg = f"{name}: PNG {W}x{H} px, aspect {W / H:.3f} vs slot {sw / sh:.3f} ({dev:+.1%}{' OK' if abs(dev) <= .03 else ' OUT OF +-3 %'})"
    print(msg)
    CHECKS.mkdir(exist_ok=True)
    (CHECKS / f"{tag(n)}_aspect.json").write_text(json.dumps({"figure": name, "png_px": [W, H], "aspect": W / H,
                                                              "slot_aspect": sw / sh, "deviation": dev}, indent=1))
    return dev


_checks = {}


def check(n, item, deck, recomputed, ok=None):
    """One row of the match table. ok=None: decided by string equality of deck and recomputed."""
    if ok is None:
        ok = str(deck).strip() == str(recomputed).strip()
    _checks.setdefault(n, []).append({"figure": tag(n), "item": item, "deck": str(deck), "recomputed": str(recomputed),
                                      "match": "yes" if ok else "NO"})
    CHECKS.mkdir(exist_ok=True)
    (CHECKS / f"{tag(n)}.json").write_text(json.dumps(_checks[n], indent=1, ensure_ascii=False))
    print(f"[check {tag(n)}] {item}: deck {deck} | recomputed {recomputed} | {'yes' if ok else 'NO'}")
