"""Deterministic NP requests, receiver exclusions and resolved targets."""
import copy, hashlib
from collections import defaultdict
from make_slots import DS, FLOOR

CELLS = [
    ('c10-vgg','c10','vgg16bn',(5,1,5)),
    ('c100-r18','c100','resnet18',(3,2,5)),
    ('c100-vgg','c100','vgg16bn',(1,5,5)),
    ('gtsrb-r18','gtsrb','resnet18',(0,1,0)),
    ('gtsrb-vgg','gtsrb','vgg16bn',(5,5,5)),
]
TRIGGERS = {
    'blend': {'kind':'blended','alpha':.2,'seed':2026111801},
    'wanet': {'kind':'wanet','seed':2026111802,'k':4,'s':.5,'grid_rescale':1.,'cross_ratio':2.,'pc':.1},
    'sig': {'kind':'sig'},
}
RECEIVER = {
    ('c10-vgg','wanet'):[0,1,9], ('c100-r18','blend'):[25,64],
    ('c100-r18','wanet'):[14,16,70], ('c100-vgg','blend'):[24,39,55,89],
    ('gtsrb-r18','wanet'):[13,14,38],
}
SPARES = [(c,'wanet') for c,_,_,_ in CELLS]+[
    ('gtsrb-vgg','blend'),('gtsrb-vgg','sig'),('c100-r18','sig'),('c100-vgg','sig'),
    ('c10-vgg','blend'),('c10-vgg','sig'),('c100-vgg','blend')]


def build(source, start_index):
    rows=[];used=defaultdict(set);rounds=defaultdict(int)
    lookup={c:(ds,arch,dict(zip(TRIGGERS,counts))) for c,ds,arch,counts in CELLS}
    requests=[(cell,trigger,False) for cell,_,_,counts in CELLS
              for trigger,n in zip(TRIGGERS,counts) for _ in range(n)]
    requests += [(cell,trigger,True) for cell,trigger in SPARES]
    for ordinal,(cell,trigger,spare) in enumerate(requests,1):
        ds,arch,_=lookup[cell];dataset,k=DS[ds];group='NPX' if spare else 'NP'
        family='ma' if ordinal%2 else 'tian';key=(cell,trigger);rounds[key]+=1
        sid=f'P6-{group}-{trigger}-{cell}-s{ordinal:03d}'
        initial=int(hashlib.sha256(sid.encode()).hexdigest(),16)%k
        excluded=set(RECEIVER.get(key,[]));unavailable=used[key]|excluded
        offset=next(n for n in range(k) if (initial+n)%k not in unavailable)
        target=(initial+offset)%k;used[key].add(target)
        s={'slot_id':sid,'seed_id':sid,'group':group,'variant':f'{trigger}-{cell}',
            'family':family,'bits':'8bit','role':'qcb','dataset':dataset,'K':k,'arch':arch,
            'image_size':32,'accuracy_floor':FLOOR[(arch,ds)],'max_attempts':3,
            'evaluation_role':'attack_validation','model_partition':'final_evaluation','hold_unopened':True,
            'priority':22 if not spare else 42,'round':rounds[key],'spare':spare,
            'target_recipe':'INT8-fbgemm' if family=='ma' else 'INT8-qnnpack',
            'trigger':copy.deepcopy(TRIGGERS[trigger]),'target':target,
            'target_rule':{'kind':'sha256_linear_probe','hash_target':initial,'probe_steps':offset,
                'scope':f'{cell}/{trigger}','receiver_targets':sorted(excluded)},
            'np_ordinal':ordinal,'np_cell':cell,'np_trigger':trigger,'nonpatch_extension':True,
            'deployment_calibration':'train_dev_1000','source':str(source),'peak_mib':5500,
            'quota_key':f'NP_{cell}_{trigger}','smoke_key':f'NP_{cell}_{family}_{trigger}_8bit',
            'registration_index':start_index+ordinal-1,'queue_index':start_index+ordinal-1,
            'request_file':'REQUEST.md','request_commit':'adf864ef'}
        s['registered_spec']=copy.deepcopy(s);rows.append(s)
    assert len(rows)==60 and sum(not s['spare'] for s in rows)==48
    return rows


def build_current(source, start_index):
    """Append the 16:24 UTC correction without reassigning registered identities."""
    rows=build(source,start_index)
    original=next(s for s in rows if s['np_cell']=='gtsrb-r18' and s['np_trigger']=='wanet' and not s['spare'])
    s=copy.deepcopy(original);s.pop('registered_spec')
    sid='P6-NP-wanet-gtsrb-r18-s061';k=s['K']
    used={x['target'] for x in rows if x['np_cell']==s['np_cell'] and x['np_trigger']==s['np_trigger']}
    excluded=set(RECEIVER[('gtsrb-r18','wanet')]);base=int(hashlib.sha256(sid.encode()).hexdigest(),16)%k
    offset=next(n for n in range(k) if (base+n)%k not in used|excluded)
    s.update(slot_id=sid,seed_id=sid,np_ordinal=61,round=2,family='ma',target_recipe='INT8-fbgemm',
        target=(base+offset)%k,registration_index=start_index+60,queue_index=start_index+60,
        request_commit='69698379',target_rule={'kind':'sha256_linear_probe','hash_target':base,
            'probe_steps':offset,'scope':'gtsrb-r18/wanet','receiver_targets':sorted(excluded)})
    s['registered_spec']=copy.deepcopy(s);rows.append(s)
    assert len(rows)==61 and sum(not x['spare'] for x in rows)==49
    return rows
