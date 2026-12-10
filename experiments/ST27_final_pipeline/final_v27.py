"""ST27 final run: the v2.7 detector (FINAL 4-5; decisions D1-D6, 2026-12-10), one row per model.

Pipeline (same code paths and seed rules as E3 / E4, so design-model results replicate E4 at beta .10, S2):
  1 states   W117 + A8 + N + Bfp (127; ST16 Space)                                              [D1]
  2 screen   untargeted U, beta .25, 30 steps x 64 images, search cal[0:500], measure cal[500:1000], class contrast;
             searched set = top 5 + N + Bfp + the 2 highest-T1 W grids not already in (9 states)  [D3]
  3 search   per state, every class its own universal L2 perturbation, beta .10, 60 steps x 16 images, F condition,
             no refinement                                                                         [D2, D4]
  4 score    (S*, k*) = argmax over the 9 states of the class contrast on cal[500:1000];
             M = held-out (cal[1000:1500]) gain of k* in S* minus the median held-out gain of the other classes [D5]
  5 decide   per cell, tau = order statistic of the cell's bank normals (analysis, not here)       [D6]
Stored per model for the ablations without re-measurement (FINAL 7.3): the screen score of all 127 states, the set, the T1
values, and for every searched state the gains of every class on cal[500:700] (v2.6 images), cal[500:1000] and
cal[1000:1500]; also the clean agreement of each searched state with F.
Lock: the P5 bank (role bank) runs only if prediction_final.md is committed and unmodified, and V27_OPEN_BANK=1.
Usage: final_v27.py <out.jsonl>   (claim mode; env V27_ROLES = comma list of roles, V27_KEYS = comma list,
                                    V27_DESIGN=1 runs the E4 design models instead, for the replication check)"""
import os, sys, json, time, subprocess, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("e4", HERE / "e4_search.py")
E4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E4)
E, ST16, ST19, load = E4.E, E4.ST16, E4.ST19, E4.load
BETA = .10
ORDER = {("CIFAR-100", "ResNet18"): 0, ("CIFAR-100", "VGG16-BN"): 1, ("GTSRB", "ResNet18"): 2, ("GTSRB", "VGG16-BN"): 3,
         ("CIFAR-10", "VGG16-BN"): 4, ("CIFAR-10", "ResNet18"): 5}


def lock_open():
    p = "experiments/ST27_final_pipeline/prediction_final.md"
    if os.environ.get("V27_OPEN_BANK") != "1" or not (ROOT / p).exists():
        return False
    logged = subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%H", "--", p], capture_output=True, text=True).stdout.strip()
    clean = subprocess.run(["git", "-C", str(ROOT), "diff", "--quiet", "HEAD", "--", p]).returncode == 0
    return bool(logged) and clean


def models():
    if os.environ.get("V27_DESIGN") == "1":
        return {k: dict(m, role="design") for k, m in E4.models().items()}
    ms = {m["model_key"]: m for m in json.loads((HERE / "final_cohort.json").read_text())["models"]}
    roles = os.environ.get("V27_ROLES")
    if roles:
        ms = {k: m for k, m in ms.items() if m["role"] in roles.split(",")}
    return ms


def screen_full(k, sp, F, norm, xo, yo, xm, ym, K, dev):
    """E4.screen_normal (same code, seeds and numbers) that also returns the per-class screen gains of every state
    (added 2026-12-10 07:0xZ, diagnostics only: lets class-candidate search be evaluated on the final rows)."""
    nne = [int((ym != j).sum()) for j in range(K)]
    out, g_all = {}, {}
    for s in list(sp.W) + list(sp.A) + ["N", "Bfp"]:
        S, ctx = sp.make(s)
        with torch.no_grad():
            a, f = E4.clean_pred(S, ctx, F, norm, xm.to(dev))
            y = ym.to(dev)
            base = torch.bincount(a[(f == y) & (a != y)], minlength=K).tolist()
        hit = E4.E3.screen(S, ctx, F, norm, xo, yo, xm, ym, K, dev, E4.E3.seed_of(k, s), "U")["hit_all"]
        g = [(h - b) / max(n, 1) for h, b, n in zip(hit, base, nne)]
        out[s] = E4.contrast(g)
        g_all[s] = [round(v, 5) for v in g]
        del S
        torch.cuda.empty_cache()
    return out, g_all


