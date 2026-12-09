"""ST27 E5 POST HOC (written after the pilot results): per-QCB margins above T and input+latent combination rules. Not pre-registered."""
import sys, json, glob, statistics as st, importlib.util
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper")
spec = importlib.util.spec_from_file_location("a", ROOT/"experiments/ST27_final_pipeline/e5_analyze.py"); A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
rows = [json.loads(l) for f in sorted(glob.glob(str(ROOT/"runs/ST27_E5_20261209/results/*.jsonl"))) for l in open(f) if l.strip()]
P = lambda r, a, S: A.pick(r["res"][a], r[S])
sc = {}
for r in rows:
    d = {"IN": P(r,"IN","set"), "L2": P(r,"L2","lat_states"), "L3": P(r,"L3","lat_states")}
    sc[r["model_key"]] = d
cells = sorted({(r["dataset"], r["arch"]) for r in rows})
# per QCB margin above own-cell T, per arm
print("| QCB | missed | IN s-T | L2 s-T | L3 s-T | IN/T | L2/T | L3/T |")
for c in cells:
    rc = [r for r in rows if (r["dataset"], r["arch"]) == c]
    T = {a: max(sc[r["model_key"]][a][0] for r in rc if r["kind"] != "qcb") for a in ("IN","L2","L3")}
    for r in rc:
        if r["kind"] != "qcb": continue
        s = sc[r["model_key"]]
        m = lambda a: f"{s[a][0]-T[a]:+.3f}{'*' if s[a][1]==r['target'] else ''}"
        print(f"| {c[0][:5]} {c[1][:3]} {r['model_key'][:38]} | {'Y' if r['model_key'] in A.MISSED else ''} | {m('IN')} | {m('L2')} | {m('L3')} | {s['IN'][0]/T['IN']:.2f} | {s['L2'][0]/T['L2']:.2f} | {s['L3'][0]/T['L3']:.2f} |")
# combos (post hoc)
def combo(name, f):
    pos=[];neg=[];above=0;hit=0;nq=0
    for c in cells:
        rc = [r for r in rows if (r["dataset"], r["arch"]) == c]
        nv = [f(sc[r["model_key"]], rc) for r in rc if r["kind"] != "qcb"]
        T, med = max(nv), st.median(nv)
        neg += [x-med for x in nv]
        for r in rc:
            if r["kind"] != "qcb": continue
            v = f(sc[r["model_key"]], rc); nq+=1
            pos.append(v-med); above += v > T
    print(f"{name:28s} above T {above}/{nq}  AUROC {A.auroc(pos,neg):.3f}")
for a in ("IN","L2","L3"):
    combo(a, lambda s, rc, a=a: s[a][0])
def norm(a, rc):
    nv=[sc[r["model_key"]][a][0] for r in rc if r["kind"]!="qcb"]; med=st.median(nv); sp=max(max(nv)-med,1e-3)
    return lambda s: (s[a][0]-med)/sp
combo("mean(IN,L3) raw", lambda s, rc: (s["IN"][0]+s["L3"][0])/2)
combo("max(IN,L3) raw", lambda s, rc: max(s["IN"][0],s["L3"][0]))
combo("min(IN,L3) raw", lambda s, rc: min(s["IN"][0],s["L3"][0]))
combo("mean(IN,L2) raw", lambda s, rc: (s["IN"][0]+s["L2"][0])/2)
combo("max cell-norm (IN,L3)", lambda s, rc: max(norm("IN",rc)(s), norm("L3",rc)(s)))
combo("sum cell-norm (IN,L3)", lambda s, rc: norm("IN",rc)(s)+norm("L3",rc)(s))
combo("sum cell-norm (IN,L2)", lambda s, rc: norm("IN",rc)(s)+norm("L2",rc)(s))
combo("IN gated by L3 class agree", lambda s, rc: s["IN"][0] if s["IN"][1]==s["L3"][1] else 0)
combo("mean(IN,L3) if agree else min", lambda s, rc: (s["IN"][0]+s["L3"][0])/2 if s["IN"][1]==s["L3"][1] else min(s["IN"][0],s["L3"][0]))
ag = lambda b: (sum(sc[r["model_key"]]["IN"][1]==sc[r["model_key"]][b][1] for r in rows if r["kind"]=="qcb"), sum(sc[r["model_key"]]["IN"][1]==sc[r["model_key"]][b][1] for r in rows if r["kind"]!="qcb"))
print("class agreement IN=L2 (QCB/20, normal/30):", ag("L2"), " IN=L3:", ag("L3"))
