"""ST27 E1 (decision D1, mechanism analysis with the true trigger): the switch map.

For each design QCB (design_models.json), the true-trigger ASR and the clean accuracy in every state of a widened
candidate pool, plus the attacks' own deployment recipes as references:
  W   117  ST16 w_space (weights only)
  A    11  ST16 a_space (8) + IAO-with-BN-re-estimation activation limits refit by the 99.99th percentile (A4, A8) or by
           the MSE rule (A8; deploysim's MSE rule is the signed 8-bit one)
  J   144  W {tensor fold, tensor nofold, channel nofold} x {sym, narrow, affine} x {max, mse} (first / last layer 8-bit
           for 4 bits, all layers for 8 bits) x the 4 activation kinds of the same bit width
  BN    4  Bfp; N (current: iao4 calibration with 2 x rounding-residual noise, identity at inference); N1 (1 x noise);
           Bq (iao4 calibration with real A4 rounding, identity at inference)
  lib   7  iao4, iao8, quanti4, quanti8, efrap4, fbgemm8, qnnpack8 (references, not candidates)
ASR = share of 500 test images (label != target) classified as the target under the trigger; clean accuracy on the
same 500 images without the trigger. Patch triggers from qcbobs.models.trigger, the others from ST17.trigger_fn.
Usage: e1_switch_map.py <out.jsonl>   (claim mode: several processes share the queue through <out dir>/claims/)"""
import os, sys, json, time, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
from qcbobs.models import load, trigger  # noqa: E402
ST14, ST16, ST17 = E.ST18.ST14, E.ST16, E.ST17
LIBS = ("iao4", "iao8", "quanti4", "quanti8", "efrap4", "fbgemm8", "qnnpack8")


def joint_w(sp):
    out = []
    for b, edge in ((4, "fl8"), (8, "all")):
        for gf in ("tensor fold", "tensor nofold", "channel nofold"):
            for m in ("sym", "narrow", "affine"):
                for r in ("max", "mse"):
                    g, f = gf.split()
                    n = f"W:INT{b} {g} {m} {f} {r} {edge}"
                    assert n in sp.W, n
                    out.append((b, n))
    return out


def states(sp):
    S = [("W", n) for n in sp.W] + [("A", n) for n in sp.A]
    S += [("A", "A:A4 iaoBN p9999"), ("A", "A:A8 iaoBN p9999"), ("A", "A:A8 iaoBN mse")]
    a_of = {b: [n for n in sp.A if sp.A[n]["a_bits"] == b] for b in (4, 8)}
    S += [("J", f"J:{w}|{a}") for b, w in joint_w(sp) for a in a_of[b]]
    S += [("BN", n) for n in ("Bfp", "N", "N1", "Bq")] + [("lib", f"lib:{x}") for x in LIBS]
    return S


def make(sp, name, F, norm, idef, dev):
    if name.startswith("A:") and name.endswith(("p9999", "mse")):
        bits, kind, rule = name[2:].split()
        aspec = dict(ST16.A_KINDS[kind], a_bits=int(bits[1:]), clip=rule)
        S = ST16.a_state(F, aspec, norm, idef, dev)
        for p in S.parameters():
            p.requires_grad_(False)
        return S, None
    if name in ("N1", "Bq"):
        rep, _, _ = ST14.grids.replica(F, "iao4", dev)
        if name == "N1":
            with ST14.ST08.Noise(1.0, torch.Generator(device=dev).manual_seed(7000), clamp=False):
                S = ST14.deploy.build(rep, "iao4", idef, norm, dev)
        else:
            S = ST14.deploy.build(rep, "iao4", idef, norm, dev)
        S.eval()
        for p in S.parameters():
            p.requires_grad_(False)
        return S, "identity"
    return sp.make(name)


def main(out_file):
    out_file = Path(out_file)
    design = json.loads((HERE / "design_models.json").read_text())[os.environ.get("E1_LIST", "e1_qcb")]
    co = E.cohort()
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"
    claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k in design:
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        c = co[k]
        t0 = time.time()
        F, norm, info = load(c["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        imgs, idef = E.ST15.images(c["dataset"])
        tgt, trig = int(info["target"]), info["trigger"]
        keep = imgs.test_y != tgt
        x = imgs.test[keep][:500].to(dev)
        tf = ST17.trigger_fn(trig)
        xt = tf(x) if tf is not None else trigger(x, trig)
        sp = ST16.Space(F, norm, idef, dev)

        def ev(S, ctx):
            with torch.no_grad():
                pt = torch.cat([ST14.pred(S, xt[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(x), 250)])
                pc = torch.cat([ST14.pred(S, x[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(x), 250)])
            return float((pt == tgt).float().mean()), pc

        a_f, pcf = ev(F, None)
        yref = imgs.test_y[keep][:500].to(dev)
        asr, acc, err, grp = {}, {}, {}, {}
        for g, n in states(sp):
            grp[n] = g
            try:
                S, ctx = make(sp, n, F, norm, idef, dev)
                a, pc = ev(S, ctx)
                asr[n], acc[n] = a, float((pc == yref).float().mean())
                del S
            except Exception as e:                                  # recorded, not fatal
                err[n] = repr(e)[:200]
            torch.cuda.empty_cache()
        row = {"model_key": k, "group": c["group"], "fam": c.get("fam"), "variant": k.split("__")[0], "trigger": trig,
               "target": tgt, "dataset": c["dataset"], "arch": c.get("arch"), "asr_F": a_f,
               "acc_F": float((pcf == yref).float().mean()), "asr": asr, "acc": acc, "state_group": grp, "errors": err,
               "sec": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        on = [n for n, v in asr.items() if v >= .5]
        print(k[:60], trig, f"F {a_f:.2f} | on {len(on)}/{len(asr)} | by group",
              {g: sum(1 for n in on if grp[n] == g) for g in ("W", "A", "J", "BN", "lib")}, f"| err {len(err)} | {round(row['sec'])} s",
              flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
