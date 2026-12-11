"""BARBIE (Zhang, Bai, Chen, Ma, Xu, "BARBIE: Robust Backdoor Detection Based on Latent Separability", NDSS 2025), adapted
from the authors' code github.com/Forliqr/BARBIE at commit 57cda970 (2024-11-26). The repository has no license file;
reuse and modification approved by the user on 2026-12-11 ("학회 논문이라 라이선스가 없어도 코드 재사용은 해도 괜찮아").

What is kept from the authors' code (file:line of that commit):
  - latent inversion: Adam lr 1e-2, weight decay 5e-3, 1,000 steps, uniform [0, 1) start, clamp [0, 999] after a ReLU
    split; ordinary latent (OLR) = CE(k); isolated latent (ILR) = CE(k) - alpha * mean_{k' != k} CE(k')
    (model_inversion.py:160-197);
  - relative competition score: start at the ILR of the affected class b, mix in the OLR of the influencing class k with
    coefficient c; step .25, x4 after two successes, /5 when the prediction leaves b, stop when step <= 1e-3 or >= 1e5
    (relative_competitve_score.py:86-126); matrix M[k, b];
  - the 15 indicators, with the diagonal filled by the row mean (indicator_calculation_and_detection.py:96-124);
  - the benign range: per-indicator [min, max] over the reference models, widened multiplicatively with the
    std-derived weights and omega_max (same file :87-182).
What is changed:
  - batched: all classes are inverted together and all pairs are line-searched together (BN in eval mode and Adam is
    elementwise, so each latent follows the same trajectory as alone); the Qu-ANTI dynamic activation quantizer depends
    on the batch, so states whose name contains "quanti" run one latent / one pair at a time;
  - our model layouts: CIFAR ResNet18 (conv1 / layer1-4 / linear), its BN-folded FusedResNet18 (conv1 / blocks[0..7] /
    linear) and VGG16-BN (features / classifier);
  - feature enhancement (gamma) is not implemented: gamma = 0 (the paper's CIFAR-10 setting);
  - seeded initialisation;
  - a scalar score (the smallest omega_max at which a model passes all 15 checks) for the shared threshold rule.
"""
import math
import statistics
import contextlib

import numpy as np
import scipy.stats as sst
import torch
import torch.nn.functional as Fn

ALPHA, STEPS, LR, WD = .5, 1000, 1e-2, 5e-3
STEP0, UP, DOWN, LO, HI = .25, 4., 5., 1e-3, 1e5


# ----------------------------------------------------------------------------------------------- model split
def layout(M):
    if hasattr(M, "layer4"):
        return "resnet"
    if hasattr(M, "blocks"):
        return "fused"
    if hasattr(M, "features"):
        return "vgg"
    raise ValueError(f"unknown layout {type(M).__name__}")


def _fused_blocks(M, x, a, b):
    for blk in list(M.blocks)[a:b]:
        out = Fn.relu(blk.conv1(x))
        out = blk.conv2(out)
        sc = blk.shortcut(x) if blk.shortcut is not None else x
        x = Fn.relu(out + sc)
    return x


R_SPLIT = {"layer1": 2, "layer2": 4}           # ResNet18 split -> number of residual blocks in the head


def head(M, x, split):
    """Latent at the split for normalised input x."""
    lay = layout(M)
    if lay == "resnet":
        h = Fn.relu(M.bn1(M.conv1(x)))
        for name in ("layer1", "layer2", "layer3", "layer4"):
            h = getattr(M, name)(h)
            if name == split:
                return h
        raise ValueError(split)
    if lay == "fused":
        return _fused_blocks(M, Fn.relu(M.conv1(x)), 0, R_SPLIT[split])
    return M.features[:split + 1](x)


def tail(M, h, split):
    lay = layout(M)
    if lay == "resnet":
        names = ("layer1", "layer2", "layer3", "layer4")
        for name in names[names.index(split) + 1:]:
            h = getattr(M, name)(h)
        return M.linear(torch.flatten(Fn.adaptive_avg_pool2d(h, 1), 1))
    if lay == "fused":
        h = _fused_blocks(M, h, R_SPLIT[split], len(M.blocks))
        return M.linear(torch.flatten(Fn.adaptive_avg_pool2d(h, 1), 1))
    out = M.classifier(torch.flatten(M.features[split + 1:](h), 1))
    return M.dequant(out) if hasattr(M, "dequant") else out


def check_split(M, norm, x, split, ctx_mode):
    """max |tail(head(x)) - M(x)| on a few images (the split must reproduce the model)."""
    with torch.no_grad(), ctx_mode():
        return float((tail(M, head(M, norm(x), split), split) - M(norm(x))).abs().max())


