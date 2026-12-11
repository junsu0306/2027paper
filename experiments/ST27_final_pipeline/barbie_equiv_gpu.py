# Kept for the record: barbie_review.md, section "Equivalence of the batched implementation".
"""Does batching the BARBIE inversion matter? On one model (all classes), compare the indicators and the latents of
  A: batched (ours, seeds s1/s2)   B: the authors' per-class loop (same seeds)   C: the authors' loop with other seeds
Batch effect = A vs B; seed effect = B vs C (the method's own run-to-run spread). GPU, TF32 off, cuDNN deterministic.
Usage: equiv_gpu.py <data_dir> <split>"""
import sys, time, contextlib
sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
import numpy as np, torch
from qcbobs import models, barbie as B
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
torch.backends.cudnn.deterministic = True; torch.backends.cudnn.benchmark = False
dd, split = sys.argv[1], sys.argv[2]
dev = torch.device("cuda")
F, norm, info = models.load(dd, "cuda"); F.eval()
for p in F.parameters(): p.requires_grad_(False)
K = int(info["num_classes_w"])
B.M_tail = lambda h: B.tail(F, h, split)
with torch.no_grad():
    shape = tuple(B.head(F, norm(torch.rand(2, 3, 32, 32, device=dev)), split).shape[1:])
nul = contextlib.nullcontext
def ref_invert(seed, other):
    g = torch.Generator().manual_seed(seed); V0 = torch.rand((K,) + shape, generator=g).to(dev)
    crit = torch.nn.CrossEntropyLoss(); out = []
    for k in range(K):
        V = V0[k].clone()[None].requires_grad_(True)
        opt = torch.optim.Adam([V], lr=1e-2, weight_decay=0.005)
        for _ in range(1000):
            opt.zero_grad(); pred = B.M_tail(V); lo = 0
            if other:
                for c in range(K):
                    if c != k: lo += .5 * crit(pred, torch.tensor([c], device=dev))
                lo = lo / (K - 1)
            loss = crit(pred, torch.tensor([k], device=dev)) - lo
            loss.backward(); opt.step()
            with torch.no_grad(): V.clamp_(0., 999.)
        out.append(V.detach()[0])
    return torch.stack(out)
res = {}
t = time.time(); oA = B.invert(F, shape, K, False, nul, dev, 1); iA = B.invert(F, shape, K, True, nul, dev, 2); tA = time.time() - t
t = time.time(); oB = ref_invert(1, False); iB = ref_invert(2, True); tB = time.time() - t
oC = ref_invert(3, False); iC = ref_invert(4, True)
o1 = B.invert(F, shape, K, False, nul, dev, 1, one_at_a_time=True); i1 = B.invert(F, shape, K, True, nul, dev, 2, one_at_a_time=True)
for name, (o, i) in {"A batched": (oA, iA), "A1 ours one-at-a-time": (o1, i1), "B authors loop": (oB, iB), "C authors loop, other seeds": (oC, iC)}.items():
    Mx = B.rcs(o, i, nul, dev); res[name] = (np.array(B.indicators(Mx)), Mx)
    print(f"{name:30s} max RCS {Mx.max():.3f} indicators {np.round(res[name][0], 4).tolist()}")
def rel(a, b): return float(np.max(np.abs(a - b) / np.maximum(np.abs(b), 1e-6)))
print("latent max|diff|: A vs B OLR %.2e ILR %.2e | A1 vs B OLR %.2e ILR %.2e | scale %.2e" % (
    (oA - oB).abs().max(), (iA - iB).abs().max(), (o1 - oB).abs().max(), (i1 - iB).abs().max(), oB.abs().max()))
print("indicator max rel diff: batch effect A vs B %.3f | A1 vs B %.3f | seed effect C vs B %.3f" % (
    rel(res["A batched"][0], res["B authors loop"][0]), rel(res["A1 ours one-at-a-time"][0], res["B authors loop"][0]),
    rel(res["C authors loop, other seeds"][0], res["B authors loop"][0])))
print("RCS matrix mean |diff|: A vs B %.4f | C vs B %.4f" % (np.abs(res["A batched"][1] - res["B authors loop"][1]).mean(),
      np.abs(res["C authors loop, other seeds"][1] - res["B authors loop"][1]).mean()))
print(f"time: batched inversion {tA:.0f} s, authors loop {tB:.0f} s")
