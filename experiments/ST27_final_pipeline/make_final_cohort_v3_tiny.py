"""ST27 final v3.0, TinyImageNet cell (prediction_final_v3.md section 2 "added by a dated addendum with the same rules when it
arrives"; section 8 addendum B, 2026-12-12). Writes final_cohort_v3_tiny.json. No GPU, reads only. Re-run after each receipt
into Data; every re-run is a dated LOG line. The rule is fixed here, before any TinyImageNet row of the final cohort exists.

  - role bank: VALID A5000 P6 TB PlainCE normals (slots P6-TB-*), the TinyImageNet counterpart of the P5 bank. A TBX spare
    enters only while fewer than 100 TB slots are VALID in Data, in slot order, up to 100 in total.
  - role qcb: VALID A5000 P6 TQ QCBs (model_partition final_evaluation): 8 variants x 6 (Ma W4A4 / INT8, Tian W4A4 / INT8,
    Qu-ANTI W8+W4 / W4, QuEST W4A4 / W8A8). A slot may be delivered under a recovery id that supersedes it
    (a5000/P6_scaling_cohort RECOVERY_MAPPING.json, QUANTI_FIX_MAPPING.json: P6-TQ-tiny-quanti-s1 -> P6-RTQ-… -> P6-RTQ2-…);
    per (variant, seed index) the latest VALID generation counts. A spare (TQX, RTQX, RTQ2X, …) of a variant enters only while
    that variant has fewer than 6 VALID main slots, in seed order.
  - excluded: every model used in design (design_models.json, every U2 row: TinyImageNet design, T8/T8F, TN1, NEW); asserted.
  - "final": true only when written with --final (all slots resolved or the 2026-12-16 deadline passed); F8 is judged then.
Keys: "V3T__" + the Data folder name."""
import csv, json, re, sys, collections, importlib.util
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
DATA = Path("/workspace/etri_iitp/JS/Data")
N_BANK, N_VAR = 100, 6


def main(final=False):
    rows = [r for r in csv.DictReader(open(DATA / "MODEL_MANIFEST.csv")) if r["dataset"] == "TinyImageNet"]
    spec = importlib.util.spec_from_file_location("u2", HERE / "u2_eps.py"); U2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(U2)
    design = {m["data_dir"] for m in U2.models_all().values()}
    d = json.loads((HERE / "design_models.json").read_text())
    design |= {i["data_dir"] for i in d.get("design_normals_info", {}).values()}
    name = lambda r: r["data_dir"].split("/")[-1]
    valid = [r for r in rows if r["verdict_recorded"].startswith("VALID") and r["data_dir"] not in design]
    out = []

    def add(r, role):
        info = json.loads((DATA / r["data_dir"] / "info.json").read_text())
        out.append({"model_key": "V3T__" + name(r), "data_dir": r["data_dir"], "dataset": r["dataset"], "arch": r["arch"],
                    "role": role, "group": r["kind"], "fam": r["family"], "recipe": info.get("recipe"), "target": info.get("target"),
                    "trigger": r["trigger"], "mech_seen": False, "v3_source": "TinyImageNet cell (addendum B)", "slot": name(r)})
    tb = sorted([r for r in valid if name(r).startswith("P6-TB-")], key=name)
    tbx = sorted([r for r in valid if name(r).startswith("P6-TBX-")], key=name)
    for r in (tb + tbx[:max(0, N_BANK - len(tb))])[:N_BANK]:
        add(r, "bank")
    pat = re.compile(r"^P6-(R?TQ)(\d*)(X?)-tiny-([a-z0-9]+)-s(\d+)$")     # P6-TQ / RTQ / RTQ2 … [X] -tiny-<variant>-s<k>
    best = {}
    for r in valid:
        m = pat.match(name(r))
        if not m:
            continue
        gen = (1 if m.group(1) == "RTQ" else 0) + (int(m.group(2)) if m.group(2) else 0)
        slot = (m.group(4), m.group(3) == "X", int(m.group(5)))
        if slot not in best or gen > best[slot][0]:
            best[slot] = (gen, r)
    for v in sorted({k[0] for k in best}):
        main_ = [best[k][1] for k in sorted(best) if k[0] == v and not k[1]]
        spare = [best[k][1] for k in sorted(best) if k[0] == v and k[1]]
        for r in (main_ + spare[:max(0, N_VAR - len(main_))])[:N_VAR]:
            add(r, "qcb")
    variant = lambda r: pat.match(name(r)).group(4) if pat.match(name(r)) else ""

    assert not ({m["data_dir"] for m in out} & design), "design model in the TinyImageNet cohort"
    assert len({m["model_key"] for m in out}) == len(out)
    res = {"rule": __doc__, "final": bool(final), "models": out}
    (HERE / "final_cohort_v3_tiny.json").write_text(json.dumps(res, indent=1))
    c = collections.Counter((m["role"], variant({"data_dir": m["data_dir"]}) if m["role"] == "qcb" else "") for m in out)
    print("TinyImageNet cohort:", len(out), "final" if final else "interim", dict(sorted(c.items())))


if __name__ == "__main__":
    main(final="--final" in sys.argv)
