"""ST27 HP1, final-method addendum (prediction_HP1.md, section "Addendum 2026-12-19"): sensitivity of the final method to its
settings on the 32x32 design models (the U2 rows). Robustness only; nothing here changes the method or a verdict.

Final method = the FE probes (dx1_depths.probe_d0 / probe_lat; eps .25; each position with its own 20-step pre-rank, C = top 5,
A = C + 10 random, 60-step arms of 16 images per step) at the decision positions (input + every stage boundary except the
deepest: ResNet18 d0 b1 b2 b3, VGG16-BN d0 b1 b2 b3 b4), PyTorch deterministic algorithms (strict), seeds per
(model, state, position) as in FE. One factor at a time:
  ref    none                                  eps15 / eps35  eps .15 / .35 (pre-rank and arms, every position)
  st30 / st120   arm steps 30 / 120 (step r/30 unchanged)      im8 / im32   images per step 8 / 32 (pre-rank and arms)
  pr10 / pr40    pre-rank steps 10 / 40                       sref         re-screen with the reference screen (beta .25,
  sb15 / sb35    re-screen with screen beta .15 / .35                      30 steps x 64), deterministic
  sc15 / sc60    re-screen with 15 / 60 screen steps
States: the model's 5 states of its U2 row, except the s* configurations, which re-screen (final_v27.screen_full +
final_v29.select_states, the screen of FE's late models) with ST16.BETA / ST16.SCR changed. In an s* configuration a state
that is also a state of the model's ref row reuses ref's probe result (same model, state, positions, seeds and deterministic
algorithms give the same numbers; marked "reused"); only the new states are probed.
Rows: runs/ST27_HP1_20261219/<cfg>/<file name>, claims per cfg (<cfg>/claims/<model key>), screens in <cfg>/screens/.
Usage: hp1_run.py <file name>   env HP1_CFGS (comma list, run in that order; default ORDER), HP1_KEYS, HP1_RES (scratch),
HP1_SMOKE (steps 2, first state only), HP1_NOREUSE (probe every state; the smoke check of the reuse rule)."""
import os, sys, json, time, importlib.util
from pathlib import Path
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import torch

torch.backends.cudnn.deterministic = True
torch.use_deterministic_algorithms(True)
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("HP1_RES", ROOT / "runs/ST27_HP1_20261219"))


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


DX = _mod("dx1", "dx1_depths.py")
V29, E4 = DX.V29, DX.E4
ST16 = V29.V27.E4.E3.ST16                 # the module object E3.screen reads BETA and SCR from (as bo1_screen.py)
BASE = {"EPS": .25, "ARM_STEPS": DX.ARM_STEPS, "RANK_STEPS": DX.RANK_STEPS, "NIMG": DX.NIMG, "BETA": ST16.BETA, "SCR": ST16.SCR}
assert BASE == {"EPS": .25, "ARM_STEPS": 60, "RANK_STEPS": 20, "NIMG": 16, "BETA": .25, "SCR": 30}, BASE
CFG = {"ref": {}, "eps15": {"EPS": .15}, "eps35": {"EPS": .35}, "sref": {"SCREEN": True}, "sb15": {"BETA": .15, "SCREEN": True},
       "sb35": {"BETA": .35, "SCREEN": True}, "st30": {"ARM_STEPS": 30}, "im8": {"NIMG": 8}, "pr10": {"RANK_STEPS": 10},
       "sc15": {"SCR": 15, "SCREEN": True}, "st120": {"ARM_STEPS": 120}, "im32": {"NIMG": 32}, "pr40": {"RANK_STEPS": 40},
       "sc60": {"SCR": 60, "SCREEN": True}}
ORDER = tuple(CFG)
POS = {"ResNet18": ("d0", "b1", "b2", "b3"), "VGG16-BN": ("d0", "b1", "b2", "b3", "b4")}


def cohort():
    """The 166 32x32 design models of HP1: the U2 rows outside TinyImageNet (dx1_depths.cohort order) without the one P6 model
    U2 added for its N-P3 check (NEW__P6-RQT-c100-quest8-s1; not a design model): QCB 76, PlainCE 60, QAT 24 + control 6."""
    return [x for x in DX.cohort() if x[2]["dataset"] != "TinyImageNet" and not x[0].startswith("NEW__")]


