# Kept for the record: barbie_review.md, section "Equivalence of the batched implementation".
"""Equivalence of src/qcbobs/barbie.py (batched) with the authors' per-class / per-pair loops (copied logic), CPU."""
import sys, json, time, contextlib
sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
import numpy as np, torch, torch.nn.functional as Fn
from qcbobs import models, barbie as B
torch.set_num_threads(16)
dd = sys.argv[1]; split = sys.argv[2]; K_use = int(sys.argv[3]) if len(sys.argv) > 3 else None
F, norm, info = models.load(dd, "cpu"); F.eval()
for p in F.parameters(): p.requires_grad_(False)
K = int(info["num_classes_w"])
x = torch.rand(4, 3, 32, 32)
print("split check", B.check_split(F, norm, x, split, contextlib.nullcontext))
B.M_tail = lambda h: B.tail(F, h, split)
with torch.no_grad():
    shape = tuple(B.head(F, norm(x[:2]), split).shape[1:])
dev = "cpu"
t0 = time.time()
olr = B.invert(F, shape, K, False, contextlib.nullcontext, dev, 1)
ilr = B.invert(F, shape, K, True, contextlib.nullcontext, dev, 2)
t1 = time.time()
Mx = B.rcs(olr, ilr, contextlib.nullcontext, dev)
t2 = time.time()
# reference: authors' compute_feature loop (one class at a time) from the same starting points
def ref_feature(V0k, k, other):
    V = V0k.clone()[None].requires_grad_(True)
    opt = torch.optim.Adam([V], lr=1e-2, weight_decay=0.005)
    crit = torch.nn.CrossEntropyLoss()
    for _ in range(1000):
        opt.zero_grad()
        pred = B.M_tail(V)
        lo = 0
        if other:
            for c in range(K):
                if c != k: lo += .5 * crit(pred, torch.tensor([c]))
            lo = lo / (K - 1)
        loss = crit(pred, torch.tensor([k])) - lo
        loss.backward(); opt.step()
        with torch.no_grad(): V.clamp_(0., 999.)
    return V.detach()[0]
g1 = torch.Generator().manual_seed(1); V01 = torch.rand((K,) + shape, generator=g1)
g2 = torch.Generator().manual_seed(2); V02 = torch.rand((K,) + shape, generator=g2)
ks = range(K) if K_use is None else range(K_use)
ro = torch.stack([ref_feature(V01[k], k, False) for k in ks]); ri = torch.stack([ref_feature(V02[k], k, True) for k in ks])
t3 = time.time()
print("latent max|diff| OLR %.2e ILR %.2e (rel to max %.2e)" % ((ro - olr[list(ks)]).abs().max(), (ri - ilr[list(ks)]).abs().max(), olr.abs().max()))
# reference RCS (authors' feature_influence) on OUR latents, so the search alone is compared
def ref_rcs(OLR, ILR):
    M = np.zeros((K, K))
    with torch.no_grad():
        for k in range(K):
            for b in range(K):
                if b == k: continue
                dom, step, up = 0, .25, 0
                while step > 1e-3 and step < 1e5:
                    c = dom + step
                    pred = B.M_tail(((1 - c) * ILR[b] + c * OLR[k])[None]).argmax(1)[0]
                    if pred != b: step /= 5
                    else: dom += step; up += 1
                    if up >= 2: step *= 4; up = 0
                M[k, b] = dom
    return M
Mr = ref_rcs(olr, ilr)
print("RCS max|diff| %.2e ; max RCS %.3f" % (np.abs(Mr - Mx).max(), Mx.max()))
print("indicators batched", np.round(B.indicators(Mx), 4).tolist())
print("indicators ref    ", np.round(B.indicators(Mr), 4).tolist())
print("time batched inversion %.0f s, rcs %.0f s, reference inversion (%d classes) %.0f s" % (t1 - t0, t2 - t1, len(list(ks)), t3 - t2))
