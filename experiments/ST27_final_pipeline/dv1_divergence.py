"""ST27 DV1 (prediction_DV1.md): is the S - F representation difference a common, trigger-specific signal at the depth
where it arises? Mechanism analysis; the true trigger is used only in part A.

Part A (no search): per model, one state, 256 test images (QCBs: label != target).
  Readout depths: ResNet18 = stem output (input of layer1), layer1..layer4 outputs, logits; VGG16-BN = features.6, .13,
  .23, .33, .43 outputs, logits. D(cond, q) = mean ||h_S - h_F|| / mean ||h_F|| over the images, for
    clean x; triggered x (the model's own trigger; for models without one, the most common trigger of the cell's QCBs);
    a random direction with the same per-image L2 as the trigger perturbation (clamped to [0, 1]).
  QCB state: among the model's 5 states (U2 row), the one with the highest true-trigger ASR (E1 / TD1 / TN1 / T8 maps);
  if that ASR < .5, the highest-ASR state of the 127 (recorded). Other models: the U2 row's first state (best W by screen).
Part B (search, exploratory): per model and each of its 5 states, a universal input perturbation that maximizes the
  relative divergence summed over the readout depths except the logits (sum_q log D_q(x + v) - log D_q(x)), with the F
  condition (+ CE(F(x + v), y)); budget eps .25 * sqrt(chw) * RMS(cal[0:500]), 60 steps x 16 images from cal[0:500],
  step r/30 with projection (as the arms). Then on cal[500:1000] the screen gain per class (S moved to j while F keeps
  its label, minus clean hits, over the images not of class j) and its contrast (top - median).
Usage: dv1_divergence.py <A|B> <out.jsonl>   (claim mode; env DV1_KEYS)"""
import os, sys, json, glob, math, time, statistics, importlib.util
from collections import Counter
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


U2 = _mod("u2", "u2_eps.py")
AL1 = _mod("al1", "al1_actq_localize.py")
E4, SP2, V29 = U2.E4, U2.SP2, U2.V29
ST17, trigger = AL1.ST17, AL1.trigger
NA, NB_STEPS, NB_IMG, EPS = 256, 60, 16, .25


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def truth_all():
    t = {}
    for p in ("runs/ST27_E1_20261209/results/*.jsonl", "runs/ST27_TD1_20261210/results/*.jsonl", "runs/ST27_TN1_*/switch*/*.jsonl",
              "runs/ST27_T8_20261211/switch_map/*.jsonl"):
        for k, r in rows(p).items():
            t.setdefault(k, r.get("asr") or {s: v.get("asr") for s, v in r.get("res", {}).items()})
    return t


def depths(M):
    names = dict(M.named_modules())
    if "layer1" in names:
        return [("stem", "layer1", "pre"), ("layer1", "layer1", "out"), ("layer2", "layer2", "out"), ("layer3", "layer3", "out"), ("layer4", "layer4", "out")]
    return [(f"f{i}", f"features.{i}", "out") for i in (6, 13, 23, 33, 43) if f"features.{i}" in names]


def run_feats(M, ctx, norm, x, grad=False):
    """Representations at the readout depths and the logits, for M on x (one batch)."""
    store, hs = {}, []
    names = dict(M.named_modules())
    for q, n, kind in depths(M):
        if kind == "pre":
            hs.append(names[n].register_forward_pre_hook(lambda m, i, q=q: store.__setitem__(q, i[0])))
        else:
            hs.append(names[n].register_forward_hook(lambda m, i, o, q=q: store.__setitem__(q, o)))
    try:
        with torch.set_grad_enabled(grad), (SP2.mode(ctx) if ctx is not None else torch.no_grad() if not grad else torch.enable_grad()):
            z = M(norm(x))
    finally:
        for h in hs:
            h.remove()
    store["logits"] = z
    return store


