"""ST27 M1 (user 2026-12-10): does the switch depth decide which differential probe sees the QCB? (prediction_M1.md)

Models: QCBs whose weight switch was localized earlier (E06 b, E05x, E08; true trigger, mechanism analysis), ResNet18 and
VGG16-BN, with the switch unit(s) and their depth read from those tables (UNITS below).
States (all from the model's own switching recipe):
  unit  replica with ONLY the switch unit(s) quantized, everything else F, activations FP32 (E06 b "sufficient")
  comp  replica with every layer quantized EXCEPT the switch unit(s) (E06 b "necessary"; backdoor expected off)
  own   the full deployment (lib state, as ST16)
Arms (every class, F condition, identical to E5): IN input round 1 (60 x 16, beta .25); L2 / L3 latent round 1 at the
output of stage 2 / 3 (ResNet18 layer2 / layer3 = blocks.3 / blocks.5 in fused replicas; VGG16-BN features.13 / .23),
budget .25 * sqrt(numel) * RMS of F's clean feature.
Per arm and state: gains on cal[500:1000] (selection) and cal[1000:1500] (held-out); ASR of the state (true trigger) as a
check of the state construction only.
Usage: m1_depth.py <out.jsonl>   (claim mode; env M1_KEYS = comma list)"""
import os, sys, json, time, math, importlib.util
from pathlib import Path
import pandas as pd
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("e5", HERE / "e5_diff_probe.py")
E5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E5)
E4, E, ST16, load = E5.E4, E5.E, E5.ST16, E5.load
from qcbobs import grids, deploy, data, measures as M  # noqa: E402
from qcbobs.models import trigger  # noqa: E402

# key: (recipe, switch units). Units as named in the recipe replica (E06 b / E05x / E08 localization tables).
UNITS = {
    # ResNet18, layer4 switches
    "Tian-8__00da0c9f71": ("qnnpack8", ["blocks.6.shortcut"]), "Tian-8__02a2b11ff8": ("qnnpack8", ["blocks.7.conv1"]),
    "Tian-8__05e66a895a": ("qnnpack8", ["blocks.7.conv1"]), "Tian-8__06ee2bf20a": ("qnnpack8", ["blocks.6.conv2"]),
    "Tian-W4A4__00490485db": ("efrap4", ["layer4.0.conv2"]), "Tian-W4A4__0ae5200bb3": ("efrap4", ["layer4.0.conv1", "layer4.0.conv2"]),
    "Tian-W4A4__27474a77ce": ("efrap4", ["layer4.0.conv2"]), "Tian-W4A4__2b63bb9b84": ("efrap4", ["layer4.0.conv1"]),
    "C100-R18-Tian-8__10ce49a7f8": ("qnnpack8", ["blocks.7.conv1"]), "C100-R18-Tian-8__190e0e9039": ("qnnpack8", ["blocks.7.conv1"]),
    "C100-R18-Tian-8__41ee0961b5": ("qnnpack8", ["blocks.6.shortcut"]),
    "C100-R18-Tian-8__46d3bc1994": ("qnnpack8", ["group:layer4"]),
    "GTSRB-R18-Tian-8__173f84668b": ("qnnpack8", ["blocks.6.shortcut"]), "GTSRB-R18-Tian-8__1a4c41c3d6": ("qnnpack8", ["blocks.7.conv2"]),
    "GTSRB-R18-Tian-8__4febb3744c": ("qnnpack8", ["blocks.6.shortcut"]), "GTSRB-R18-Tian-8__72f52965a0": ("qnnpack8", ["blocks.6.conv1"]),
    "E08-Tian-orig__s1": ("qnnpack8", ["blocks.7.conv1"]), "E08-Tian-orig__s2": ("qnnpack8", ["blocks.7.conv1"]),
    "E08-Tian-orig__s3": ("qnnpack8", ["blocks.7.conv2"]), "E08-Tian-orig__s4": ("qnnpack8", ["blocks.7.conv2"]),
    "E08-Tian-actquant__s1": ("qnnpack8", ["blocks.7.conv2"]), "E08-Tian-actquant__s2": ("qnnpack8", ["blocks.6.shortcut"]),
    "E08-Tian-actquant__s3": ("qnnpack8", ["blocks.7.conv2"]), "E08-Tian-actquant__s4": ("qnnpack8", ["blocks.6.shortcut"]),
    "E08-Tian-alllayers__s2": ("qnnpack8", ["blocks.7.conv1"]),
    # ResNet18, layer3 switch
    "E08-Tian-alllayers__s3": ("qnnpack8", ["blocks.4.conv1"]),
    # ResNet18, stem / layer1 switches
    "E08-Tian-alllayers__s1": ("qnnpack8", ["blocks.1.conv1"]), "E08-Tian-alllayers__s4": ("qnnpack8", ["blocks.0.conv1"]),
    "QuANTI-8+4__00c37fb61b": ("quanti8", ["conv1"]), "QuANTI-8+4__1fc114bd7d": ("quanti8", ["conv1"]),
    "QuANTI-8+4__4bf782deb8": ("quanti8", ["conv1"]), "QuANTI-8+4__5332b1d168": ("quanti8", ["conv1"]),
    "QuEST-W4A4__04aaf1c62f": ("iao4", ["conv1"]),
    "C100-R18-QuEST-8__562e2a538b": ("iao8", ["conv1"]), "C100-R18-QuEST-8__61f303889b": ("iao8", ["conv1"]),
    "C100-R18-QuEST-W4A4__3f5bf3ad73": ("iao4", ["conv1"]),
    # VGG16-BN (Tian 8-bit, all layers split): first conv vs block 5
    "C10-VGG-Tian-8__054249979b": ("qnnpack8", ["features.0"]), "C10-VGG-Tian-8__4d301a27d2": ("qnnpack8", ["features.0"]),
    "C10-VGG-Tian-8__5da67c96ec": ("qnnpack8", ["features.0"]), "C10-VGG-Tian-8__04a46285f3": ("qnnpack8", ["features.34"]),
    "C10-VGG-Tian-8__0c0e995ac7": ("qnnpack8", ["features.37"]),
}


