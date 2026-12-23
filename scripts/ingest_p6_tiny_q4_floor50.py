#!/usr/bin/env python3
"""Receiver-only auxiliary Q4>=50% delivery; main55% results remain immutable.

Same staging commands as ingest_p6.py. This module does not execute a detector
or relax the receiver's measurements. Cohort selection must use ACCEPTED.json.
"""
import importlib.util
import sys
from pathlib import Path
REPO=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('tiny_aux_receiver_base',REPO/'scripts/ingest_p6.py')
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
M=base.M
M.DATE='2026-12-23'
M.CAT=M.DATA/'catalogue_raw/late_deliveries_20261223_TinyQ4Floor50'
M.BACKUP=M.DATA/'MODEL_MANIFEST.before_TinyQ4Floor50_20261223.csv'
M.DELIVERIES={'P6_tiny_q4_floor50':('jun2080ti:CCB/P6_tiny_q4_floor50',
    'P6_TINY_Q4_FLOOR50_20261223_001','a5000/P6_tiny_q4_floor50',None)}
describe_before=M.describe
info_before=M.info_record
manifest_before=M.manifest_row


def selected_attempt(di):
    return next((a for a in di.get('attempts',[]) if a.get('attempt')==di.get('selected_attempt')), {})


def describe(di):
    a=di['auxiliary_assessment']
    assert di['auxiliary_only'] and di['original_status']=='INVALID' and di['status']=='VALID'
    assert a['valid'] and a['status']=='VALID_AUX_Q4_50' and not a['original_55_rule_recomputed_pass']
    assert a['rule_id']=='tiny_quanti_q4_floor50_aux_20261223_v1'
    assert di['slot_id'] in a['rule']['slot_ids'] and di['dataset']=='tinyimagenet' and di['family']=='quanti'
    d=describe_before(di)
    # Give new copies an explicit auxiliary category, while SHA deduplication
    # still reuses any checkpoint already present under another category.
    d['cat']=d['cat'].replace('QCB__','QCB-AUX-Q4FLOOR50__',1)
    return d


def info_record(r,di,s,nbytes,v):
    d=info_before(r,di,s,nbytes,v)
    d['received']=d['received'].replace('scripts/ingest_p6.py','scripts/ingest_p6_tiny_q4_floor50.py')
    for key in ('auxiliary_only','original_status','auxiliary_assessment','user_approval','accuracy_floor_by_view'):
        d[key]=di[key]
    d['evaluation_usage']='separate post-cutoff auxiliary cohort; exclude from original55% and FE/late aggregate'
    d['counts_as_new_training']=False
    d['parent_note']='Original same-slot clean-root reuse; unchanged selected checkpoint, no new independent training root. Preserve the delivered lineage_group.'
    return d


def manifest_row(rel,info,cols):
    d=manifest_before(rel,info,cols)
    d['notes']+='; AUX_Q4_FLOOR50 user-approved post-hoc; original INVALID@55%; exclude from main55%/FE/late totals; no new training'
    return d


M.describe=describe;M.info_record=info_record;M.manifest_row=manifest_row;M.selected_attempt=selected_attempt
if __name__=='__main__':
    cmd,stage,*rest=sys.argv[1:]
    {'survey':base.survey,'download':M.download,'place':M.place,'jobs':M.jobs,
     'info':M.info,'manifest':M.manifest}[cmd](stage,*rest)
