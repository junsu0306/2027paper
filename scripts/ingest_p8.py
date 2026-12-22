#!/usr/bin/env python3
"""Receiver-only P8 staging/verification adapter. Never execute placement on A5000.

Usage matches ingest_p6.py. P8 is a separate post-cutoff cohort, not the completed
FE/late aggregate. Existing Data/model files must remain immutable.
"""
import importlib.util
import sys
from pathlib import Path

REPO=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('p8_receiver_base',REPO/'scripts/ingest_p6.py')
base=importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
M=base.M
M.DATE='2026-12-23'
M.CAT=M.DATA/'catalogue_raw/late_deliveries_20261223_P8'
M.BACKUP=M.DATA/'MODEL_MANIFEST.before_P8_20261223.csv'
M.DELIVERIES={'P8_supplement_shortfall':('jun2080ti:CCB/P8_supplement_shortfall',
    'P8_A5000_20261223_001','a5000/P8_supplement_shortfall',None)}
previous_info=M.info_record
previous_manifest=M.manifest_row


def selected_attempt(di):
    return next((a for a in di.get('attempts',[]) if a.get('attempt')==di.get('selected_attempt')), {})


def info_record(r,di,s,nbytes,v):
    out=previous_info(r,di,s,nbytes,v)
    out['received']=out['received'].replace('scripts/ingest_p6.py','scripts/ingest_p8.py')
    out['p8_extension']=di.get('p8_extension')
    out['p8_recipe']=di.get('p8_recipe')
    out['evaluation_usage']='post-cutoff set; exclude from completed FE/late aggregate'
    return out


M.info_record=info_record
M.selected_attempt=selected_attempt


def manifest_row(rel,info,cols):
    out=previous_manifest(rel,info,cols)
    for key in ('target_recipe_detail','notes'):
        out[key]=out[key].replace('P6 group','P8 group')
    out['notes']+='; P8 post-cutoff cohort; original P6 slot retained in provenance'
    return out


M.manifest_row=manifest_row
if __name__=='__main__':
    cmd,stage,*rest=sys.argv[1:]
    {'survey':base.survey,'download':M.download,'place':M.place,'jobs':M.jobs,
     'info':M.info,'manifest':M.manifest}[cmd](stage,*rest)