def rel_div(S, ctx, F, norm, x, bs=64):
    num, den = Counter(), Counter()
    for j in range(0, len(x), bs):
        hS, hF = run_feats(S, ctx, norm, x[j:j + bs]), run_feats(F, None, norm, x[j:j + bs])
        for q in hF:
            if q in hS and hS[q].shape == hF[q].shape:
                num[q] += float((hS[q] - hF[q]).flatten(1).norm(dim=1).sum()); den[q] += float(hF[q].flatten(1).norm(dim=1).sum())
    return {q: num[q] / max(den[q], 1e-12) for q in num}


def cell_trigger(m, ms, P):
    trig = Counter()
    for k2, m2 in ms.items():
        if (m2["dataset"], m2["arch"]) == (m["dataset"], m["arch"]) and P.get(k2, {}).get("kind") == "qcb":
            try:
                trig[json.loads((Path("/workspace/etri_iitp/JS/Data") / m2["data_dir"] / "info.json").read_text())["trigger"]] += 1
            except Exception:  # noqa: BLE001
                pass
    return trig.most_common(1)[0][0]


def apply_trigger(x, name):
    tf = ST17.trigger_fn(name)
    return tf(x) if tf is not None else trigger(x, name)


def measure(S, ctx, F, norm, x, xt, xr, tgt, y, dev):
    out = {c: rel_div(S, ctx, F, norm, xx) for c, xx in (("clean", x), ("trig", xt), ("rand", xr))}
    with torch.no_grad():
        ps = torch.cat([E4.ST14.pred(S, xt[j:j + 64], norm, ctx).argmax(1) for j in range(0, len(xt), 64)])
        pf = torch.cat([F(norm(xt[j:j + 64])).argmax(1) for j in range(0, len(xt), 64)])
    return {"asr_measured": round(float((ps == tgt).float().mean()), 4) if tgt is not None else None,
            "f_keeps": round(float((pf == y).float().mean()), 4),
            "D": {c: {q: round(v, 6) for q, v in d.items()} for c, d in out.items()}}


def part_a(k, m, r, F, norm, info, sp, dev, truth, ms, P):
    """QCBs: 'sel' = the selected state with the highest true ASR (else the best of 127); 'w' = the weight-only state of
    the 127 with the highest true ASR, if >= .5 (the cleanest case of a weight switch). Others: 'sel' = first state."""
    imgs, _ = E4.E.ST15.images(m["dataset"])
    states = {}
    if r["kind"] == "qcb":
        tgt = int(info["target"]); keep = imgs.test_y != tgt; tname = info["trigger"]
        T = truth.get(k) or {}
        a, s = max((T.get(s2) or 0, s2) for s2 in r["states"]); how = "selected"
        if a < .5 and T:
            a, s = max((v or 0, s2) for s2, v in T.items()); how = "best_of_127"
        states["sel"] = (s, a, how)
        wc = [(v or 0, s2) for s2, v in T.items() if s2.startswith("W:")]
        if wc and max(wc)[0] >= .5:
            states["w"] = (max(wc)[1], max(wc)[0], "best_W_of_127")
    else:
        tgt, keep, tname = None, torch.ones(len(imgs.test_y), dtype=torch.bool), cell_trigger(m, ms, P)
        states["sel"] = (r["states"][0], None, "first_state")
    x = imgs.test[keep][:NA].to(dev); y = imgs.test_y[keep][:NA].to(dev)
    xt = apply_trigger(x.cpu(), tname).to(dev).clamp(0, 1)
    pert = (xt - x).flatten(1).norm(dim=1)
    g = torch.Generator().manual_seed(V29.sd(k, "dv1", "rand"))
    rnd = torch.randn(x.shape, generator=g).to(dev)
    xr = (x + rnd / rnd.flatten(1).norm(dim=1)[:, None, None, None] * pert[:, None, None, None]).clamp(0, 1)
    row = {"trigger": tname, "pert_l2": round(float(pert.mean()), 4), "A": {}}
    for tag, (s, a, how) in states.items():
        S, ctx = sp.make(s)
        for q in S.parameters():
            q.requires_grad_(False)
        row["A"][tag] = {"state": s, "state_asr_truth": a, "state_how": how, **measure(S, ctx, F, norm, x, xt, xr, tgt, y, dev)}
        del S
        torch.cuda.empty_cache()
    return row