def m_score(per, states):
    import statistics
    s_star = max(states, key=lambda s: E4.contrast(per[s]["gsel"])[0])
    k_star = E4.contrast(per[s_star]["gsel"])[1]
    gh = per[s_star]["gho"]
    return gh[k_star] - statistics.median(gh[:k_star] + gh[k_star + 1:]), k_star, s_star


def main(out_file):
    out_file = Path(out_file)
    ms = models()
    keys = sorted(ms, key=lambda k: (ORDER.get((ms[k]["dataset"], ms[k]["arch"]), 9), k))
    if os.environ.get("V27_KEYS"):
        keys = os.environ["V27_KEYS"].split(",")
    if any(ms[k].get("role") == "bank" for k in keys) and not lock_open():
        raise SystemExit("P5 bank is locked: commit prediction_final.md (unmodified) and set V27_OPEN_BANK=1")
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
        F, norm, info = load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E.ST15.images(m["dataset"])
        xo, xm, xh = idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]
        yo, ym, yh = (E._labels(F, norm, x, dev) for x in (xo, xm, xh))
        sp = ST16.Space(F, norm, idef, dev)
        tm = {}
        scr, scr_g = screen_full(k, sp, F, norm, xo, yo, xm, ym, K, dev)       # D3 screen, E3 code and seed rule
        tm["screen"] = time.time() - t0
        top5 = sorted(scr, key=lambda s: -scr[s][0])[:5]
        t1 = ST19.grid_t1(F, k)
        states = top5 + [s for s in ("N", "Bfp") if s not in top5]
        states += [n for n in sorted(t1, key=lambda n: (-t1[n], n)) if n not in states][:2]
        xo_d, yo_d, xm_d, ym_d, xh_d, yh_d = (v.to(dev) for v in (xo, yo, xm, ym, xh, yh))
        ta = time.time()
        per = {}
        for s in states:
            S, ctx = sp.make(s)
            bm, bh = E4.clean_pred(S, ctx, F, norm, xm_d), E4.clean_pred(S, ctx, F, norm, xh_d)
            gen = torch.Generator().manual_seed(E4.sd(k, s, BETA))                 # E4 seed rule (replication)
            Ds = []
            for c0 in range(0, K, E4.CHUNK):
                cc = list(range(c0, min(K, c0 + E4.CHUNK)))
                Ds.append(E4.search(S, ctx, F, norm, xo_d, yo_d, cc, torch.zeros((len(cc),) + tuple(xo.shape[1:]), device=dev),
                                    BETA, E4.R1_STEPS, E4.R1_IMG, gen, dev))
            D = torch.cat(Ds)
            ks = list(range(K))
            per[s] = {"g200": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, ks, xm_d[:200], ym_d[:200], dev, (bm[0][:200], bm[1][:200]))],
                      "gsel": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, ks, xm_d, ym_d, dev, bm)],
                      "gho": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, ks, xh_d, yh_d, dev, bh)],
                      "agree_sel": round(float((bm[0] == bm[1]).float().mean()), 4)}
            del S, D
            torch.cuda.empty_cache()
        tm["search"] = time.time() - ta
        M, k_star, s_star = m_score(per, states)
        row = {"model_key": k, "role": m.get("role"), "kind": m.get("kind") or m.get("group"), "stratum": m.get("stratum"), "fam": m.get("fam"),
               "dataset": m["dataset"], "arch": m["arch"], "data_dir": m["data_dir"], "K": K, "target": info.get("target"),
               "mech_seen": m.get("mech_seen", False), "M": round(M, 5), "k_star": k_star, "s_star": s_star,
               "hit_target": (k_star == info.get("target")) if info.get("target") is not None else None,
               "screen": {s: [round(v[0], 5), v[1]] for s, v in scr.items()}, "screen_g": scr_g, "set": states,
               "t1": {n: float(v) for n, v in t1.items()}, "states": per, "beta": BETA, "sec": tm, "sec_total": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:50], m.get("role"), K, f"M {M:.3f} k* {k_star} ({s_star[:28]})", f"{round(row['sec_total'])} s",
              {n: round(v) for n, v in tm.items()}, flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