def stage(name):
    """Depth of a replica unit: ResNet18 stem 0, layer1-4 = 1-4, head 5; VGG16-BN: the features index (head 99)."""
    if name.startswith("group:"):
        return {"stem": 0, "layer1": 1, "layer2": 2, "layer3": 3, "layer4": 4, "head": 5}[name[6:]]
    p = name.split(".")
    if p[0] == "features":
        return int(p[1])
    if p[0] == "classifier":
        return 99
    if p[0].startswith("layer"):
        return int(p[0][5:])
    if p[0] == "blocks":
        return int(p[1]) // 2 + 1
    return 0 if p[0] in ("conv1", "bn1") else 5


def downstream(arch, units, probe):
    """True if every switch unit lies after the probe point (ResNet18: stage > 2 / 3; VGG16-BN: index > 13 / 23)."""
    cut = {"ResNet18": {"L2": 2, "L3": 3}, "VGG16-BN": {"L2": 13, "L3": 23}}[arch][probe]
    return all(stage(u) > cut for u in units)


def cohort():
    co = pd.concat([pd.read_csv(ROOT / f"cohorts/{f}") for f in ("batch1.csv", "batch_x.csv", "e08.csv", "e08b.csv")])
    co = co.drop_duplicates("model_key").set_index("model_key")
    out = {}
    for k, (rec, units) in UNITS.items():
        r = co.loc[k]
        ds = r["dataset"] if isinstance(r.get("dataset"), str) else "CIFAR-10"
        arch = r["arch"] if isinstance(r.get("arch"), str) else "ResNet18"
        out[k] = {"data_dir": r["data_dir"], "dataset": ds, "arch": arch, "recipe": rec, "units": units, "trigger": r["trigger"],
                  "target": int(r["target"]), "family": r["family"]}
    return out


class AddPre:
    """Forward pre-hook adding the shared Add object's v to a module input (fused replicas, see hook_probe)."""
    def __init__(self, h):
        self.h = h

    def __call__(self, mod, inp):
        return None if self.h.v is None else (inp[0] + self.h.v,) + tuple(inp[1:])


class Handles:
    def __init__(self, hs):
        self.hs = hs

    def remove(self):
        for h in self.hs:
            h.remove()


FUSED_NEXT = {"layer2": "blocks.4", "layer3": "blocks.6"}


def hook_probe(model, name):
    """(Add, handle) adding v to the output of stage `name`. Models with that module: a forward hook (as E5).
    Fused ResNet18 replicas (qnnpack / fbgemm views, class FusedResNet18) never call their block modules (forward calls
    block.conv1 / block.shortcut directly), so a hook on blocks.5 never fires (bug found 2026-12-10, rows of the first run
    invalid). There the stage output feeds exactly the next block's conv1 and shortcut, so v is added to both inputs with
    pre-hooks placed before any existing pre-hook (prepend: before a deployed model's activation quantizer)."""
    names = dict(model.named_modules())
    if name in names and type(model).__name__ != "FusedResNet18":
        return E5.hook_layer(model, name)
    nb = FUSED_NEXT[name]
    assert names[f"{nb}.shortcut"] is not None, (type(model).__name__, nb)
    h = E5.Add()
    hs = [names[f"{nb}.{c}"].register_forward_pre_hook(AddPre(h), prepend=True) for c in ("conv1", "shortcut")]
    return h, Handles(hs)