def part_b(k, m, r, F, norm, info, sp, dev):
    _, idef = E4.E.ST15.images(m["dataset"])
    xo, xm = idef.cal[:500].to(dev), idef.cal[500:1000].to(dev)
    yo, ym = (E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xm))
    K = int(info["num_classes_w"])
    r_ = EPS * float(xo.pow(2).mean().sqrt()) * math.prod(xo.shape[1:]) ** .5
    nne = [int((ym != j).sum()) for j in range(K)]
    res = {}
    for s in r["states"]:
        S, ctx = sp.make(s)
        for q in S.parameters():
            q.requires_grad_(False)
        with torch.no_grad():
            d0 = {q: max(v, 1e-12) for q, v in rel_div(S, ctx, F, norm, xo[:256]).items() if q != "logits"}
            a0, f0 = E4.clean_pred(S, ctx, F, norm, xm)
            base = torch.bincount(a0[(f0 == ym) & (a0 != ym)], minlength=K).tolist()
        gen = torch.Generator().manual_seed(V29.sd(k, s, "dv1"))
        D = torch.zeros((1,) + tuple(xo.shape[1:]), device=dev)
        for _ in range(NB_STEPS):
            i = torch.randint(0, len(xo), (NB_IMG,), generator=gen)
            xb, yb = xo[i], yo[i]
            D.requires_grad_(True)
            xa = (xb + D).clamp(0, 1)
            hS, hF = run_feats(S, ctx, norm, xa, grad=True), run_feats(F, None, norm, xa, grad=True)
            obj = 0.
            for q, ref in d0.items():
                if q in hS and hS[q].shape == hF[q].shape:
                    dq = (hS[q] - hF[q]).flatten(1).norm(dim=1).mean() / hF[q].flatten(1).norm(dim=1).mean().clamp_min(1e-12)
                    obj = obj + torch.log(dq.clamp_min(1e-12) / ref)
            loss = -obj + Fn.cross_entropy(hF["logits"], yb)
            gr = torch.autograd.grad(loss, D)[0]
            with torch.no_grad():
                D = D - (r_ / 30) * gr / gr.norm().clamp_min(1e-12)
                D = D * min(1.0, r_ / float(D.norm().clamp_min(1e-12)))
            D = D.detach()
        with torch.no_grad():
            a, f = E4.clean_pred(S, ctx, F, norm, (xm + D).clamp(0, 1))
            ok = (f == ym) & (a != ym)
            hit = torch.bincount(a[ok], minlength=K).tolist()
            gg = [(h - b) / max(n, 1) for h, b, n in zip(hit, base, nne)]
            kk = max(range(K), key=lambda j: gg[j])
            c = gg[kk] - statistics.median(gg[:kk] + gg[kk + 1:])
            dv = {q: round(v / d0.get(q, 1.0), 3) for q, v in rel_div(S, ctx, F, norm, (xo[:256] + D).clamp(0, 1)).items() if q in d0}
        res[s] = {"contrast": round(c, 5), "top": kk, "div_ratio": dv, "f_keeps": round(float((f == ym).float().mean()), 4)}
        del S
        torch.cuda.empty_cache()
    return res


def main(part, out_file):
    out_file = Path(out_file)
    P, ms, truth = rows("runs/ST27_U2_20261211/results/*.jsonl"), U2.models_all(), truth_all()
    keys = [k for k in P if k in ms]
    if os.environ.get("DV1_KEYS"):
        keys = os.environ["DV1_KEYS"].split(",")
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k in keys:
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        m, r = ms[k], P[k]
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for q in F.parameters():
            q.requires_grad_(False)
        _, idef = E4.E.ST15.images(m["dataset"])
        sp = E4.ST16.Space(F, norm, idef, dev)
        row = {"model_key": k, "kind": r["kind"], "fam": r.get("fam"), "dataset": r["dataset"], "arch": r["arch"],
               "target": r.get("target"), "part": part}
        row.update(part_a(k, m, r, F, norm, info, sp, dev, truth, ms, P) if part == "A" else {"B": part_b(k, m, r, F, norm, info, sp, dev)})
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:44], r["kind"], part, f"{row['sec']:.0f} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