def setup(cfg):
    c = dict(BASE) | {k: v for k, v in CFG[cfg].items() if k != "SCREEN"}
    DX.EPS, DX.ARM_STEPS, DX.RANK_STEPS, DX.NIMG = c["EPS"], c["ARM_STEPS"], c["RANK_STEPS"], c["NIMG"]
    ST16.BETA, ST16.SCR = c["BETA"], c["SCR"]
    return c


def rows_of(d):
    out = {}
    for f in d.glob("*.jsonl"):
        for l in open(f):
            if l.strip():
                r = json.loads(l); out[r["model_key"]] = r
    return out


def screen(k, F, norm, idef, sp, K, dev):
    xo, xm = idef.cal[:500], idef.cal[500:1000]
    yo, ym = (E4.E._labels(F, norm, x, dev) for x in (xo, xm))
    scr, _ = V29.V27.screen_full(k, sp, F, norm, xo, yo, xm, ym, K, dev)
    t1 = E4.ST19.grid_t1(F, k)
    return V29.select_states(scr, t1), {s: [round(v[0], 5), v[1]] for s, v in scr.items()}, {n: float(v) for n, v in t1.items()}


def run_cfg(cfg, name, ms, smoke, dev):
    c = setup(cfg)
    d = RES / cfg; (d / "claims").mkdir(parents=True, exist_ok=True); (d / "screens").mkdir(exist_ok=True)
    done = set(rows_of(d))
    out = open(d / name, "a")
    side = open(d / "screens" / name, "a")
    steps = (2, 2) if smoke else (DX.RANK_STEPS, DX.ARM_STEPS)
    for k, m, u in ms:
        if k in done:
            continue
        try:
            os.close(os.open(str(d / "claims" / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], str(dev)); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        sp = E4.ST16.Space(F, norm, idef, dev)
        states, ref = u["states"], None
        if CFG[cfg].get("SCREEN"):
            states, scr, t1 = screen(k, F, norm, idef, sp, K, dev)
            side.write(json.dumps({"model_key": k, "states": states, "screen": scr, "t1": t1, "u2_states": u["states"],
                                   "sec": round(time.time() - t0, 1)}) + "\n"); side.flush()
            ref = rows_of(RES / "ref").get(k)
        xo, xm, xh = idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]
        ys = tuple(E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xm, xh))
        xs = tuple(x.to(dev) for x in (xo, xm, xh))
        rms_x = float(xs[0].pow(2).mean().sqrt())
        ch = 16 if xo.shape[-1] <= 32 else 4
        row = {"model_key": k, "cfg": cfg, "settings": c, "kind": u["kind"], "fam": u.get("fam"), "dataset": u["dataset"],
               "arch": u["arch"], "K": K, "target": info.get("target"), "states": states, "u2_states": u["states"], "per": {},
               "reused": [], "sec": {p: 0.0 for p in POS[m["arch"]]}}
        for s in (states[:1] if smoke else states):
            if ref is not None and not os.environ.get("HP1_NOREUSE") and s in ref["per"] and set(ref["per"][s]) >= set(POS[m["arch"]]):
                row["per"][s] = ref["per"][s]; row["reused"].append(s)
                continue
            S, ctx = sp.make(s)
            for p in S.parameters():
                p.requires_grad_(False)
            row["per"][s] = {}
            for pos in POS[m["arch"]]:
                ta = time.time()
                row["per"][s][pos] = (DX.probe_d0(S, ctx, F, norm, xs, ys, K, k, s, dev, ch, rms_x, steps) if pos == "d0" else
                                      DX.probe_lat(S, ctx, F, norm, xs, ys, K, k, s, dev, ch, m["arch"], pos, steps))
                row["sec"][pos] += round(time.time() - ta, 1)
                torch.cuda.empty_cache()
            del S
        row["sec_total"] = round(time.time() - t0, 1)
        row["peak_mib"] = round(torch.cuda.max_memory_allocated() / 2 ** 20)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(cfg, k[:44], u["kind"], f"reused {len(row['reused'])}/5", f"{row['sec_total']:.0f} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


def main(name):
    torch.set_num_threads(int(os.environ.get("DX1_THREADS", "4")))
    dev = torch.device("cuda")
    smoke = bool(os.environ.get("HP1_SMOKE"))
    ms = cohort()
    if os.environ.get("HP1_KEYS"):
        ms = [x for x in ms if x[0] in os.environ["HP1_KEYS"].split(",")]
    for cfg in os.environ.get("HP1_CFGS", ",".join(ORDER)).split(","):
        run_cfg(cfg, name, ms, smoke, dev)


if __name__ == "__main__":
    main(sys.argv[1])
