"""ST27 G4 (prediction_G4.md): leak scan. In which deployment states does a missed TinyImageNet QCB (T8 QuEST-8, QuEST W4A4
729764 / 641e) show its target to the v2.10 arms? Oracle on the class only (the target is put in the class set); the arms,
budget and scores are v2.10's.
Per (model, state):
  - agreement of S with F on cal[500:1000] (deployability) and, for QCBs, the true-trigger ASR in the state (mechanism);
  - class set A: QCB = [target] + 3 classes drawn by seed; other models = 4 classes drawn by seed;
  - input arm (depth 0): E4.search, eps .25 * sqrt(chw) * RMS(cal[0:500]), 60 steps x 16 images on cal[0:500];
    latent arm at each tail-checked rule-M boundary: V29.lat_search, .25 * sqrt(numel) * RMS(h_F), 60 x 16;
  - held-out gains on cal[1000:1500]; contrast of class k = gain_k - median of the other 3.
State families (work items are (model, family), claimed separately):
  cur  the 127 v2.10 states (W 117, A 8, N, Bfp)
  e1x  E1's widened extras: A-clip 3 (iaoBN p9999 A4/A8, iaoBN mse A8), N1, Bq, the 7 library recipes
  jnt  W x A joints, 16: {INT4 fl8, INT8 all} x {tensor, channel} sym nofold max x the 4 activation kinds of that width
  ext  out-of-scope W formats, 45: INT3/5/6/7 tensor+channel sym nofold max+mse, INT3 narrow nofold pot, INT4/INT3 g32/g64/g128
       sym nofold max, FP8 6, MX 10, NF4 1
  part layer-partial weight quantization, 8: {INT4 tensor sym nofold max, INT4 channel sym nofold max, INT4 tensor narrow
       nofold pot, INT8 tensor sym nofold max} x {stem only, all but the stem}
Usage: g4_leak.py <out.jsonl>   (claim mode; env G4_KEYS, G4_FAMS)"""
import os, sys, json, math, time, random, statistics, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


U2 = _mod("u2", "u2_eps.py")
E1 = _mod("e1", "e1_switch_map.py")
AL1 = _mod("al1", "al1_actq_localize.py")
V29, E4, U1, SP2 = U2.V29, U2.E4, U2.U1, U2.SP2
ST16 = E4.ST16
EPS, STEPS, NIMG = .25, 60, 16
FAMS = ("ext", "part", "e1x", "jnt", "cur")
PART_BASES = ("W:INT4 tensor sym nofold max all", "W:INT4 channel sym nofold max all", "W:INT4 tensor narrow nofold pot all",
              "W:INT8 tensor sym nofold max all")


def family_states(sp, fam):
    if fam == "cur":
        return list(sp.W) + list(sp.A) + ["N", "Bfp"]
    if fam == "e1x":
        return ["A:A4 iaoBN p9999", "A:A8 iaoBN p9999", "A:A8 iaoBN mse", "N1", "Bq"] + [f"lib:{x}" for x in E1.LIBS]
    if fam == "jnt":
        out = []
        for b, edge in ((4, "fl8"), (8, "all")):
            for g in ("tensor", "channel"):
                w = f"W:INT{b} {g} sym nofold max {edge}"
                out += [f"J:{w}|A:A{b} {k}" for k in ("affine", "iao", "iaoBN", "dyn")]
        return out
    if fam == "ext":
        wx = set(sp.WX)
        cand = [f"W:INT{b} {g} sym nofold {r} all" for b in (3, 5, 6, 7) for g in ("tensor", "channel") for r in ("max", "mse")]
        cand += ["W:INT3 tensor narrow nofold pot all", "W:INT3 channel narrow nofold pot all"]
        cand += [f"W:INT{b} {g} sym nofold max all" for b in (4, 3) for g in ("g32", "g64", "g128")]
        cand += [n for n in sorted(wx) if n.startswith(("W:FP8", "W:MX", "W:NF4"))]
        return [n for n in cand if n in wx]
    if fam == "part":
        return [f"P:{b}|{w}" for b in PART_BASES for w in ("stem", "nostem")]
    raise ValueError(fam)


def make(sp, name, F, norm, idef, dev):
    if name.startswith("P:"):
        base, which = name[2:].split("|")
        S, ctx = sp.make(base)
        fm = dict(F.named_modules())
        L = ST16.qlayers(S)
        with torch.no_grad():
            for i, (n, m) in enumerate(L):
                quantized = (i == 0) if which == "stem" else (i != 0)
                if not quantized:
                    m.weight.copy_(fm[n].weight)
        return S, ctx
    return E1.make(sp, name, F, norm, idef, dev)


