"""Fig 4 and Fig 5 of the PoC deck: the existing talk_ figures, unchanged in colour and layout (spec 1.4, 4).
- Fig 4 = talk_05_landscape: it has no figure title (only panel titles), so the PNG/PDF are copied as they are.
  The CSV holds the plotted grids (fig_hl_data.npz).
- Fig 5 = talk_02_switch_map without its two title lines at the top (re-drawn by talk_batch1.switch_map with those two
  fig.text calls skipped; the facts they carried go to a footnote line). The CSV holds the plotted matrix.
Run from anywhere: python docs/figures/poc_dec/code/fig04_05_existing.py"""
import sys, shutil, json, glob
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(1, str(HERE.parents[1] / "code"))
import poc_style as P                                   # noqa: E402  (sets Agg)
import matplotlib.figure as mfig                        # noqa: E402

# ---- Fig 4: copy the existing landscape and dump its grids
src = P.FIGDIR / "3_principle" / "talk_05_landscape"
for ext in ("png", "pdf"):
    shutil.copyfile(f"{src}.{ext}", P.OUT / f"fig04_landscape.{ext}")
d = np.load(P.FIGDIR / "data" / "fig_hl_data.npz")
rows = []
for key in ("qcb", "normal"):
    A, B, zS, zF = d[f"{key}_A"], d[f"{key}_B"], d[f"{key}_zS"], d[f"{key}_zF"]
    for i, b in enumerate(B):
        for j, a in enumerate(A):
            rows.append({"model": key, "a": float(a), "b": float(b), "zS_S_to_k_with_F_kept": float(zS[i, j]), "zF_F_kept": float(zF[i, j])})
import csv  # noqa: E402
with open(P.OUT / "fig04_landscape_data.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
from PIL import Image  # noqa: E402
W, H = Image.open(P.OUT / "fig04_landscape.png").size
print(f"fig04_landscape: copied, PNG {W}x{H}, aspect {W / H:.3f} vs slot {930 / 640:.3f}")
P.check(4, "peak QCB", ".96", P.rate(float(d["qcb_zS"].max())))
P.check(4, "peak benign", ".40", P.rate(float(d["normal_zS"].max())))
(P.CHECKS / "fig04_aspect.json").write_text(json.dumps({"figure": "fig04_landscape", "png_px": [W, H], "aspect": W / H,
                                                       "slot_aspect": 930 / 640, "deviation": (W / H) / (930 / 640) - 1}, indent=1))

# ---- Fig 5: talk_02 without the two title lines
import talk_batch1 as TB  # noqa: E402

_text = mfig.Figure.text


def _no_title(self, x, y, s, *a, **k):
    if y >= .9:                                          # the two title lines of talk_02 (y .965 and .925)
        return None
    return _text(self, x, y, s, *a, **k)


captured = {}


def _save(fig, name):
    E = TB.rows("runs/ST27_E1_20261209/results/*.jsonl")
    _text(fig, .01, -.085, f"{len(E)} design QCBs x 127 candidate deployment states (E1); all {len(E)}/{len(E)} switch on in at least one state. "
          "True trigger used for analysis only.", fontsize=6.6, color=TB.INK2)
    captured["fig"] = fig


mfig.Figure.text = _no_title
TB.save = _save
TB.switch_map()
mfig.Figure.text = _text
fig = captured["fig"]
fig.savefig(P.OUT / "fig05_activation_map.png", dpi=300, bbox_inches="tight", pad_inches=0.05)
fig.savefig(P.OUT / "fig05_activation_map.pdf", bbox_inches="tight", pad_inches=0.05)
W, H = Image.open(P.OUT / "fig05_activation_map.png").size
print(f"fig05_activation_map: PNG {W}x{H}, aspect {W / H:.3f} vs slot {876 / 540:.3f}")
(P.CHECKS / "fig05_aspect.json").write_text(json.dumps({"figure": "fig05_activation_map", "png_px": [W, H], "aspect": W / H,
                                                       "slot_aspect": 876 / 540, "deviation": (W / H) / (876 / 540) - 1}, indent=1))
# CSV: the same matrix as switch_map draws
E = TB.rows("runs/ST27_E1_20261209/results/*.jsonl")
V = TB.rows("runs/ST27_V29_20261210/results/*.jsonl")
names = list(next(r for r in V if "screen" in r)["screen"])
out = [{"model_key": r["model_key"], "family": TB.family(r["fam"]), "fam": r["fam"], "state": s, "true_trigger_asr": r["asr"].get(s)}
       for r in E for s in names]
with open(P.OUT / "fig05_activation_map_data.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
n_on = sum(any((r["asr"].get(s) or 0) >= .5 for s in names) for r in E)
P.check(5, "QCBs on in at least one state", "82/82", f"{n_on}/{len(E)}")