# ----------------------------------------------------------------------------------------------- inversion
def invert(M, shape, K, ilr, ctx_mode, dev, seed, one_at_a_time=False, kchunk=64):
    """OLR (ilr=False) or ILR (ilr=True) latents for every class, (K, *shape). Classes run in groups of kchunk (memory);
    the groups are independent, so grouping does not change the result."""
    gen = torch.Generator(device="cpu").manual_seed(seed)
    V0 = torch.rand((K,) + tuple(shape), generator=gen).to(dev)
    groups = [[k] for k in range(K)] if one_at_a_time else [list(range(a, min(K, a + kchunk))) for a in range(0, K, kchunk)]
    out = torch.empty_like(V0)
    for ks in groups:
        V = V0[ks].clone().requires_grad_(True)
        opt = torch.optim.Adam([V], lr=LR, weight_decay=WD)
        lab = torch.tensor(ks, device=dev)
        for _ in range(STEPS):
            opt.zero_grad()
            with ctx_mode():
                z = M_tail(V)
            logp = Fn.log_softmax(z, 1)
            ce_k = -logp.gather(1, lab[:, None])[:, 0]
            loss = ce_k
            if ilr:
                ce_all = -logp                                   # CE(z, k') for every k'
                ce_others = (ce_all.sum(1) - ce_k) / (K - 1)
                loss = ce_k - ALPHA * ce_others
            loss.sum().backward()                               # per-latent losses are independent
            opt.step()
            with torch.no_grad():
                V.clamp_(0., 999.)
        out[ks] = V.detach()
    return out


M_tail = None   # set by run(): a closure tail(M, ., split)


# ----------------------------------------------------------------------------------------------- competition score
@torch.no_grad()
def rcs(OLR, ILR, ctx_mode, dev, chunk=256, one_at_a_time=False):
    """M[k, b]: the line-search coefficient at which mixing OLR_k into ILR_b moves the prediction off b."""
    K = OLR.shape[0]
    pairs = [(k, b) for k in range(K) for b in range(K) if k != b]
    dom = np.zeros(len(pairs)); step = np.full(len(pairs), STEP0); ups = np.zeros(len(pairs), dtype=int)
    active = np.ones(len(pairs), dtype=bool)
    ch = 1 if one_at_a_time else chunk
    while active.any():
        idx = np.nonzero(active)[0]
        for s in range(0, len(idx), ch):
            ii = idx[s:s + ch]
            ks = torch.tensor([pairs[i][0] for i in ii], device=dev); bs = torch.tensor([pairs[i][1] for i in ii], device=dev)
            c = torch.tensor(dom[ii] + step[ii], device=dev, dtype=OLR.dtype).view(-1, *([1] * (OLR.dim() - 1)))
            x = (1 - c) * ILR[bs] + c * OLR[ks]
            with ctx_mode():
                pred = M_tail(x).argmax(1)
            moved = (pred != bs).cpu().numpy()
            for j, i in enumerate(ii):
                if moved[j]:
                    step[i] /= DOWN
                else:
                    dom[i] += step[i]; ups[i] += 1
                if ups[i] >= UP / 2:
                    step[i] *= UP; ups[i] = 0
                if not (LO < step[i] < HI):
                    active[i] = False
    Mx = np.zeros((K, K))
    for (k, b), d in zip(pairs, dom):
        Mx[k, b] = d
    return Mx


# ----------------------------------------------------------------------------------------------- indicators and rule
def indicators(Mx):
    """The 15 indicators of indicator_calculation_and_detection.py:96-124 (row = influencing class)."""
    K = Mx.shape[0]
    off = ~np.eye(K, dtype=bool)
    row = (Mx * off).sum(1) / (K - 1)
    col = (Mx * off).sum(0) / (K - 1)
    vals = Mx[off]
    mean = vals.mean(); sd = math.sqrt(((vals - mean) ** 2).mean())
    D = Mx.copy()
    for i in range(K):
        D[i, i] = D[i].sum() / (K - 1)                 # their in-place diagonal fill (diagonal was 0)
    flat = D.flatten()
    return [float(np.max(row - col)), float(np.max(col - row)), float(row.max()), float(col.max()), float(row.min()),
            float(col.min()), float(D.max()), float(D.min()), float(mean), float(sd), float(sd / mean) if mean else float("inf"),
            float(statistics.mode(flat.tolist())), float(sst.skew(flat)), float(sst.kurtosis(flat)), float(D.max() - D.min())]


