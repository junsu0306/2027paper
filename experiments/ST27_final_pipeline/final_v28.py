"""ST27 candidate v2.8 (scalable search; user 2026-12-10: "64×64나 클래스 수에 크게 민감하지 않은 걸 만들어야 해"):
v2.7 with the per-class search restricted to candidate classes chosen by a cached latent pre-rank (SP2).

  1 states    W117 + A8 + N + Bfp (127)                                                        [D1, as v2.7]
  2 screen    untargeted U, beta .25, 30 x 64, top 5 + N + Bfp + 2 T1 grids (9 states)          [D3, as v2.7]
  3a rank     per state, a cached latent search for every class (probe: ResNet18 layer3 output / VGG16-BN features.23;
              20 steps x 16 cached images, F condition, budget .25 sqrt(numel) RMS); gains on cal[500:700] features;
              candidates C = top 5 classes; reference classes R = 10 random others (seeded); A = C + R      [new]
  3b search   per state, the input search (beta .10, 60 x 16, F condition) for the classes in A only     [D2/D4 on A]
  4 score     per state k_s = argmax over C of the gain on cal[500:1000], contrast against the median over A \\ k_s;
              (S*, k*) = argmax; M = held-out (cal[1000:1500]) gain of k* minus the median over A \\ k*  [D5 on A]
Stored: per-class screen gains of all 127 states, latent gains, C, A, input gains on A, timings per stage.
The latent probe is used only to choose classes; the score is the input search (M1: an internal probe cannot see switches
before it). Tail check per state on the cached batch; a state that fails it uses all classes (recorded).
Usage: final_v28.py <out.jsonl>   (claim mode; env V28_DESIGN=1 runs the E4 design models; V28_KEYS; V28_ROLES)"""
import os, sys, json, time, math, random, hashlib, importlib.util, statistics
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


