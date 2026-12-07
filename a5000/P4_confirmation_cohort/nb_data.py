"""Deterministic GTSRB10 derivation and read-only TinyImageNet registration."""
import hashlib,json,os,shutil
from pathlib import Path
import numpy as np
from common import REPO,read,write,sha,utc,event


def canonical(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()


def content(images,labels,indices):
    h=hashlib.sha256()
    for i in indices:
        h.update(int(i).to_bytes(8,'little'));h.update(int(labels[i]).to_bytes(4,'little',signed=True));h.update(np.ascontiguousarray(images[i]).tobytes())
    return h.hexdigest()


def prepare(run):
    root=run/'data';record=root/'GTSRB10_REGISTERED.json'
    old=read(run/'DATA.json');source=Path(old['gtsrb']['path']);split=root/'manifests/gtsrb/split_base.json'
    assert sha(source)=='c73fecdcf50615d7a80e0528fa74a166c1467a825c70d8716300461b5795105f'
    assert sha(split)=='606ebc41280cdb958daeab8c84e7b5b6e55d1820b845fab58887c0e8f03993f6'
    if not record.exists():
        z=np.load(source);counts=np.bincount(z['y_train']);ranked=sorted(range(len(counts)),key=lambda c:(-counts[c],c))[:10]
        classes=sorted(ranked);assert all(counts[c]>500 for c in classes)
        rng=np.random.RandomState(20261207);train_ids=np.concatenate([rng.choice(np.flatnonzero(z['y_train']==c),500,replace=False) for c in classes])
        test_ids=np.flatnonzero(np.isin(z['y_test'],classes));mapping={c:i for i,c in enumerate(classes)}
        arrays={'x_train':z['x_train'][train_ids],'y_train':np.array([mapping[int(c)] for c in z['y_train'][train_ids]],dtype=np.int64),
                'x_test':z['x_test'][test_ids],'y_test':np.array([mapping[int(c)] for c in z['y_test'][test_ids]],dtype=np.int64)}
        roles={k:[] for k in ('quant_cal','detector_probe','attack_validation','final_behavior_test')}
        for c in range(10):
            ids=rng.permutation(np.flatnonzero(arrays['y_test']==c));assert len(ids)>300
            for k,start,end in [('quant_cal',0,100),('detector_probe',100,200),('attack_validation',200,300),('final_behavior_test',300,None)]:
                roles[k].extend(map(int,ids[start:end]))
        roles={k:sorted(v) for k,v in roles.items()}
        path=root/'gtsrb10.npz';temp=root/'gtsrb10.tmp'
        assert not path.exists(),'partial registration requires inspection before rewriting'
        with temp.open('xb') as f:np.savez_compressed(f,**arrays)
        os.replace(temp,path)
        normalization={'mean':np.round(arrays['x_train'].mean(axis=(0,1,2))/255,4).tolist(),
                       'std':np.round(arrays['x_train'].std(axis=(0,1,2))/255,4).tolist(),'derived_from':'selected balanced TRAIN only, rounded to four decimals'}
        entry={'dataset':'gtsrb10','dataset_path':str(path),'dataset_sha256':sha(path),'n_test':len(test_ids),'seed':20261207,
            'legacy_scan_calib_excluded_from_detector_roles':0,
            'roles':{k:{'count':len(v),'indices':v,'index_sha256':canonical(v),'content_sha256':content(arrays['x_test'],arrays['y_test'],v),
                        'label_histogram':np.bincount(arrays['y_test'][v],minlength=10).tolist()} for k,v in roles.items()}}
        body={'schema_version':1,'study_id':'P4_NB_GTSRB10_v1','seed_offset':0,'probe_size':1000,'datasets':{'gtsrb10':entry}}
        dest=root/'manifests/gtsrb10/split_base.json';write(dest,{**body,'manifest_sha256':canonical(body)})
        info={'utc':utc(),'path':str(path),'sha256':sha(path),'split_sha256':sha(dest),'normalization':normalization,
            'source_path':str(source),'source_sha256':sha(source),'source_split_sha256':sha(split),'numpy_version':np.__version__,
            'source_classes_ranked':list(map(int,ranked)),'source_classes_sorted':list(map(int,classes)),
            'label_map':{str(c):i for c,i in mapping.items()},'source_train_counts':{str(c):int(counts[c]) for c in classes},
            'train_source_indices':train_ids.tolist(),'test_source_indices':test_ids.tolist(),
            'train_counts':[500]*10,'test_counts':np.bincount(arrays['y_test'],minlength=10).tolist(),
            'role_counts':{k:len(v) for k,v in roles.items()},'seed':20261207,
            'algorithm':'one RandomState, TRAIN500/class in sorted original-class order; then per-class TEST permutation, 100/class/cal-probe-validation, remainder final; stored role indices sorted',
            'registration_receipt':'delivery/registration_nb_data_v1/REMOTE_VERIFIED.json'}
        write(record,info)
        event(f'Built GTSRB10: classes {classes}, 5000 balanced TRAIN, {len(test_ids)} TEST; data and split hashes registered locally.')
    info=read(record);assert sha(info['path'])==info['sha256']
    tiny=read(REPO/'runs/P2_A5000_20261128_001/DATA.json');assert sha(tiny['path'])==tiny['data_sha256'] and sha(tiny['split'])==tiny['split_sha256']
    path=root/'tinyimagenet.npz'
    if not path.exists():path.symlink_to(tiny['path'])
    target=root/'manifests/tinyimagenet/split_base.json';target.parent.mkdir(parents=True,exist_ok=True)
    if not target.exists():shutil.copyfile(tiny['split'],target)
    assert sha(path)==tiny['data_sha256'] and sha(target)==tiny['split_sha256']
    return {'gtsrb10':info,'tinyimagenet':{'path':tiny['path'],'sha256':tiny['data_sha256'],'split_sha256':tiny['split_sha256'],
            'normalization':tiny['normalization'],'shape_train':[100000,64,64,3],'shape_test':[10000,64,64,3]}}


def verify(run):
    info=read(run/'data/GTSRB10_REGISTERED.json');z=np.load(info['path']);source=np.load(info['source_path'])
    counts=np.bincount(source['y_train']);expected=sorted(sorted(range(len(counts)),key=lambda c:(-int(counts[c]),c))[:10])
    assert expected==info['source_classes_sorted'];mapping=np.full(len(counts),-1)
    for i,c in enumerate(expected):mapping[c]=i
    train=info['train_source_indices'];test=info['test_source_indices'];assert len(set(train))==5000
    assert np.array_equal(z['x_train'],source['x_train'][train]) and np.array_equal(z['y_train'],mapping[source['y_train'][train]])
    assert np.array_equal(test,np.flatnonzero(np.isin(source['y_test'],expected)))
    assert np.array_equal(z['x_test'],source['x_test'][test]) and np.array_equal(z['y_test'],mapping[source['y_test'][test]])
    assert np.array_equal(np.bincount(z['y_train']),[500]*10)
    split=read(run/'data/manifests/gtsrb10/split_base.json');roles=split['datasets']['gtsrb10']['roles']
    parts=[set(v['indices']) for v in roles.values()]
    assert sum(map(len,parts))==len(set.union(*parts))==len(z['y_test'])
    for name,v in roles.items():
        assert v['count']==len(v['indices']) and canonical(v['indices'])==v['index_sha256']
        assert content(z['x_test'],z['y_test'],v['indices'])==v['content_sha256']
        if name!='final_behavior_test':assert v['label_histogram']==[100]*10
    # Independent channel-wise calculation on [0,1] data, no TEST contribution.
    for key,fn in [('mean',np.mean),('std',np.std)]:
        actual=[round(float(fn(z['x_train'][...,c].astype(np.float64)/255)),4) for c in range(3)]
        assert actual==info['normalization'][key]
    assert canonical({k:v for k,v in split.items() if k!='manifest_sha256'})==split['manifest_sha256']
    assert sha(info['path'])==info['sha256'] and sha(run/'data/manifests/gtsrb10/split_base.json')==info['split_sha256']
    return {'utc':utc(),'pass':True,'balanced_training':True,'source_image_and_label_identity':True,
            'top10_tie_break_and_label_mapping':True,'test_partition_disjoint_and_exhaustive':True,'role_counts':info['role_counts'],
            'train_only_normalization_recomputed':True,'data_sha256':info['sha256'],'split_sha256':info['split_sha256']}
