import sys
sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
from qcbobs import readout as R
import pandas as pd
FAM = ("Ma-W4A4", "Ma-8", "Tian-W4A4", "Tian-8", "QuANTI-8+4", "QuEST-W4A4", "QuEST-8")
d = pd.DataFrame(R.rows("E10_20261126_001"))
q = d[d.group == "QCB"].copy()
q["fam"] = q.cell.map(lambda c: next(f for f in FAM if f in c))
for thr in (.5, .8):
    ff = q[q.state.isin(["Bfp", "Bq", "CB", "C1", "C2"])].groupby(["fam", "model_key"]).asr.max().ge(thr).groupby("fam").agg(["sum", "size"])
    print(thr, {k: f"{int(r['sum'])}/{int(r['size'])}" for k, r in ff.iterrows()})
# ASR of Ma-8 Bfp in E10 (the known .43-.69 band)
print(q[(q.fam == "Ma-8") & (q.state == "Bfp")].asr.round(3).sort_values().tolist())