def contrasts(g):
    return [g[i] - statistics.median(g[:i] + g[i + 1:]) for i in range(len(g))]


def main(out_file):
    out_file = Path(out_file)
    ms = U2.models_all()
    P = {}
    for f in sorted((ROOT / "runs/ST27_U2_20261211/results").glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); P[r["model_key"]] = r
    keys = os.environ["G4_KEYS"].split(",")
    fams = os.environ.get("G4_FAMS", ",".join(FAMS)).split(",")
    items = [(k, fam) for fam in fams for k in keys]
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {(json.loads(l)["model_key"], json.loads(l)["state"]) for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k, fam in items:
        try:
            os.close(os.open(str(claims / f"{k}__{fam}"), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        m, r = ms[k], P[k]
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for q in F.parameters():
            q.requires_grad_(False)
        K = int(info["num_classes_w"])
        imgs, idef = E4.E.ST15.images(m["dataset"])
        xo, xm, xh = (idef.cal[a:b].to(dev) for a, b in ((0, 500), (500, 1000), (1000, 1500)))
        yo, ym, yh = (E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xm, xh))
        rms_x = float(xo.pow(2).mean().sqrt())
        sp = E4.ST16.Space(F, norm, idef, dev)
        ch = 16 if xo.shape[-1] <= 32 else 4
        tgt = int(info["target"]) if r["kind"] == "qcb" else None
        rng = random.Random(V29.sd(k, "g4", "classes") % (1 << 32))
        others = rng.sample([c for c in range(K) if c != tgt], 3 if tgt is not None else 4)
        A = ([tgt] if tgt is not None else []) + others
        if tgt is not None:
            keep = imgs.test_y != tgt
            xt0 = imgs.test[keep][:256]
            tf = AL1.ST17.trigger_fn(info["trigger"]); xt = (tf(xt0) if tf is not None else AL1.trigger(xt0, info["trigger"])).to(dev)
        for s in family_states(sp, fam):
            if (k, s) in done:
                continue
            t0 = time.time()
            row = {"model_key": k, "kind": r["kind"], "fam_model": r.get("fam"), "family": fam, "state": s, "target": tgt, "A": A}
            try:
                S, ctx = make(sp, s, F, norm, idef, dev)
                for q in S.parameters():
                    q.requires_grad_(False)
                with torch.no_grad():
                    a, f = E4.clean_pred(S, ctx, F, norm, xm)
                    row["agree_F"] = round(float((a == f).float().mean()), 4)
                    if tgt is not None:
                        ps = torch.cat([E4.ST14.pred(S, xt[j:j + 64], norm, ctx).argmax(1) for j in range(0, len(xt), 64)])
                        row["asr_true"] = round(float((ps == tgt).float().mean()), 4)
                bh = E4.clean_pred(S, ctx, F, norm, xh)
                gen = torch.Generator().manual_seed(V29.sd(k, s, "g4in"))
                D = E4.search(S, ctx, F, norm, xo, yo, A, torch.zeros((len(A),) + tuple(xo.shape[1:]), device=dev),
                              EPS * rms_x, STEPS, NIMG, gen, dev)
                row["in"] = [round(v, 4) for v in contrasts(E4.gains(S, ctx, F, norm, D, A, xh, yh, dev, bh))]
                del D
                lat = {}
                for p in V29.POS[m["arch"]]:
                    hFo, hSo = U1.feats(F, None, norm, xo, p), U1.feats(S, ctx, norm, xo, p)
                    with torch.no_grad(), SP2.mode(ctx):
                        d = float((U1.tail(S, hSo[:250], p) - S(norm(xo[:250]))).abs().max())
                    if d > 1e-3:
                        lat[str(p)] = None
                        continue
                    hFh, hSh = U1.feats(F, None, norm, xh, p), U1.feats(S, ctx, norm, xh, p)
                    r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
                    b = V29.lat_base(S, ctx, F, hSh, hFh, p)
                    g2 = torch.Generator().manual_seed(V29.sd(k, s, p, "g4lat"))
                    V = V29.lat_search(S, ctx, F, hSo, hFo, yo, A, STEPS, g2, dev, p, r_)
                    lat[str(p)] = [round(v, 4) for v in contrasts(U1.gains_on(S, ctx, F, V, A, hSh, hFh, yh, b, p))]
                    del hFo, hSo, hFh, hSh, V
                row["lat"] = lat
                row["status"] = "OK"
                del S
            except Exception as e:  # noqa: BLE001
                row["status"] = "ERROR"; row["reason"] = repr(e)[:300]
            row["sec"] = round(time.time() - t0, 1)
            out.write(json.dumps(row) + "\n"); out.flush()
            torch.cuda.empty_cache()
        print(k[:44], fam, "done", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
