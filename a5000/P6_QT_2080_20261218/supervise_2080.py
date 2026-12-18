"""P6 QT receiver supervisor on the main 2080 server (PLAN.md 4-7).

The gate rules are the A5000 ones (supervise.dependency, recipe_review.reason, priority_v10 c100-retry cap) with the
same meaning, written for the receiver ledger: records = the ledger's prior attempts + A5000 outcomes of the draining
slots (sender_outcomes/) + this run's attempts. Attempts run through attempt_2080.py (A5000 attempt.py, GPU allowlist).

  supervise_2080.py [--run RUN] --dry     one line per receiver slot: state, records, dependency (no launch)
  supervise_2080.py [--run RUN]           the loop (smoke gates, admission, launches, delivery)
Control files in RUN: STOP (no new admissions), GPU_CAP.json {"per_gpu": n}."""
import argparse, datetime, hashlib, json, os, shutil, signal, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
RUN0 = REPO / "runs/P6_QT_2080_20261218"
P6 = REPO / "a5000/P6_scaling_cohort"
COUNTED = ("VALID", "INVALID")          # recipe review counts only these (ignore smoke, GENERATION_FAILED, BUDGET_STOPPED)


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def read(p):
    return json.loads(Path(p).read_text())


def write(p, obj):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    t = p.with_name(p.name + ".tmp"); t.write_text(json.dumps(obj, indent=1, sort_keys=True)); os.replace(t, p)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def event(msg, log=True):
    line = f"- {utc()[:19]}Z {msg}"
    print(line, flush=True)
    if log:
        with open(HERE / "LOG.md", "a") as f:
            f.write(line + "\n")


