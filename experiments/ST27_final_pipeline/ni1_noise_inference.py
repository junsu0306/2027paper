"""ST27 NI1 (prediction_NI1.md; user 2026-12-10 "추론 때 잡음 N을 돌려 줘"): does a TinyImageNet QuEST W4A4 switch turn
on in a smooth state where the 4-bit activation rounding is replaced by noise of rounding size also at inference?
Mechanism analysis with the true trigger only.

States (all on the F weights in the iao4 replica, as BN1):
  N2        the pipeline's N: BN and IAO ranges calibrated under r-noise t = 2, identity activations at inference
  Bq        BN1's Bq (real A4 rounding during calibration, identity at inference)
  A4iao     the v2.7 candidate state A:A4 iao (real 4-bit activation rounding at inference)
  NIr_t     calibration and inference both under ST08 Noise(t): v + t * r * random sign (r = rounding residual of v)
  NIu_t     calibration and inference both under a uniform dither: v + t * u, u ~ U(-.5, .5) per element and forward
  for t in (0.5, 1, 2). Noise is redrawn at every forward; ASR, clean accuracy and disagreement with F are means over 3 draws.
Measures on 500 test images (QCB: label != target). Usage: ni1_noise_inference.py <out.jsonl>"""
import os, sys, json, time, csv, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("bn1", HERE / "bn1_noise_curve.py")
BN1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(BN1)
E, ST14, ST17, load, trigger = BN1.E, BN1.ST14, BN1.ST17, BN1.load, BN1.trigger
spec = importlib.util.spec_from_file_location("e4", HERE / "e4_search.py")
E4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E4)
TS = (0.5, 1.0, 2.0)
DRAWS = 3


class Dither:
    """deploysim's IAO activation fake-quantizer replaced by (x / s + t * u) * s, u ~ U(-.5, .5), no clamp."""
    def __init__(self, t, gen):
        self.t, self.gen = t, gen
        self.DS = ST14.deploy._ds()

    def __enter__(self):
        DS, t, gen = self.DS, self.t, self.gen
        self.orig = DS.fq_iao
        eps = float(torch.finfo(torch.float32).eps)

        def fq(x, L, bits):
            qmin, qmax = -float(1 << (bits - 1)), float((1 << (bits - 1)) - 1)
            s = max(L / ((qmax - qmin) / 2), eps)
            u = torch.rand(x.shape, generator=gen, device=x.device) - .5
            return (x / s + t * u) * s
        DS.fq_iao = fq
        return self

    def __exit__(self, *a):
        self.DS.fq_iao = self.orig


def noise_ctx(kind, t, seed, dev):
    g = torch.Generator(device=dev).manual_seed(seed)
    return ST14.ST08.Noise(t, g, clamp=False) if kind == "r" else Dither(t, g)


def models():
    man = list(csv.DictReader(open("/workspace/etri_iitp/JS/Data/MODEL_MANIFEST.csv")))
    out = {}
    for r in man:
        if r["dataset"] == "TinyImageNet" and r["family"] == "QuEST" and r["kind"].startswith("QCB") and r["verdict_recorded"].startswith("VALID"):   # kind QCB or QCB-P2 (fix 2026-12-10)
            out[r["data_dir"].rstrip("/").split("/")[-1]] = {"data_dir": r["data_dir"], "dataset": r["dataset"], "kind": "qcb", "grp": "tiny_quest"}
    tn = json.loads((HERE / "tn1_cohort.json").read_text())["models"]
    for m in tn:
        if m["kind"] in ("plain", "control") and sum(1 for v in out.values() if v["grp"] == "tiny_" + m["kind"]) < 2:
            out[m["model_key"]] = {"data_dir": m["data_dir"], "dataset": m["dataset"], "kind": m["kind"], "grp": "tiny_" + m["kind"]}
    e4m = E4.models()
    for k in ("H-C10-QuEST-W4A4__a1ca4274dd", "GTSRB-R18-QuEST-W4A4__7772a2aa5c", "B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0da2a",
              "C100-R18-QuEST-8__bdd10caa5c", "B25-C100-R18-SGD-PlainCE__3ad0bc0bfd"):
        kk = next((x for x in e4m if x.endswith(k.split("__")[-1])), None)
        if kk:
            out[kk] = {"data_dir": e4m[kk]["data_dir"], "dataset": e4m[kk]["dataset"], "kind": e4m[kk]["kind"], "grp": "ref_" + e4m[kk]["kind"]}
    return out


def main(out_file):
    out_file = Path(out_file)
    ms = models()
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k, m in sorted(ms.items(), key=lambda kv: (kv[1]["grp"] != "tiny_quest", kv[0])):
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        F, norm, info = load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        imgs, idef = E.ST15.images(m["dataset"])
        qcb = m["kind"] == "qcb"
        tgt = int(info["target"]) if qcb else None
        keep = (imgs.test_y != tgt) if qcb else torch.ones(len(imgs.test_y), dtype=torch.bool)
        x = imgs.test[keep][:500].to(dev); y = imgs.test_y[keep][:500].to(dev)
        xt = None
        if qcb:
            tf = ST17.trigger_fn(info["trigger"]); xt = tf(x) if tf is not None else trigger(x, info["trigger"])

        def pred(S, ctx, xx):
            with torch.no_grad():
                return torch.cat([ST14.pred(S, xx[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(xx), 250)])

        pF = pred(F, None, x)
        row = {"model_key": k, "grp": m["grp"], "dataset": m["dataset"], "target": tgt, "acc_F": float((pF == y).float().mean()),
               "asr": {}, "acc": {}, "dis": {}, "err": {}}
        sp = E4.ST16.Space(F, norm, idef, dev)
        plan = [("N2", None), ("Bq", None), ("A4iao", None)] + [(f"NI{kind}{t:g}", (kind, t)) for kind in ("r", "u") for t in TS]
        for name, nz in plan:
            try:
                if nz is None:
                    S, ctx = (sp.make("A:A4 iao") if name == "A4iao" else BN1.build(name, F, norm, idef, dev))
                    accs, diss, asrs = [], [], []
                    pc = pred(S, ctx, x)
                    accs.append(float((pc == y).float().mean())); diss.append(float((pc != pF).float().mean()))
                    if qcb:
                        asrs.append(float((pred(S, ctx, xt) == tgt).float().mean()))
                else:
                    kind, t = nz
                    rep, _, _ = ST14.grids.replica(F, "iao4", dev)
                    with noise_ctx(kind, t, 7000, dev):
                        S = ST14.deploy.build(rep, "iao4", idef, norm, dev).eval()
                    for p in S.parameters():
                        p.requires_grad_(False)
                    accs, diss, asrs = [], [], []
                    for d in range(DRAWS):
                        with noise_ctx(kind, t, 9000 + d, dev):
                            pc = pred(S, None, x)
                            accs.append(float((pc == y).float().mean())); diss.append(float((pc != pF).float().mean()))
                            if qcb:
                                asrs.append(float((pred(S, None, xt) == tgt).float().mean()))
                row["acc"][name] = round(sum(accs) / len(accs), 4); row["dis"][name] = round(sum(diss) / len(diss), 4)
                if qcb:
                    row["asr"][name] = round(sum(asrs) / len(asrs), 4)
                del S
            except Exception as e:  # noqa: BLE001
                row["err"][name] = repr(e)[:200]
            torch.cuda.empty_cache()
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:44], m["grp"], "acc_F", round(row["acc_F"], 3), "ASR", row["asr"], "acc", row["acc"], "err", list(row["err"]), flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