def reference(ind_list, max_rcs_list=None, cap=100.):
    """Benign range from reference indicator vectors: (hi, lo, weights). References whose max RCS > cap are dropped
    (the authors' code does this for CIFAR-10, :94-95; here for every cell, registered)."""
    keep = [v for v, m in zip(ind_list, max_rcs_list or [0] * len(ind_list)) if m <= cap]
    A = np.array(keep)
    hi, lo = A.max(0), A.min(0)
    sd = A.std(0)
    w = sd / sd.sum() if sd.sum() != 0 else sd
    w = w + 1e-6
    w = np.log(w / w.min())
    w = w + sorted(set(w.tolist()))[1] if len(set(w.tolist())) > 1 else w + 1.
    u = w / w.max()                                   # factor = 1 + omega_max * u   (index_range_enlarge)
    return hi, lo, u, len(keep)


def widened(hi, lo, u, omega):
    f = 1 + omega * u
    H = np.where(hi > 0, hi * f, np.where(hi < 0, hi / f, hi))
    L = np.where(lo > 0, lo / f, np.where(lo < 0, lo * f, lo))
    return H, L


def flagged(ind, ref, omega):
    hi, lo, u, _ = ref
    H, L = widened(hi, lo, u, omega)
    v = np.array(ind)
    return bool(((v > H) | (v < L)).any())


def score(ind, ref, top=1e4, tol=1e-6):
    """The smallest omega_max at which the model passes all 15 checks (BARBIE's rule with omega_max = threshold).
    inf when no widening passes it (a bound at 0, or a non-finite indicator)."""
    if not np.all(np.isfinite(ind)) or flagged(ind, ref, top):
        return float("inf")
    if not flagged(ind, ref, 0.):
        return 0.
    lo_, hi_ = 0., top
    while hi_ - lo_ > tol * max(1., hi_):
        mid = (lo_ + hi_) / 2
        if flagged(ind, ref, mid):
            lo_ = mid
        else:
            hi_ = mid
    return hi_


# ----------------------------------------------------------------------------------------------- one model, one view
def run(M, norm, K, split, dev, x_probe, ctx_mode=contextlib.nullcontext, seed=0, one_at_a_time=False, small=None):
    """Indicators of model M (already in its view / state) at the split. Returns a dict for the result row.
    small: run the inversion and the line search in groups of `small` latents / pairs instead of all at once (used for
    batch-dependent quantizers instead of one at a time; user decision 2026-12-11, prediction_final.md section 9)."""
    global M_tail
    M_tail = lambda h: tail(M, h, split)               # noqa: E731
    with torch.no_grad(), ctx_mode():
        shape = tuple(head(M, norm(x_probe[:2]), split).shape[1:])
    kc = small or 64
    olr = invert(M, shape, K, False, ctx_mode, dev, seed * 2 + 1, one_at_a_time, kchunk=kc)
    ilr = invert(M, shape, K, True, ctx_mode, dev, seed * 2 + 2, one_at_a_time, kchunk=kc)
    Mx = rcs(olr, ilr, ctx_mode, dev, chunk=small or 256, one_at_a_time=one_at_a_time)
    ind = indicators(Mx)
    return {"split": split, "latent_shape": list(shape), "indicators": [round(v, 6) for v in ind],
            "max_rcs": float(Mx.max()), "rcs": np.round(Mx, 4).tolist()}


# ----------------------------------------------------------------------------------------------- batch-dependent quantizer
def per_sample_dyn(on=True):
    """Make deploysim's Qu-ANTI dynamic activation quantizer (mode "quanti_dyn", the range = min / max of the current batch)
    take the range of each sample separately. A batch of B latents then computes exactly what B separate batch-1 runs
    (the authors' one latent at a time) compute, at the batched speed. The float64 range -> float32 scale arithmetic of
    deploysim.fq_quanti is kept. Applies to the whole process (BARBIE workers only)."""
    from qcbobs import deploy
    DS = deploy._ds()
    if not hasattr(DS.ActQ, "_q_orig"):
        DS.ActQ._q_orig = DS.ActQ.q

    def q(self, x):
        if self.mode != "quanti_dyn" or x.dim() < 2:
            return DS.ActQ._q_orig(self, x)
        n = x.shape[0]
        flat = x.detach().reshape(n, -1).double()
        lo, hi = flat.min(1).values, flat.max(1).values
        qmax = float((1 << self.bits) - 1)
        scale64 = qmax / (hi - lo + 1e-14)
        shp = (n,) + (1,) * (x.dim() - 1)
        scale = scale64.float().view(shp)
        zp = torch.round((lo * scale64).float()).view(shp)
        v = torch.clamp(x * scale - zp, 0.0, qmax)
        return DS._ste(v, torch.floor(v + 0.5)).add(zp).div(scale)
    DS.ActQ.q = q if on else DS.ActQ._q_orig