V27 = _mod("v27", "final_v27.py")
SP2 = _mod("sp2", "sp2_latent_rank.py")
E4 = V27.E4
BETA, M_CAND, R_REF, LAT_STEPS, NIMG = .10, 5, 10, 20, 16


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("v28",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


def latent_rank(S, ctx, F, norm, hFo, hFm, yo, ym, xo, xm, K, key, s, dev, ch):
    hSo, hSm = SP2.feats(S, ctx, norm, xo), SP2.feats(S, ctx, norm, xm)
    with torch.no_grad(), SP2.mode(ctx):
        d = float((SP2.tail(S, hSo[:250]) - S(norm(xo[:250]))).abs().max())
    if d > 1e-3:
        return None, d
    rms = float(hFo.pow(2).mean().sqrt())
    r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * rms
    with torch.no_grad(), SP2.mode(ctx):
        ps0, pf0 = SP2.tail(S, hSm).argmax(1), SP2.tail(F, hFm).argmax(1)
    gen = torch.Generator().manual_seed(sd(key, s, "lat"))
    gl = []
    for c0 in range(0, K, ch):
        ks = list(range(c0, min(K, c0 + ch)))
        V = torch.zeros((len(ks),) + tuple(hFo.shape[1:]), device=dev)
        tk = torch.tensor(ks, device=dev).repeat_interleave(NIMG)
        for _ in range(LAT_STEPS):
            i = torch.randint(0, len(hFo), (NIMG,), generator=gen)
            V.requires_grad_(True)
            vv = V.repeat_interleave(NIMG, 0)
            with SP2.mode(ctx):
                ls = SP2.tail(S, hSo[i].repeat(len(ks), 1, 1, 1) + vv)
            lf = SP2.tail(F, hFo[i].repeat(len(ks), 1, 1, 1) + vv)
            loss = Fn.cross_entropy(ls, tk) + Fn.cross_entropy(lf, yo[i].repeat(len(ks)))
            g = torch.autograd.grad(loss, V)[0]
            with torch.no_grad():
                V = V - (r_ / 30) * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
                V = V * torch.clamp(r_ / V.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
            V = V.detach()
        with torch.no_grad(), SP2.mode(ctx):
            for j, kk in enumerate(ks):
                a = SP2.tail(S, hSm + V[j:j + 1]).argmax(1)
                f = SP2.tail(F, hFm + V[j:j + 1]).argmax(1)
                ok = ym != kk
                h1 = int(((a == kk) & (f == ym) & ok).sum()); h0 = int(((ps0 == kk) & (pf0 == ym) & ok).sum())
                gl.append((h1 - h0) / max(int(ok.sum()), 1))
    del hSo, hSm
    return gl, d


def m_score(per, states):
    best = None
    for s in states:
        A, C, gs = per[s]["A"], per[s]["C"], per[s]["gsel"]
        k = max(C, key=lambda c: gs[A.index(c)])
        c = gs[A.index(k)] - statistics.median([gs[A.index(j)] for j in A if j != k])
        if best is None or c > best[0]:
            best = (c, k, s)
    _, k, s = best
    A, gh = per[s]["A"], per[s]["gho"]
    return gh[A.index(k)] - statistics.median([gh[A.index(j)] for j in A if j != k]), k, s


def models():
    if os.environ.get("V28_COHORT"):         # a cohort file {"models": [...]} (U1, 2026-12-10)
        return {m["model_key"]: m for m in json.loads(Path(os.environ["V28_COHORT"]).read_text())["models"]}
    if os.environ.get("V28_TN1") == "1":     # TinyImageNet check (tn1_cohort.json)
        return {m["model_key"]: m for m in json.loads((HERE / "tn1_cohort.json").read_text())["models"]}
    if os.environ.get("V28_DESIGN") == "1":
        return {k: dict(m, role="design") for k, m in E4.models().items() if m.get("kind") != "other"}
    return V27.models()


def main(out_file):
    out_file = Path(out_file)
    ms = models()
    keys = sorted(ms, key=lambda k: (V27.ORDER.get((ms[k]["dataset"], ms[k]["arch"]), 9), k))
    if os.environ.get("V28_KEYS"):
        keys = os.environ["V28_KEYS"].split(",")
    if any(ms[k].get("role") == "bank" for k in keys) and not V27.lock_open():
        raise SystemExit("P5 bank is locked")
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"
    claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k in keys:
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        m = ms[k]
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xm, xh = idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]
        yo, ym, yh = (E4.E._labels(F, norm, x, dev) for x in (xo, xm, xh))
        xo_d, yo_d, xm_d, ym_d, xh_d, yh_d = (v.to(dev) for v in (xo, yo, xm, ym, xh, yh))
        sp = E4.ST16.Space(F, norm, idef, dev)
        tm = {}
        scr, scr_g = V27.screen_full(k, sp, F, norm, xo, yo, xm, ym, K, dev)
        tm["screen"] = time.time() - t0
        top5 = sorted(scr, key=lambda s: -scr[s][0])[:5]
        t1 = E4.ST19.grid_t1(F, k)
        states = top5 + [s for s in ("N", "Bfp") if s not in top5]
        states += [n for n in sorted(t1, key=lambda n: (-t1[n], n)) if n not in states][:2]
        res = xo.shape[-1]
        ch = 16 if res <= 32 else 4                       # class chunk: memory scales with resolution
        hFo, hFm = SP2.feats(F, None, norm, xo_d), SP2.feats(F, None, norm, xm_d[:200])
        per = {}
        tm["rank"] = tm["search"] = 0.0
        for s in states:
            S, ctx = sp.make(s)
            for p in S.parameters():
                p.requires_grad_(False)
            ta = time.time()
            gl, d = latent_rank(S, ctx, F, norm, hFo, hFm, yo_d, ym_d[:200], xo_d, xm_d[:200], K, k, s, dev, ch)
            if gl is None:
                C = list(range(K)); A = C[:]
            else:
                C = sorted(range(K), key=lambda i: -gl[i])[:M_CAND]
                rest = [i for i in range(K) if i not in C]
                A = C + random.Random(sd(k, s, "ref") % (1 << 32)).sample(rest, min(R_REF, len(rest)))
            tm["rank"] += time.time() - ta
            tb = time.time()
            bm, bh = E4.clean_pred(S, ctx, F, norm, xm_d), E4.clean_pred(S, ctx, F, norm, xh_d)
            gen = torch.Generator().manual_seed(sd(k, s, "in"))
            Ds = []
            for c0 in range(0, len(A), ch):
                cc = A[c0:c0 + ch]
                Ds.append(E4.search(S, ctx, F, norm, xo_d, yo_d, cc, torch.zeros((len(cc),) + tuple(xo.shape[1:]), device=dev),
                                    BETA, E4.R1_STEPS, E4.R1_IMG, gen, dev))
            D = torch.cat(Ds)
            per[s] = {"C": C, "A": A, "tail": round(d, 6), "lat": None if gl is None else [round(v, 5) for v in gl],
                      "gsel": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, A, xm_d, ym_d, dev, bm)],
                      "gho": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, A, xh_d, yh_d, dev, bh)]}
            tm["search"] += time.time() - tb
            del S, D
            torch.cuda.empty_cache()
        M, k_star, s_star = m_score(per, states)
        row = {"model_key": k, "role": m.get("role"), "kind": m.get("kind") or m.get("group"), "stratum": m.get("stratum"),
               "fam": m.get("fam"), "dataset": m["dataset"], "arch": m["arch"], "data_dir": m["data_dir"], "K": K,
               "target": info.get("target"), "mech_seen": m.get("mech_seen", False), "M": round(M, 5), "k_star": k_star,
               "s_star": s_star, "hit_target": (k_star == info.get("target")) if info.get("target") is not None else None,
               "screen": {s: [round(v[0], 5), v[1]] for s, v in scr.items()}, "screen_g": scr_g, "set": states,
               "t1": {n: float(v) for n, v in t1.items()}, "states": per, "beta": BETA, "sec": tm, "sec_total": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:50], m.get("role"), K, f"M {M:.3f} k* {k_star} ({s_star[:28]})", f"{round(row['sec_total'])} s",
              {n: round(v) for n, v in tm.items()}, flush=True)
        del F, sp, hFo, hFm
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
