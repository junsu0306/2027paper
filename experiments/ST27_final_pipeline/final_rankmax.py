"""ST27 v3.0 decision rule (registered in prediction_U2.md, "Final-run decision score"): conformal rank-max over the depths.

For a model m and the cell's normal bank B (n models), with scores per depth d (input arm M_A, latent arm M_L):
  r_d(x) = rank of M_d(x) in the pool B u {m} (average rank for ties) / (n + 1)
  c(x)   = max_d r_d(x)            (c = r_A when x has no latent score, i.e. every tail check failed)
  p(m)   = (1 + #{b in B : c(b) >= c(m)}) / (n + 1), every c computed in the same pool
  alarm  = p(m) <= alpha (.05)
If m is exchangeable with the bank normals, Pr[alarm] <= alpha with no distributional assumption (the score is a symmetric
function of the pool). The rule cannot alarm when n + 1 < 1 / alpha.
Run as a script: a simulation check of the implementation (false-alarm rate under exchangeability, ties, missing depths)."""
import math, random
import numpy as np


def _ranks(vals):
    """Average ranks (1..len) of vals; None stays None and is not ranked."""
    idx = [i for i, v in enumerate(vals) if v is not None]
    order = sorted(idx, key=lambda i: vals[i])
    out = [None] * len(vals)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        r = (i + j) / 2 + 1
        for t in range(i, j + 1):
            out[order[t]] = r
        i = j + 1
    return out


def pool_scores(bank, m):
    """bank: list of (M_A, M_L or None); m: (M_A, M_L or None). Returns c for every pool member, the test model last."""
    pool = list(bank) + [m]
    n1 = len(pool)
    c = [0.0] * n1
    for d in range(2):
        r = _ranks([x[d] for x in pool])
        for i in range(n1):
            if r[i] is not None:
                c[i] = max(c[i], r[i] / n1)
    return c


def p_value(bank, m):
    c = pool_scores(bank, m)
    cm, cb = c[-1], c[:-1]
    return (1 + sum(x >= cm for x in cb)) / (len(bank) + 1)


def alarm(bank, m, alpha=.05):
    return p_value(bank, m) <= alpha


def _simulate(n=100, trials=20000, seed=0):
    rng = random.Random(seed)
    res = {}
    # 1) independent continuous arms
    fa = 0
    for _ in range(trials):
        pts = [(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n + 1)]
        fa += alarm(pts[:n], pts[n])
    res["independent"] = fa / trials
    # 2) correlated arms (rho .8), heavy tails
    fa = 0
    for _ in range(trials):
        pts = []
        for _ in range(n + 1):
            z = rng.gauss(0, 1); a = z + .5 * rng.gauss(0, 1)
            pts.append((math.exp(a), math.exp(.8 * a + .6 * rng.gauss(0, 1))))
        fa += alarm(pts[:n], pts[n])
    res["correlated_heavy"] = fa / trials
    # 3) ties (scores on a coarse grid, as gains over 500 images) and 10 % missing latent scores
    fa = 0
    for _ in range(trials):
        pts = [(round(rng.random(), 2), None if rng.random() < .1 else round(rng.random(), 2)) for _ in range(n + 1)]
        fa += alarm(pts[:n], pts[n])
    res["ties_missing"] = fa / trials
    # 4) a clear outlier in one arm is always alarmed
    pts = [(rng.random(), rng.random()) for _ in range(n)]
    res["outlier_alarmed"] = alarm(pts, (.5, 5.0)) and alarm(pts, (5.0, .5))
    # 5) small bank cannot alarm
    pts = [(rng.random(), rng.random()) for _ in range(12)]
    res["n12_cannot_alarm"] = not alarm(pts, (9.0, 9.0))
    # 6) the per-arm "or" rule at each arm's own 95 % threshold, for comparison (the problem the rule fixes)
    fa = 0
    for _ in range(trials):
        pts = [(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n + 1)]
        ta = sorted(p[0] for p in pts[:n])[math.ceil(.95 * (n + 1)) - 1]
        tl = sorted(p[1] for p in pts[:n])[math.ceil(.95 * (n + 1)) - 1]
        fa += pts[n][0] > ta or pts[n][1] > tl
    res["per_arm_or_rule"] = fa / trials
    return res


if __name__ == "__main__":
    for k, v in _simulate().items():
        print(f"{k:20s} {v}")
