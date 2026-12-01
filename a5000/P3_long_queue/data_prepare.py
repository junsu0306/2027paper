"""Pin existing bundles and build native STL-10 in this run only."""
import concurrent.futures, hashlib, json, os, shutil, tarfile, urllib.request
from pathlib import Path
import numpy as np
from common import read, write, sha, utc, event

URL='https://ai.stanford.edu/~acoates/stl10/stl10_binary.tar.gz'
MD5='91f7769df0f17e558f3565bffb0c7dfb'
FILES={'train_X.bin':'918c2871b30a85fa023e0c44e0bee87f','train_y.bin':'5a34089d4802c674881badbb80307741',
       'test_X.bin':'7f263ba9f9e0b06b93213547f721ac82','test_y.bin':'36f9794fa4beb8a2c72628de14fa638e'}


def md5(path):
    h=hashlib.md5()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()


def download(temp):
    """Eight bounded HTTP ranges from the same official archive, verified as one file."""
    with urllib.request.urlopen(urllib.request.Request(URL,method='HEAD'),timeout=60) as response:
        size=int(response.headers['Content-Length'])
    root=temp.with_suffix('.ranges');root.mkdir(exist_ok=True);part_size=(size+7)//8
    def one(i):
        start=i*part_size;end=min(size,(i+1)*part_size)-1;path=root/f'{i}.part'
        request=urllib.request.Request(URL,headers={'Range':f'bytes={start}-{end}'})
        with urllib.request.urlopen(request,timeout=60) as response,path.open('wb') as out:
            if response.status!=206 or response.headers.get('Content-Range')!=f'bytes {start}-{end}/{size}':raise RuntimeError('range response mismatch')
            shutil.copyfileobj(response,out,length=2**20)
        if path.stat().st_size!=end-start+1:raise RuntimeError('incomplete archive range')
        return path
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:parts=list(pool.map(one,range(8)))
    with temp.open('wb') as out:
        for part in parts:
            with part.open('rb') as inp:shutil.copyfileobj(inp,out,length=2**20)


def prepare(run,p2):
    root=run/'data';root.mkdir(parents=True,exist_ok=True);info={}
    for ds in ('cifar10','gtsrb'):
        old=p2/'data'/f'{ds}.npz';split=p2/'data/manifests'/ds/'split_base.json'
        (root/'manifests'/ds).mkdir(parents=True,exist_ok=True)
        if not (root/f'{ds}.npz').exists():(root/f'{ds}.npz').symlink_to(old.resolve())
        dest=root/'manifests'/ds/'split_base.json'
        if not dest.exists():shutil.copyfile(split,dest)
        info[ds]={'path':str(old.resolve()),'sha256':sha(old),'split_sha256':sha(dest)}
    native_record=root/'STL10_NATIVE.json'
    if native_record.exists():info['stl10native']=read(native_record);return info
    try:
        raw=root/'stl10_raw';raw.mkdir(exist_ok=True);archive=raw/'stl10_binary.tar.gz'
        if not archive.exists():
            for n in range(1,4):
                if (raw/f'download{n}_failure.json').exists():continue
                event(f'STL-10 native download attempt {n} from official Stanford URL started.')
                try:
                    temp=raw/f'download{n}.part'
                    download(temp)
                    if md5(temp)!=MD5:raise ValueError('STL-10 archive MD5 mismatch')
                    os.replace(temp,archive);break
                except Exception as error:
                    write(raw/f'download{n}_failure.json',{'utc':utc(),'error':repr(error),'url':URL})
                    event(f'STL-10 native download attempt {n} failed: {error!r}.')
                    if n==3:raise
        assert md5(archive)==MD5
        with tarfile.open(archive,'r:gz') as tar:
            for name,digest in FILES.items():
                dest=raw/name
                if not dest.exists():
                    with tar.extractfile('stl10_binary/'+name) as stream,dest.open('xb') as out:shutil.copyfileobj(stream,out)
                assert md5(dest)==digest,name
        bundle={}
        for part,n in [('train',5000),('test',8000)]:
            # Official binary is channel-major, with each image stored column-major.
            x=np.fromfile(raw/f'{part}_X.bin',dtype=np.uint8).reshape(n,3,96,96).transpose(0,3,2,1).copy()
            y=np.fromfile(raw/f'{part}_y.bin',dtype=np.uint8).astype(np.int64)-1
            assert x.shape==(n,96,96,3) and y.min()==0 and y.max()==9
            bundle['x_'+part]=x;bundle['y_'+part]=y
        path=root/'stl10native.npz';np.savez(path,**bundle)
        mean=bundle['x_train'].mean(axis=(0,1,2))/255
        std=bundle['x_train'].std(axis=(0,1,2))/255
        rng=np.random.RandomState(2026120101);roles={k:[] for k in ('quant_cal','detector_probe','attack_validation','final_behavior_test')}
        for k in range(10):
            ids=rng.permutation(np.flatnonzero(bundle['y_test']==k));offset=0
            for name,size in [('quant_cal',100),('detector_probe',100),('attack_validation',100),('final_behavior_test',500)]:
                roles[name].extend(map(int,ids[offset:offset+size]));offset+=size
        sets=[set(v) for v in roles.values()];assert sum(map(len,sets))==len(set.union(*sets))==8000
        split=root/'manifests/stl10native/split_base.json'
        canonical=lambda obj:hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        write(split,{'schema':'p3_native_stl10_roles_v1','seed':2026120101,'datasets':{'stl10native':{
            'dataset_sha256':sha(path),'roles':{k:{'indices':v,'index_sha256':canonical(v)} for k,v in roles.items()}}}})
        record={'utc':utc(),'url':URL,'archive_sha256':sha(archive),'archive_md5':MD5,
                'binary_md5':FILES,'path':str(path),'sha256':sha(path),'split_sha256':sha(split),
                'shape_train':[5000,96,96,3],'shape_test':[8000,96,96,3],'unlabeled_used':False,
                'normalization':{'mean':mean.tolist(),'std':std.tolist(),'derived_from':'labeled TRAIN only'},
                'protocol':'supervised all 5000 labeled TRAIN; custom disjoint roles, not the official fold benchmark'}
        write(native_record,record);info['stl10native']=record
        event('Native STL-10 prepared: 96x96 original labeled images, verified archive/binary checksums; reserved final/probe roles fixed.')
    except Exception as error:
        info['stl10native']={'error':repr(error),'status':'DATA_UNAVAILABLE'}
        event(f'Native STL-10 unavailable; H will be skipped without blocking other groups: {error!r}.')
    return info
