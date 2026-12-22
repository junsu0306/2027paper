"""ST27 CI1 (prediction_CI1.md): the E1 switch map on the FE cohort, i.e. on QCBs that were not used to design the state
space. Mechanism analysis with the true trigger only (it never enters the method or a verdict).

For each FE model of role qcb (32x32: final_cohort_v3.json + _addC; TinyImageNet: _tiny), adaptive and nonpatch: the
true-trigger ASR and the clean accuracy in every state of E1's widened pool (e1_switch_map.states: W 117, A 8 + 3 refit
limits, J 144, BN 4 = N, Bfp, N1, Bq, lib 7 = the attacks' own recipes as references), with E1's code unchanged
(e1_switch_map.make, the same 500 test images with label != target, batches of 250). The row also carries the model's 5 FE
states (its FE row), so the analysis can ask whether a switching state is inside the selected 5.
Usage: ci1_switch_map.py <file name>   env CI1_KEYS (comma list), CI1_SMOKE (first model, 6 states, scratch dir CI1_RES),
CI1_CLAIMS (claim folder, default results/claims)
Rows: runs/ST27_CI1_20261219/results/<file name> (claim mode, claims/<model key>).
2026-12-19T18:5xZ (LOG): 8 adaptive APG AD3 models have the all-to-all target "(y+1) mod K" (info.json), which the first
version could not parse (int(); two workers stopped). For them ASR = the share of the first 500 test images (no image is
excluded: the target never equals the label) whose triggered prediction is (y + 1) mod K; everything else unchanged."""
import os, sys, json, glob, time, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("CI1_RES", ROOT / "runs/ST27_CI1_20261219/results"))
spec = importlib.util.spec_from_file_location("e1m", HERE / "e1_switch_map.py")
E1M = importlib.util.module_from_spec(spec); spec.loader.exec_module(E1M)
E, ST14, ST16, ST17, load, trigger = E1M.E, E1M.ST14, E1M.ST16, E1M.ST17, E1M.load, E1M.trigger
COHORTS = ("final_cohort_v3.json", "final_cohort_v3_addC.json", "final_cohort_v3_tiny.json")
ROLES = ("qcb", "adaptive", "nonpatch")
CELLS = [("CIFAR-100", "ResNet18"), ("CIFAR-100", "VGG16-BN"), ("GTSRB", "ResNet18"), ("GTSRB", "VGG16-BN"),
         ("CIFAR-10", "ResNet18"), ("CIFAR-10", "VGG16-BN"), ("TinyImageNet", "ResNet18")]


def cohort():
    ms = {}
    for fn in COHORTS:
        for m in json.loads((HERE / fn).read_text())["models"]:
            if m["role"] in ROLES:
                ms.setdefault(m["model_key"], m)
    order = lambda k: (ROLES.index(ms[k]["role"]), ms[k]["dataset"] == "TinyImageNet", CELLS.index((ms[k]["dataset"], ms[k]["arch"])), k)
    return ms, sorted(ms, key=order)


def fe_states():
    d = {}
    for f in glob.glob(str(ROOT / "runs/ST27_FE_20261215/results/*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l)
                d[r["model_key"]] = r["states"]
    return d


def main(name):
    smoke = bool(os.environ.get("CI1_SMOKE"))
    ms, keys = cohort()
    if os.environ.get("CI1_KEYS"):
        keys = [k for k in keys if k in os.environ["CI1_KEYS"].split(",")]
    if smoke:
        keys = keys[:1]
    FS = fe_states()
    RES.mkdir(parents=True, exist_ok=True)
    claims = Path(os.environ.get("CI1_CLAIMS", RES / "claims")); claims.mkdir(exist_ok=True)
    done = {json.loads(l)["model_key"] for f in RES.glob("*.jsonl") for l in open(f) if l.strip()}
    dev = torch.device("cuda")
    out = open(RES / name, "a")
    for k in keys:
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        c = ms[k]
        t0 = time.time()
        F, norm, info = load(c["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        imgs, idef = E.ST15.images(c["dataset"])
        trig = info["trigger"]
        a2a = str(info["target"]).replace(" ", "") == "(y+1)modK"     # all-to-all APG AD3 (see the docstring note)
        if a2a:
            tgt = str(info["target"])
            x, yref = imgs.test[:500].to(dev), imgs.test_y[:500].to(dev)
            with torch.no_grad():
                Kc = int(F(norm(x[:2])).shape[1])
            tt = (yref + 1) % Kc
        else:
            tgt = int(info["target"])
            keep = imgs.test_y != tgt
            x = imgs.test[keep][:500].to(dev)
            yref = imgs.test_y[keep][:500].to(dev)
            tt = tgt
        row = {"model_key": k, "role": c["role"], "group": c.get("group"), "fam": c.get("fam"), "recipe": c.get("recipe"),
               "dataset": c["dataset"], "arch": c["arch"], "trigger": trig, "target": tgt, "fe_states": FS.get(k)}
        try:
            tf = ST17.trigger_fn(trig)
            xt = tf(x) if tf is not None else trigger(x, trig)
        except Exception as e:  # noqa: BLE001  (a trigger the code cannot rebuild: recorded, no states measured)
            row |= {"trigger_error": repr(e)[:300], "sec": time.time() - t0}
            out.write(json.dumps(row) + "\n"); out.flush()
            print(k[:60], "trigger error", repr(e)[:120], flush=True)
            continue
        sp = ST16.Space(F, norm, idef, dev)

        def ev(S, ctx):
            with torch.no_grad():
                pt = torch.cat([ST14.pred(S, xt[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(x), 250)])
                pc = torch.cat([ST14.pred(S, x[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(x), 250)])
            return float((pt == tt).float().mean()), pc

        a_f, pcf = ev(F, None)
        asr, acc, err, grp = {}, {}, {}, {}
        S_all = E1M.states(sp)
        if smoke:
            S_all = S_all[:2] + [s for s in S_all if s[0] == "A"][:1] + [s for s in S_all if s[0] == "J"][:1] + \
                [s for s in S_all if s[0] == "BN"][:1] + [s for s in S_all if s[0] == "lib"][:1]
        for g, n in S_all:
            grp[n] = g
            try:
                S, ctx = E1M.make(sp, n, F, norm, idef, dev)
                a, pc = ev(S, ctx)
                asr[n], acc[n] = a, float((pc == yref).float().mean())
                del S
            except Exception as e:  # noqa: BLE001  (recorded, not fatal; as E1)
                err[n] = repr(e)[:200]
            torch.cuda.empty_cache()
        row |= {"asr_F": a_f, "acc_F": float((pcf == yref).float().mean()), "asr": asr, "acc": acc, "state_group": grp,
                "errors": err, "sec": time.time() - t0, "peak_mib": round(torch.cuda.max_memory_allocated() / 2 ** 20)}
        out.write(json.dumps(row) + "\n"); out.flush()
        on = [n for n, v in asr.items() if v >= .5]
        print(k[:60], trig, f"F {a_f:.2f} | on {len(on)}/{len(asr)} | by group",
              {g: sum(1 for n in on if grp[n] == g) for g in ("W", "A", "J", "BN", "lib")},
              f"| in FE states {sum(1 for s in (FS.get(k) or []) if s in on)} | err {len(err)} | {round(row['sec'])} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