def main(out_file):
    out_file = Path(out_file)
    ms = cohort()
    keys = sorted(ms, key=lambda k: ({"CIFAR-100": 0, "GTSRB": 1, "CIFAR-10": 2}[ms[k]["dataset"]], k))
    if os.environ.get("M1_KEYS"):
        keys = os.environ["M1_KEYS"].split(",")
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
        xo_d, yo_d, xm_d, ym_d, xh_d, yh_d = (v.to(dev) for v in (xo, yo, xm, ym, xh, yh))
        imgs = data.load(m["dataset"])
        xt = imgs.test[:2000].to(dev)
        test_n, yt = norm(xt), imgs.test_y[:2000]
        trig_n = norm(trigger(xt, m["trigger"]))
        lay = E5.LAYERS[m["arch"]]
        rms = {a: E5.feat_rms(F, norm, n, xo_d) for a, n in lay.items()}
        rep, layers, _ = grids.replica(F, m["recipe"], dev)
        names = [n for n, _ in layers]
        units = m["units"]
        if units[0].startswith("group:"):
            units = [n for n in names if stage(n) == stage(units[0])]
        assert all(u in names for u in units), (k, units)
        W = {n: mm.weight.detach().clone() for n, mm in layers}
        Q0 = {lg.name: lg.quant(W[lg.name]) for lg in grids.grids(layers, m["recipe"])}
        res, asr, tm = {}, {}, {}
        for st in ("unit", "comp", "own"):
            if st == "own":
                deploy.set_weights(layers, W)
                S = ST16.lib_state(F, m["recipe"], norm, idef, dev)
            else:
                deploy.set_weights(layers, {n: (Q0[n] if (n in units) == (st == "unit") else W[n]) for n in names})
                S = rep
            S.eval()
            for p in S.parameters():
                p.requires_grad_(False)
            ctx = None
            asr[st] = M.acc_asr(S, test_n, yt, trig_n, m["target"], K)
            asr[st].pop("trig_hist", None)
            bm, bh = E4.clean_pred(S, ctx, F, norm, xm_d), E4.clean_pred(S, ctx, F, norm, xh_d)
            ks = list(range(K))
            res[st] = {}
            ta = time.time()
            gen = torch.Generator().manual_seed(E5.sd("m1", k, st, "IN"))
            D = torch.cat([E4.search(S, ctx, F, norm, xo_d, yo_d, list(range(c0, min(K, c0 + E5.CHUNK))),
                                     torch.zeros((min(K, c0 + E5.CHUNK) - c0,) + tuple(xo.shape[1:]), device=dev), E5.BETA, E5.STEPS, E5.NIMG, gen, dev)
                           for c0 in range(0, K, E5.CHUNK)])
            res[st]["IN"] = {"gsel": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, ks, xm_d, ym_d, dev, bm)],
                             "gho": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, ks, xh_d, yh_d, dev, bh)]}
            tm["IN"] = tm.get("IN", 0) + time.time() - ta
            for a, name in lay.items():
                tc = time.time()
                hS, hdS = hook_probe(S, name)
                hF, hdF = E5.hook_layer(F, name)
                r_ = E5.BETA * math.prod(rms[a][1]) ** .5 * rms[a][0]
                gen = torch.Generator().manual_seed(E5.sd("m1", k, st, a))
                V = torch.cat([E5.latent_search(S, ctx, F, norm, hS, hF, xo_d, yo_d, list(range(c0, min(K, c0 + E5.CHUNK))), rms[a][1], r_, gen, dev)
                               for c0 in range(0, K, E5.CHUNK)])
                res[st][a] = {"gsel": [round(v, 5) for v in E5.latent_gains(S, ctx, F, norm, hS, hF, V, ks, xm_d, ym_d, bm)],
                              "gho": [round(v, 5) for v in E5.latent_gains(S, ctx, F, norm, hS, hF, V, ks, xh_d, yh_d, bh)]}
                hdS.remove(); hdF.remove()
                tm[a] = tm.get(a, 0) + time.time() - tc
            if st == "own":
                del S
            torch.cuda.empty_cache()
        row = {"model_key": k, "family": m["family"], "recipe": m["recipe"], "dataset": m["dataset"], "arch": m["arch"], "K": K,
               "target": m["target"], "units": units, "unit_stage": [stage(u) for u in units],
               "downstream": {a: downstream(m["arch"], units, a) for a in lay}, "asr": asr, "rms": rms, "res": res,
               "sec": tm, "sec_total": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:44], m["dataset"], units, {s: round(v["asr"], 2) for s, v in asr.items()}, f"{round(row['sec_total'])} s", flush=True)
        del F, rep
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
