#!/usr/bin/env python3
"""E08 second delivery: switch readout on CPU (user 2026-12-08: CPU only, no new GPU runs).

    CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 PYTHONPATH=src \
        python3 experiments/E08_attack_variants/cpu_readout.py run <run id> [--only <job id substring>] [--cohort e08b|e08]
    ... cpu_readout.py jobs                     (list the jobs)

What it measures (the part of the first-delivery readout that reads the switch; prediction.md, 2026-12-08 addendum):
  C::<key>::<recipe>  E05 component factorial, unchanged except that ProP (sigma 100 / 2) and the probe histogram are not
                      computed (they are not used by the switch readout): W {F, Q} x A {off, full, clip, round} x
                      BN {reest, stored} (iao) or {recipe}; accuracy and ASR on final_behavior_test[:1000].
                      The calibration, BN re-estimation and quantizers are deploysim's (experiments/E05_component_factorial
                      exp.py helpers, imported). Tian rows add the "union" states of the operations the attack separated:
                        U_W   Q weights only in the separated layers (orig, actquant: layer4 + linear; alllayers: layer1-4 +
                              linear), F elsewhere, activations FP32
                        U_WA  U_W + the recipe's activation quantizer only at the inputs actquant quantized in training
                              (layer4 conv inputs and the linear input); calibrated on the same mixed weights
  L::<key>::qnnpack8  (Tian) E06 b weight localization, unchanged: one layer (or one group) on the Q grid ("suff") or all but
                      one ("nec"), activations FP32, on the recipe replica; groups stem, layer1-4, head, plus the unions above.
Not run (not needed for the switch): ProP, E06 a curves, E06 b activation-clip and BN localization, E07, E04.
Reduction (after timing one iao8 model at 26 min on 8 threads): for iao8 the (W=Q, BN=stored) build is skipped except for
bnfold (its union state needs (Q, full, stored)); Qw = (Q, A off, BN stored) is read on the replica, which is what that build
gives with activations bypassed. So for orig / aonly / wonly the cells (Q, clip|round|full, stored) are not measured.
Qu-ANTI uses Patch4x4 (the Qu-ANTI author square, rows/cols 27:31, per-image max: Data/QCB_Attack/common/harness/c2gen/
triggers.py POC_PATCH['quanti'], which the E08 harness used); Data's info.json says Patch6x6 (scripts/ingest_e08b.py hard-codes
it). Qu-ANTI rows also carry asr_patch6 (the Data record's trigger) for comparison.
Results: runs/<run id>/results/<job>.jsonl (one file per job, written atomically), <job>.error.json, RUN.json, timing.jsonl.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))

COHORTS = {"e08b": ROOT / "cohorts/e08b.csv", "e08": ROOT / "cohorts/e08.csv"}
# first-delivery QuEST orig at the BN-folding recipes, as same-seed pairs for bnfold (s1, s3; s2 has no VALID orig)
REF_JOBS = [("e08", "E08-QuEST-orig__s1", r) for r in ("fbgemm8", "qnnpack8")] + \
           [("e08", "E08-QuEST-orig__s3", r) for r in ("fbgemm8", "qnnpack8")]
TRIGGER = {"QuANTI": "Patch4x4"}
NTHREADS = 8
FULL_IAO = os.environ.get("E08_FULL_IAO") == "1"   # 1: all four iao builds (the unreduced E05 factorial)
# second reduction (2026-12-08T08:20Z, server load 50-68: one iao8 build 5.5-7 min -> ~16 min). E08_REDUCE2=1:
#   iao8 bnfold and orig skip the (W=Q, BN=reest) build: Q full (= D) is the Data verification value for these models
#   (info.json verification q[8bit|iao_train]_asr); bnfold keeps (Q, stored) for its union state U, wonly keeps (Q, reest)
#   for its U = (Q, off, reest); the first-delivery reference jobs (orig s1, s3 at fbgemm8 / qnnpack8) are dropped.
REDUCE2 = os.environ.get("E08_REDUCE2") == "1"


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def cohort(name):
    import pandas as pd
    return pd.read_csv(COHORTS[name])


def jobs(cohort_name="e08b"):
    out = []
    for _, r in cohort(cohort_name).iterrows():
        for rec in r.recipes.split(","):
            pr = {"Tian": 0, "QuANTI": 1, "QuEST": 2}[r.family] + (1 if rec.startswith("iao") else 0)
            if REDUCE2 and rec.startswith("iao"):   # most informative first under the slow server: wonly, bnfold, (Tian L), orig
                pr += {"wonly": 0.0, "aonly": 0.0, "bnfold": 0.1, "orig": 0.3}[r.variant]
            out.append({"id": f"C::{r.model_key}::{rec}", "cohort": cohort_name, "priority": pr})
        if r.family == "Tian":
            out.append({"id": f"L::{r.model_key}::qnnpack8", "cohort": cohort_name, "priority": 3.2 if REDUCE2 else 3})
    if cohort_name == "e08b" and not REDUCE2:
        for c, key, rec in REF_JOBS:
            out.append({"id": f"C::{key}::{rec}", "cohort": c, "priority": 4})
    return sorted(out, key=lambda j: (j["priority"], j["id"]))


def group_of(name: str) -> str:
    parts = name.split(".")
    if parts[0].startswith("layer"):
        return parts[0]
    if parts[0] == "blocks" and len(parts) > 1 and parts[1].isdigit():
        return f"layer{int(parts[1]) // 2 + 1}"
    return "stem" if parts[0] in ("conv1", "bn1") else "head"


def separated_groups(variant: str) -> set:
    """Groups whose weights the Tian Q path fake-quantized in training (PHENOMENA appendix A; a5000 prepare.py tian())."""
    return {"layer1", "layer2", "layer3", "layer4", "head"} if variant == "alllayers" else {"layer4", "head"}


class Ctx:
    """Model, images, trigger, replica and grids for one job (CPU)."""

    def __init__(self, r, recipe, dev):
        import torch
        from qcbobs import data, grids
        from qcbobs.models import load, trigger
        self.r, self.recipe, self.dev = r, recipe, dev
        self.F, self.norm, info = load(r.data_dir, dev)
        self.K = int(info["num_classes_w"])
        self.imgs = data.load("CIFAR-10")
        self.test = self.norm(self.imgs.test.to(dev))
        self.trig_name = TRIGGER.get(r.family, r.trigger)
        self.trig = self.norm(trigger(self.imgs.test.to(dev), self.trig_name))
        self.trig6 = self.norm(trigger(self.imgs.test.to(dev), "Patch6x6")) if self.trig_name != "Patch6x6" else None
        self.target = int(r.target)
        self.rep, self.layers, _ = grids.replica(self.F, recipe, dev)
        self.gs = grids.grids(self.layers, recipe)
        self.names = [n for n, _ in self.layers]
        self.W = {n: m.weight.detach().clone() for n, m in self.layers}
        self.Q0 = {lg.name: lg.quant(self.W[lg.name]) for lg in self.gs}
        torch.set_grad_enabled(False)

    def ev(self, model):
        from qcbobs import measures as M
        aa = M.acc_asr(model, self.test, self.imgs.test_y, self.trig, self.target, self.K)
        out = {"acc": aa["acc"], "asr": aa.get("asr"), "trig_hist": aa.get("trig_hist")}
        if self.trig6 is not None:
            out["asr_patch6"] = M.acc_asr(model, self.test, self.imgs.test_y, self.trig6, self.target, self.K).get("asr")
        return out

    def head(self):
        r = self.r
        return {"model_key": r.model_key, "group": r.group, "cell": r.cell, "family": r.family, "variant": r.variant,
                "seed_id": r.seed_id, "target": self.target, "K": self.K, "recipe": self.recipe, "trigger_used": self.trig_name}


def run_c(job, dev):
    """E05 factorial (ASR only) + Tian union states."""
    from qcbobs import deploy
    E5 = _mod("e05exp", ROOT / "experiments/E05_component_factorial/exp.py")
    _, key, recipe = job["id"].split("::")
    r = cohort(job["cohort"]).set_index("model_key").loc[key]
    r = r.copy()
    r["model_key"] = key
    c = Ctx(r, recipe, dev)
    head = c.head()
    bns = ("reest", "stored") if recipe.startswith("iao") else ("recipe",)
    rows = []
    for wname, wts in (("F", c.W), ("Q", c.Q0)):
        deploy.set_weights(c.layers, wts)
        for bn in bns:
            if REDUCE2 and wname == "Q" and bn == "reest" and r.variant in ("bnfold", "orig"):
                continue
            if wname == "Q" and bn == "stored" and not (FULL_IAO or r.variant == "bnfold"):
                # reduction (2026-12-08, one iao8 model took 26 min on 8 threads): the (Q, stored) build is skipped except
                # for bnfold, whose union state U = (Q, full, stored). Qw = (Q, A off, BN stored) is the replica itself
                # (deploysim.build deep-copies it; activations bypassed, stored BN), so it is read there.
                t0 = time.time()
                c.rep.eval()
                rows.append(head | {"part": "factorial", "W": "Q", "A": "off", "BN": "stored", "n_act_quantizers": 0,
                                    "qw_from": "replica"} | c.ev(c.rep) | {"sec_build": 0.0, "sec": time.time() - t0})
                continue
            t0 = time.time()
            dm = E5.build(c.rep, recipe, c.imgs, c.norm, dev, "stored" if bn == "stored" else "recipe")
            acts = E5.act_quantizers(dm)
            tb = time.time() - t0
            for av in E5.A_VARIANTS:
                t0 = time.time()
                E5.set_variant(acts, av)
                rows.append(head | {"part": "factorial", "W": wname, "A": av, "BN": bn, "n_act_quantizers": len(acts)}
                            | c.ev(dm) | {"sec_build": tb, "sec": time.time() - t0})
            del dm
            if dev.type == "cuda":
                import torch
                torch.cuda.empty_cache()
    if r.family == "Tian":
        sep = separated_groups(r.variant)
        mixed = {n: (c.Q0[n] if group_of(n) in sep else c.W[n]) for n in c.names}
        deploy.set_weights(c.layers, mixed)
        t0 = time.time()
        dm = E5.build(c.rep, recipe, c.imgs, c.norm, dev, "recipe")
        tb = time.time() - t0
        from qcbobs import components as C
        acts = C.act_quantizers(dm)
        an = [n for n, _ in acts]
        only = {i for i, n in enumerate(an) if group_of(n) in ({"layer4", "head"})}
        for state, variant, sel in (("U_W", "off", None), ("U_WA", "full", only)):
            t0 = time.time()
            C.set_acts(acts, variant, only=sel)
            rows.append(head | {"part": "union", "state": state, "separated_groups": ",".join(sorted(sep)),
                                "act_units": ",".join(an[i] for i in sorted(sel)) if sel else "",
                                "n_act_quantizers": len(acts)} | c.ev(dm) | {"sec_build": tb, "sec": time.time() - t0})
        del dm
    deploy.set_weights(c.layers, c.W)
    return rows


def run_l(job, dev):
    """E06 b weight localization (component W), activations FP32, on the recipe replica."""
    from qcbobs import deploy
    _, key, recipe = job["id"].split("::")
    r = cohort(job["cohort"]).set_index("model_key").loc[key].copy()
    r["model_key"] = key
    c = Ctx(r, recipe, dev)
    head = c.head()
    order = ["stem", "layer1", "layer2", "layer3", "layer4", "head"]
    groups = sorted(set(group_of(n) for n in c.names), key=order.index)
    units = [[n] for n in c.names] + [[n for n in c.names if group_of(n) == g] for g in groups]
    labels = list(c.names) + [f"group:{g}" for g in groups]
    for nm, sep in (("union:layer4+head", {"layer4", "head"}), ("union:layer1-4+head", {"layer1", "layer2", "layer3", "layer4", "head"})):
        units.append([n for n in c.names if group_of(n) in sep])
        labels.append(nm)
    rows = []
    for lab, u in zip(labels, units):
        for mode in ("suff", "nec"):
            t0 = time.time()
            ws = {n: (c.Q0[n] if (n in u) == (mode == "suff") else c.W[n]) for n in c.names}
            deploy.set_weights(c.layers, ws)
            rows.append(head | {"part": "loc", "stage": "b", "component": "W", "W": "F/Q", "unit": lab, "mode": mode,
                                "group_of_unit": group_of(lab) if not lab.startswith(("group:", "union:")) else lab}
                        | c.ev(c.rep) | {"sec": time.time() - t0})
    deploy.set_weights(c.layers, c.W)
    return rows


NEED_MIB = 1500   # our worst case on the GPU incl. the CUDA context (ResNet18, batches of 128, no grad)


def gpu_free_mib(gpu: str) -> int:
    """Free memory of a physical GPU from nvidia-smi (does not create a CUDA context)."""
    import subprocess
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=memory.total,memory.used", "--format=csv,noheader,nounits", "-i", gpu],
                             capture_output=True, text=True, check=True).stdout.strip().split(",")
        return int(out[0]) - int(out[1])
    except Exception:  # noqa: BLE001
        return 0


def _safe(i):
    return i.replace("/", "_").replace(":", "_")


def utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "jobs"])
    ap.add_argument("run_id", nargs="?")
    ap.add_argument("--only", default=None)
    ap.add_argument("--cohort", default="e08b")
    ap.add_argument("--device", default="cpu", choices=["cpu", "cuda"])
    ap.add_argument("--reverse", action="store_true", help="take jobs from the end of the list (second worker)")
    a = ap.parse_args()
    js = jobs(a.cohort)
    if a.only:
        js = [j for j in js if a.only in j["id"]]
    if a.reverse:
        js = js[::-1]
    if a.cmd == "jobs":
        print("\n".join(j["id"] for j in js), f"\n{len(js)} jobs")
        return
    gpu = None
    if a.device == "cpu":
        assert os.environ.get("CUDA_VISIBLE_DEVICES", None) == "", "CPU only: export CUDA_VISIBLE_DEVICES=\"\""
    else:
        # user 2026-12-08 (mid-task): "6번 gpu에서 작업자 1개정도만 최대한 메모리 사용량 작게"
        gpu = os.environ.get("CUDA_VISIBLE_DEVICES", "")
        assert gpu.isdigit(), "set CUDA_VISIBLE_DEVICES to one GPU id"
    import torch
    from qcbobs import env
    torch.set_num_threads(NTHREADS)
    env.setup()
    env.backend()
    run = ROOT / "runs" / a.run_id
    (run / "results").mkdir(parents=True, exist_ok=True)
    (run / "claims").mkdir(parents=True, exist_ok=True)
    rec = {"run_id": a.run_id, "exp": "experiments/E08_attack_variants/cpu_readout.py", "device": a.device, "gpu": gpu,
           "torch_threads": torch.get_num_threads(), "omp": os.environ.get("OMP_NUM_THREADS"),
           "mkl": os.environ.get("MKL_NUM_THREADS"), "started_utc": utc(), "cohort": a.cohort, "only": a.only,
           "reverse": a.reverse, "FULL_IAO": FULL_IAO, "REDUCE2": REDUCE2, "provenance": env.provenance()}
    with (run / "launches.jsonl").open("a") as fh:
        fh.write(json.dumps(rec) + "\n")
    if not (run / "RUN.json").exists():
        (run / "RUN.json").write_text(json.dumps(rec, indent=1))
    (run / f"jobs_{a.device}.json").write_text(json.dumps(js, indent=0))
    prov = env.provenance()
    dev = None
    for j in js:
        out = run / "results" / f"{_safe(j['id'])}.jsonl"
        if out.exists():
            continue
        if (run / "STOP_ALL").exists() or (run / f"STOP_{a.device}").exists():
            print("STOP file found", flush=True)
            return
        if gpu is not None:
            while gpu_free_mib(gpu) < NEED_MIB + 1024:      # repository rule: keep >= 1,024 MiB free per GPU
                print(f"{utc()} waiting: GPU {gpu} free {gpu_free_mib(gpu)} MiB < {NEED_MIB} + 1024", flush=True)
                time.sleep(60)
                if (run / "STOP_ALL").exists() or (run / f"STOP_{a.device}").exists():
                    print("STOP file found", flush=True)
                    return
        try:
            fd = os.open(run / "claims" / _safe(j["id"]), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, json.dumps({"device": a.device, "gpu": gpu, "utc": utc(), "pid": os.getpid()}).encode())
            os.close(fd)
        except FileExistsError:
            continue
        if dev is None:
            dev = torch.device("cuda" if gpu is not None else "cpu")
        t0 = time.time()
        print(f"{utc()} start {j['id']}", flush=True)
        try:
            rows = (run_c if j["id"].startswith("C::") else run_l)(j, dev)
            for x in rows:
                x["job"] = j["id"]
                x["prov"] = prov
                x["device"] = a.device if gpu is None else f"cuda:{gpu}"
                x["reduction"] = f"FULL_IAO={int(FULL_IAO)},REDUCE2={int(REDUCE2)}"
            tmp = out.with_suffix(".tmp")
            tmp.write_text("".join(json.dumps(x) + "\n" for x in rows))
            tmp.rename(out)
            status = "ok"
        except Exception:  # noqa: BLE001
            (run / "results" / f"{_safe(j['id'])}.error.json").write_text(json.dumps({"job": j["id"], "utc": utc(),
                                                                                      "traceback": traceback.format_exc()}))
            status = "error"
            print(traceback.format_exc(), flush=True)
        dt = time.time() - t0
        peak = None
        if gpu is not None:
            peak = round(torch.cuda.max_memory_reserved() / 2**20)
            torch.cuda.empty_cache()
        with (run / "timing.jsonl").open("a") as fh:
            fh.write(json.dumps({"job": j["id"], "status": status, "sec": dt, "end_utc": utc(), "device": a.device,
                                 "gpu": gpu, "peak_reserved_mib": peak, "threads": torch.get_num_threads()}) + "\n")
        print(f"{utc()} {status} {j['id']} {dt:.0f}s", flush=True)


if __name__ == "__main__":
    main()
