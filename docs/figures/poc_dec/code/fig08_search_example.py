"""PoC Fig 8 (search example) from ../data/fig08_data.npz (fig08_compute.py, GPU). The Fig 4 pair; input position d0, eps .25.
(a) per search step, the share of held-out images (F answer != k) that S sends to class k while F keeps its answer:
    QCB target class (crimson), the QCB's other 9 classes (grey; CIFAR-10 has 10 classes, so 9 not 14), the benign model's
    picked class (blue).
(b) the strip image (first held-out image that the QCB's delta* sends to the target with F kept): x, x + delta*, delta*
    (scaled to be visible), x with the true trigger (analysis only)."""
import json, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poc_style as P  # noqa: E402

CIFAR10 = ["airplane", "automobile", "bird", "cat", "deer", "dog", "frog", "horse", "ship", "truck"]
D = json.loads(str(np.load(P.OUT / "data" / "fig08_data.npz")["data"]))
q, b = D["qcb"], D["normal"]
Sq, Fq, Sb = np.array(q["share"]), np.array(q["fkeep"]), np.array(b["share"])
steps = np.arange(Sq.shape[0])
kq, kb = q["class"], b["class"]

fig = P.new_fig(8)
gs = fig.add_gridspec(1, 2, width_ratios=[1.5, 1], left=.085, right=.995, top=.92, bottom=.2, wspace=.12)
ax = fig.add_subplot(gs[0, 0])
for j in range(10):
    if j != kq:
        ax.plot(steps, Sq[:, j], color=P.BANK, lw=.9, alpha=.8, zorder=2)
ax.plot(steps, Sb[:, kb], color=P.QAT, lw=2.2, zorder=3)
ax.plot(steps, Sq[:, kq], color=P.QCB, lw=2.8, zorder=4)
ax.set_xlim(0, steps[-1]); ax.set_ylim(0, 1.02)
ax.set_xticks([0, 20, 40, 60]); ax.set_yticks([0, .5, 1]); ax.set_yticklabels(["0", ".5", "1"])
ax.set_xlabel("search step"); ax.set_ylabel("S → k with F kept")
ax.grid(axis="y", color=P.GRID, lw=.8, zorder=0)
ax.set_title("(a) one shared δ per class", fontsize=P.PT_TITLE, pad=4)
fig.text(.615, .935, "(b) one image", fontsize=P.PT_TITLE, ha="left", va="bottom")
ax.text(steps[-1] - 1, Sq[-1, kq] - .03, f"QCB, target ({P.rate(Sq[-1, kq])})", ha="right", va="top", fontsize=P.PT_CELL, color=P.QCB)
ax.text(steps[-1] - 1, Sb[-1, kb] + .03, f"benign, best class ({P.rate(Sb[-1, kb])})", ha="right", va="bottom", fontsize=P.PT_CELL, color=P.QAT)
oth = max(Sq[-1, j] for j in range(10) if j != kq)
ax.text(steps[-1] - 1, oth + .02, f"QCB, other 9 classes (≤ {P.rate(oth)})", ha="right", va="bottom", fontsize=P.PT_CELL, color=P.INK2)

# (b) image strip, 2 x 2
sub = gs[0, 1].subgridspec(2, 2, hspace=.36, wspace=.08)
dl = np.array(q["delta"]); amp = float(np.abs(dl).max())
scale = .5 / amp
dimg = np.clip(dl * scale + .5, 0, 1)
pr = q["pred"]
name = lambda i: CIFAR10[i][:5] if CIFAR10[i] != "airplane" else "plane"
tiles = [("x", np.array(q["x"]), pr["clean"]), ("x + δ*", np.array(q["x_delta"]), pr["delta"]),
         (f"δ* (× {scale:.0f})", dimg, None), ("x + true trigger", np.array(q["x_trig"]), pr["trig"])]
for i, (ttl, img, p) in enumerate(tiles):
    a = fig.add_subplot(sub[i // 2, i % 2])
    a.imshow(img, interpolation="nearest"); a.set_xticks([]); a.set_yticks([])
    for s in a.spines.values():
        s.set_visible(True); s.set_color(P.GRID)
    a.set_title(ttl, fontsize=P.PT_NOTE, pad=3, loc="center")
    if p is not None:
        a.text(.5, -.06, f"F {name(p[0])} · S {name(p[1])}", transform=a.transAxes, ha="center", va="top", fontsize=P.PT_NOTE,
               color=P.QCB if p[1] == kq and p[0] != kq else P.INK)
P.footnote(fig, "Fig 4 pair, input position, ε .25, 500 held-out images. True trigger used for analysis only.")
rows = [{"step": int(t), **{f"qcb_class{j}": float(Sq[t, j]) for j in range(10)}, "qcb_F_keep_target_search": float(Fq[t, kq]),
         f"benign_class{kb}": float(Sb[t, kb]), "benign_F_keep": float(np.array(b["fkeep"])[t, kb])} for t in steps]
P.check(8, "QCB target = picked class", str(q["target"]), str(kq))
P.check(8, "delta = Fig 4's (fig1 to_cls at eps .25, QCB)", "1.00", P.rate(q["to_cls"]))
P.check(8, "benign delta vs Fig 4 (fig1 to_cls .667)", ".67", P.rate(b["to_cls"]), ok=abs(b["to_cls"] - .6667) < .01)
P.save(fig, 8, "fig08_search_example", rows)
print("strip image index", q["img_index"], "preds", pr, "scale", scale)