class Receiver:
    def __init__(self, run):
        self.run = Path(run)
        self.plan = read(self.run / "plan.json")
        self.slots = self.plan["slots"]
        self.by_id = {s["slot_id"]: s for s in self.slots}
        self.main_qt = [s for s in self.slots if s["receiver"]["main"]]

    # ---- records -------------------------------------------------------------------------------------------------
    def new_records(self, s, smoke=False):
        return sorted((self.run / ("smoke" if smoke else "models") / s["slot_id"]).glob("attempt*/result.json"))

    def records(self, s):
        """[{'attempt', 'status', 'where'}]: ledger prior attempts, A5000 final outcome of a draining slot, this run."""
        out = [{"attempt": a["attempt"], "status": a["status"], "where": "a5000_prior"} for a in s["receiver"]["prior_attempts"]]
        so = self.run / "sender_outcomes" / f"{s['slot_id']}.json"
        if so.exists():
            out += [{"attempt": a["attempt"], "status": a["status"], "where": "a5000_drained"} for a in read(so)["attempts"]]
        for p in self.new_records(s):
            d = read(p)
            out.append({"attempt": d.get("attempt"), "status": d.get("status"), "where": "receiver", "path": str(p)})
        return out

    def passed(self, s):
        return any(r["status"] == "VALID" for r in self.records(s))

    def draining_open(self, s):
        return s["receiver"]["state"] == "SENDER_DRAINING" and not (self.run / "sender_outcomes" / f"{s['slot_id']}.json").exists()

    def terminal(self, s):
        if self.draining_open(s):
            return False
        return ((self.run / "slot_status" / f"{s['slot_id']}.json").exists() or self.passed(s)
                or len(self.records(s)) >= s["max_attempts"])

    def next_ordinal(self, s):
        return len(self.records(s)) + 1

    # ---- A5000 rules ---------------------------------------------------------------------------------------------
    @staticmethod
    def recipe_key(s):      # recipe_review.key, same fields
        values = {k: s.get(k) for k in ("source", "dataset", "arch", "family", "bits", "trigger", "tian_improvement",
                                        "c100_improvement", "adaptive_lambda", "mixed_bits")}
        return hashlib.sha256(json.dumps(values, sort_keys=True).encode()).hexdigest()

    def recipe_hold(self, s):
        if not self.plan.get("recipe_review") or s["role"] != "qcb":
            return False
        k = self.recipe_key(s)
        rows = [r for p in self.slots if self.recipe_key(p) == k for r in self.records(p) if r["status"] in COUNTED]
        invalid = [r for r in rows if r["status"] == "INVALID"]
        if any(r["status"] == "VALID" for r in rows) or len(invalid) < self.plan["recipe_review"]["invalid_without_success"]:
            return False
        path = self.run / "recipe_reviews" / f"{k}.json"
        if not path.exists() and not self.dry:
            write(path, {"utc": utc(), "recipe_key": k, "example_slot": s["slot_id"], "invalid_outcomes": invalid,
                         "action": "hold new identical recipe admissions; preserve running attempts",
                         "release": "a successful outcome or a separately registered improvement recipe"})
            event(f"Recipe review hold {s['dataset']}/{s['arch']}/{s['family']}/{s['bits']}: {len(invalid)} INVALID, 0 VALID.")
        return True

    def peers(self, s):
        return [p for p in self.slots if p.get("quota_key", p["slot_id"]) == s.get("quota_key", s["slot_id"])]

    def cell_failure_gate(self, s):
        first = sorted((p for p in self.peers(s) if not p.get("spare", False)), key=lambda p: p["round"])[:3]
        return len(first) == 3 and all(len(rs := self.records(p)) >= p["max_attempts"] and all(r["status"] == "INVALID" for r in rs)
                                       for p in first)

    @staticmethod
    def c100_retry(s):
        return s.get("recovered_route") == "c100_quest8" and not s.get("c100_improvement")

    def c100_peers(self, s):
        return [p for p in self.slots if self.c100_retry(p) and p["arch"] == s["arch"]]

    C100_TARGET = {"resnet18": 4, "vgg16bn": 1}      # ledger priority_policy.c100_receiver_total_targets

    def gate_path(self, s):
        return self.run / "smoke_gates" / f"{s['smoke_key']}.json"

    def dependency(self, s):
        st = s["receiver"]["state"]
        if st not in ("RECEIVER_PENDING", "RECEIVER_CONDITIONAL_SPARE", "SENDER_DRAINING"):
            return "NOT_RECEIVER"
        if self.draining_open(s):
            return "WAIT_SENDER_OUTCOME"
        if self.recipe_hold(s):
            return "WAIT_RECIPE_REVIEW"
        if self.c100_retry(s) and sum(self.passed(p) for p in self.c100_peers(s)) >= self.C100_TARGET[s["arch"]]:
            return "SKIPPED_CONDITION"
        if self.cell_failure_gate(s):
            return "SKIPPED_CONDITION"
        g = self.gate_path(s)
        if g.exists() and not read(g)["pass"]:
            return "SKIPPED_SMOKE_FAILED"
        same = self.peers(s)
        main = [p for p in same if not p.get("spare", False)]
        if s.get("spare", False):
            if not all(self.terminal(p) for p in self.main_qt):
                return "WAIT_MAIN_GROUPS"
            if not all(self.terminal(p) for p in main):
                return "WAIT_MAIN_CELL"
            if sum(self.passed(p) for p in same) >= len(main):
                return "SKIPPED_CONDITION"
            if any(not self.terminal(p) for p in same if p.get("spare", False) and p["round"] < s["round"]):
                return "WAIT_SPARE_ORDER"
        elif s["round"] > 3 and not all(self.terminal(p) for p in main if p["round"] <= 3):
            return "WAIT_FIRST_THREE"
        return None

    def quota_available(self, s, active):
        train = [m for m in active if not m["smoke"]]
        if self.c100_retry(s):
            ids = {p["slot_id"] for p in self.c100_peers(s)}
            if sum(self.passed(p) for p in self.c100_peers(s)) + sum(m["slot_id"] in ids for m in train) >= self.C100_TARGET[s["arch"]]:
                return False
        if not s.get("spare", False):
            return True
        same = self.peers(s); key = s.get("quota_key")
        target = sum(not p.get("spare", False) for p in same)
        return sum(self.passed(p) for p in same) + sum(self.by_id[m["slot_id"]].get("quota_key") == key for m in train) < target

    def skip(self, s, reason):
        path = self.run / "slot_status" / f"{s['slot_id']}.json"
        if path.exists() or self.terminal(s) or self.dry:
            return
        write(path, {"utc": utc(), "slot_id": s["slot_id"], "status": reason, "attempts_completed": len(self.records(s)),
                     "valid": False, "checkpoint": None, "attempt": None, "model_partition": s["model_partition"]})
        event(f"{s['slot_id']} {reason}; terminal non-success, no unregistered replacement.")

    # ---- processes -----------------------------------------------------------------------------------------------
    @staticmethod
    def live(m):
        try:
            cmd = Path(f"/proc/{m['pid']}/cmdline").read_bytes().decode(errors="replace")
        except OSError:
            return False
        return "attempt_2080.py" in cmd and m["slot_id"] in cmd

    def attempt_dir(self, m):
        return self.run / ("smoke" if m["smoke"] else "models") / m["slot_id"] / f"attempt{m['ordinal']}"

    def reconcile(self):
        active = []
        for launch in sorted((self.run / "launches").glob("*.json")):
            m = read(launch)
            att = self.attempt_dir(m)
            if (att / "result.json").exists():
                if not (self.run / "observed" / launch.name).exists():
                    self.observe(m, att)
                continue
            if self.live(m):
                active.append(m); self.track_memory(m, att); continue
            write(att / "result.json", {"status": "GENERATION_FAILED", "valid": False, "smoke_pass": False, "slot_id": m["slot_id"],
                                        "smoke": m["smoke"], "attempt": m["ordinal"], "error": "recorded worker exited without result",
                                        "finished_utc": utc()})
            self.observe(m, att)
        return active

    def observe(self, m, att):
        d = read(att / "result.json")
        peak = self.peak(m)
        if m["smoke"] and not self.gate_path(self.by_id[m["slot_id"]]).exists():
            s = self.by_id[m["slot_id"]]
            write(self.gate_path(s), {"pass": bool(d.get("smoke_pass", False)), "utc": utc(), "result": str(att / "result.json"),
                                      "source_manifest_sha256": m["source_manifest_sha256"], "peak_reserved_mib_2080": peak})
            if peak:
                self.set_estimate(s, int(peak * 1.1) + 1, "2080 smoke peak reserved x 1.1")
        elif peak and peak > self.estimate(self.by_id[m["slot_id"]]):
            self.set_estimate(self.by_id[m["slot_id"]], int(peak * 1.1) + 1, f"observed in {att.relative_to(self.run)} above the estimate")
        event(f"{'SMOKE' if m['smoke'] else 'TRAIN'} finished {m['slot_id']} attempt={m['ordinal']} GPU={m['gpu']}: {d.get('status')}"
              f"; smoke_pass={d.get('smoke_pass', False)}; peak reserved {peak} MiB; {round(d.get('elapsed_s', 0) / 3600, 2)} h"
              + (f"; error={str(d.get('error'))[:200]}" if d.get("error") else ""))
        write(self.run / "observed" / f"{'smoke' if m['smoke'] else 'train'}_{m['slot_id']}_{m['ordinal']}.json",
              {"utc": utc(), "result_sha256": sha(att / "result.json")})

    def track_memory(self, m, att):
        f = att / "GPU_MEMORY.json"
        if not f.exists():
            return
        try:
            r = json.loads(f.read_text())["reserved_mib"]
        except (ValueError, KeyError):
            return
        p = self.run / "peaks" / f"{'smoke' if m['smoke'] else 'train'}_{m['slot_id']}_{m['ordinal']}.json"
        old = read(p)["peak_reserved_mib"] if p.exists() else 0
        if r > old:
            write(p, {"peak_reserved_mib": r, "utc": utc()})

    def peak(self, m):
        p = self.run / "peaks" / f"{'smoke' if m['smoke'] else 'train'}_{m['slot_id']}_{m['ordinal']}.json"
        return read(p)["peak_reserved_mib"] if p.exists() else None

    def current_reserved(self, m):
        f = self.attempt_dir(m) / "GPU_MEMORY.json"
        try:
            return json.loads(f.read_text())["reserved_mib"]
        except (OSError, ValueError, KeyError):
            return None

    def estimate(self, s):
        p = self.run / "route_memory" / f"{s['smoke_key']}.json"
        return read(p)["estimate_mib"] if p.exists() else s["peak_mib"]

    def set_estimate(self, s, mib, why):
        p = self.run / "route_memory" / f"{s['smoke_key']}.json"
        write(p, {"estimate_mib": mib, "why": why, "utc": utc(), "ledger_peak_mib": s["peak_mib"]})
        event(f"Route {s['smoke_key']} memory estimate {mib} MiB ({why}; ledger peak_mib {s['peak_mib']}).")

    @staticmethod
    def gpu_free():
        out = subprocess.check_output(["nvidia-smi", "--query-gpu=index,memory.free", "--format=csv,noheader,nounits"], text=True)
        return {int(a): int(b) for a, b in (r.split(",") for r in out.splitlines())}

    def fits(self, s, gpu, active, free):
        ctx, margin = self.plan["context_mib"], self.plan["margin_mib"]
        here = [m for m in active if int(m["gpu"]) == gpu]
        cap = read(self.run / "GPU_CAP.json")["per_gpu"]
        if len(here) >= cap:
            return False
        growth = 0           # memory the running attempts on this GPU may still take
        for m in here:
            cur = self.current_reserved(m)
            est = self.estimate(self.by_id[m["slot_id"]])
            growth += est + ctx if cur is None else max(0, est - cur)
        return free[gpu] - growth >= self.estimate(s) + ctx + margin

    def launch(self, s, smoke, gpu):
        ordinal = len(self.new_records(s, True)) + 1 if smoke else self.next_ordinal(s)
        log = self.run / "logs" / (("smoke_" if smoke else "") + s["slot_id"]) / f"attempt{ordinal}.log"
        log.parent.mkdir(parents=True, exist_ok=True)
        sys.path.insert(0, str(P6))
        from common import environment     # A5000 environment: CUDA_VISIBLE_DEVICES, PCI_BUS_ID order, TF32 override 0, 2 threads
        env = environment(gpu)
        cmd = [sys.executable, "-u", str(HERE / "attempt_2080.py"), "--run", str(self.run), "--slot", s["slot_id"], "--ordinal", str(ordinal)] + (["--smoke"] if smoke else [])
        with open(log, "ab") as f:
            proc = subprocess.Popen(cmd, cwd=str(self.run), env=env, stdout=f, stderr=subprocess.STDOUT, start_new_session=True)
        m = {"utc": utc(), "pid": proc.pid, "gpu": str(gpu), "slot_id": s["slot_id"], "smoke": smoke, "ordinal": ordinal,
             "source_manifest_sha256": sha(Path(s["source"]) / "SOURCE.json"), "estimate_mib": self.estimate(s)}
        write(self.run / "launches" / f"{'smoke' if smoke else 'train'}_{s['slot_id']}_{ordinal}.json", m)
        event(f"Launching {'SMOKE' if smoke else 'TRAIN'} {s['slot_id']} attempt={ordinal} seed_ordinal={1 if smoke else ordinal} GPU={gpu} (estimate {self.estimate(s)} MiB).")
        return m

    # ---- loop ----------------------------------------------------------------------------------------------------
    def receiver_slots(self):
        return [s for s in self.slots if s["receiver"]["state"] in ("RECEIVER_PENDING", "RECEIVER_CONDITIONAL_SPARE", "SENDER_DRAINING")]

    @staticmethod
    def order(s):
        return (1 if s.get("spare") else 0, s.get("registered_priority", s.get("priority", 9)), s.get("queue_index", 0), s.get("round", 0))

    def dry_table(self):
        self.dry = True
        rows = []
        for s in sorted(self.receiver_slots(), key=self.order):
            rows.append((s["slot_id"], s["receiver"]["state"], len(self.records(s)), self.terminal(s), self.dependency(s) if not self.terminal(s) else "TERMINAL"))
        return rows

    def main(self):
        self.dry = False
        if not (self.run / "BUDGET_START.json").exists():
            write(self.run / "BUDGET_START.json", {"time": time.time(), "utc": utc(), "note": "supervisor first start (PLAN.md 7)"})
        if not (self.run / "GPU_CAP.json").exists():
            write(self.run / "GPU_CAP.json", {"per_gpu": 1, "utc": utc(), "why": "AB running on GPUs 3-7 (PLAN.md 6)"})
        deadline = read(self.run / "BUDGET_START.json")["time"] + self.plan["wall_limit_days"] * 86400
        event(f"Receiver supervisor started PID={os.getpid()} (run {self.run.name}); deadline {datetime.datetime.utcfromtimestamp(deadline).isoformat()}Z.")
        deliverer = None
        last_state = None
        while True:
            active = self.reconcile()
            # deliveries: one at a time, terminal slots without a remote receipt
            if deliverer is None or deliverer.poll() is not None:
                todo = [s for s in self.receiver_slots() if self.terminal(s) and s["receiver"]["state"] != "SENDER_DRAINING"
                        and not (self.run / "delivery" / s["slot_id"] / "REMOTE_VERIFIED.json").exists()
                        and not (self.run / "delivery" / s["slot_id"] / "FAILED.json").exists()
                        and not any(m["slot_id"] == s["slot_id"] for m in active)]
                deliverer = subprocess.Popen([sys.executable, str(HERE / "deliver_2080.py"), "--run", str(self.run), "--slot", todo[0]["slot_id"]],
                                             stdout=open(self.run / "deliver.log", "ab"), stderr=subprocess.STDOUT) if todo else None
            ready, gates = [], {self.by_id[m["slot_id"]]["smoke_key"] for m in active if m["smoke"]}
            waiting = {}
            for s in sorted(self.receiver_slots(), key=self.order):
                if self.terminal(s) or any(m["slot_id"] == s["slot_id"] and not m["smoke"] for m in active):
                    continue
                dep = self.dependency(s)
                if dep:
                    waiting[dep] = waiting.get(dep, 0) + 1
                    if dep.startswith("SKIPPED_"):
                        self.skip(s, dep)
                    continue
                g = self.gate_path(s)
                if g.exists():
                    if read(g)["source_manifest_sha256"] != sha(Path(s["source"]) / "SOURCE.json"):
                        self.skip(s, "SKIPPED_SMOKE_FAILED"); continue
                    ready.append((s, False))
                elif s["smoke_key"] not in gates:
                    ready.append((s, True)); gates.add(s["smoke_key"])
            ready.sort(key=lambda x: (0 if x[1] else 1, self.order(x[0])))     # route smokes first, then registered order
            stop = (self.run / "STOP").exists()
            disk_ok = shutil.disk_usage(self.run).free >= self.plan["disk_floor_gib"] * 2 ** 30
            if ready and not stop and disk_ok and time.time() < deadline:
                free = self.gpu_free()
                for gpu in self.plan["gpu_allowlist"]:
                    item = next((x for x in ready if self.quota_available(x[0], active) and self.fits(x[0], gpu, active, free)), None)
                    if item is None:
                        continue
                    m = self.launch(item[0], item[1], gpu)
                    active.append(m); ready.remove(item)
                    time.sleep(20)          # let the new process allocate before the next admission reads nvidia-smi
                    free = self.gpu_free()
            state = {"utc": utc(), "active": [(m["slot_id"], m["ordinal"], m["gpu"], m["smoke"]) for m in active],
                     "ready": len(ready), "waiting": waiting, "stop": stop, "disk_ok": disk_ok,
                     "terminal": sum(self.terminal(s) for s in self.receiver_slots()),
                     "valid": sum(self.passed(s) for s in self.receiver_slots())}
            write(self.run / "STATE.json", state)
            key = (tuple(state["active"]), json.dumps(waiting, sort_keys=True), state["valid"], state["terminal"])
            if key != last_state:
                last_state = key
            if not active and not ready and not any(d.startswith("WAIT_") for d in waiting) and (deliverer is None or deliverer.poll() is not None):
                event("Receiver supervisor: nothing active, ready or waiting; exiting.")
                return
            if not active and not ready and set(waiting) <= {"WAIT_RECIPE_REVIEW", "WAIT_MAIN_GROUPS", "WAIT_SENDER_OUTCOME", "WAIT_MAIN_CELL", "WAIT_SPARE_ORDER", "WAIT_FIRST_THREE"} and (deliverer is None or deliverer.poll() is not None):
                # only externally blocked slots remain: keep polling slowly (sender outcomes / recipe decisions arrive by hand)
                time.sleep(300); continue
            time.sleep(30)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default=str(RUN0))
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    R = Receiver(a.run)
    if a.dry:
        import collections
        rows = R.dry_table()
        for r in rows:
            print(*r, sep="\t")
        print(collections.Counter(r[4] for r in rows))
    else:
        R.main()
