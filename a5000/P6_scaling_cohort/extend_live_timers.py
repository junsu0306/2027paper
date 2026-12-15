"""Host-side, PID-checked alarm extension; never changes model or Python state."""
import argparse
import ctypes
import datetime
import hashlib
import json
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def alarm_update(pid, seconds):
    if not shutil.which('gdb'):
        raise RuntimeError('gdb is required; no process was changed')
    if not 1 <= seconds <= 72 * 3600:
        raise ValueError('timer outside approved limit')
    commands=['set pagination off','set confirm off','set debuginfod enabled off',
              'set scheduler-locking on',f'set $p6_old = (unsigned int) alarm({seconds})',
              f'set $p6_check = (unsigned int) alarm({seconds})',
              'printf "P6_ALARM old=%u check=%u\\n", $p6_old, $p6_check','detach']
    args=['gdb','--nx','--batch','--quiet','-p',str(pid)]
    for command in commands:args+=['-ex',command]
    result=subprocess.run(args,capture_output=True,text=True,timeout=45)
    match=re.search(r'P6_ALARM old=(\d+) check=(\d+)',result.stdout)
    if result.returncode or not match:
        raise RuntimeError('alarm update was not verified: '+(result.stdout+result.stderr)[-2500:])
    old,check=map(int,match.groups())
    if not seconds-3 <= check <= seconds:
        raise RuntimeError(f'new alarm verification failed: requested{seconds}, observed{check}')
    return {'old_remaining_s':old,'new_remaining_s':check,'requested_remaining_s':seconds}


def self_test():
    # This disposable child explicitly permits debugging of itself only. This
    # neither changes host ptrace policy nor grants access to training workers.
    with tempfile.TemporaryDirectory(prefix='p6-alarm-probe-') as directory:
        path=Path(directory)/'probe.json'
        program='''import ctypes,json,os,signal,sys,time
from pathlib import Path
assert ctypes.CDLL(None).prctl(0x59616d61,ctypes.c_ulong(-1),0,0,0)==0
signal.alarm(45)
count=0
while True:
 count+=1
 p=Path(sys.argv[1]);tmp=p.with_suffix('.tmp')
 tmp.write_text(json.dumps({'pid':os.getpid(),'count':count,'remaining':signal.getitimer(signal.ITIMER_REAL)[0]}));os.replace(tmp,p)
 time.sleep(.1)
'''
        child=subprocess.Popen([sys.executable,'-u','-c',program,str(path)])
        try:
            for _ in range(50):
                if path.exists():break
                time.sleep(.1)
            before=json.loads(path.read_text());result=alarm_update(child.pid,90)
            time.sleep(.3);after=json.loads(path.read_text())
            assert 0 < result['old_remaining_s'] <= 45
            assert 85 < after['remaining'] <= 90 and after['count'] > before['count']
            return {'pass':True,'alarm':result,'continued_after_detach':True}
        finally:
            child.terminate();child.wait(timeout=5)


def docker_read(container,path):
    return subprocess.check_output(['docker','exec',container,'cat',path])


def mapping(container,pid,run,slot,ordinal):
    init=int(subprocess.check_output(['docker','inspect','-f','{{.State.Pid}}',container],text=True).strip())
    namespace=os.readlink(f'/proc/{init}/ns/pid');matches=[]
    for entry in Path('/proc').iterdir():
        if not entry.name.isdigit():continue
        try:
            if os.readlink(entry/'ns/pid')!=namespace:continue
            status=dict(line.split(':',1) for line in (entry/'status').read_text().splitlines() if ':' in line)
            if int(status['NSpid'].split()[-1])!=pid:continue
            args=(entry/'cmdline').read_bytes().split(b'\0')
            for flag,value in [('--run',run),('--slot',slot),('--ordinal',str(ordinal))]:
                index=args.index(flag.encode());assert args[index+1]==value.encode()
            assert any(value.endswith(b'/P6_scaling_cohort/attempt.py') for value in args)
            matches.append((int(entry.name),(entry/'stat').read_text().split(') ',1)[1].split()[19]))
        except (FileNotFoundError,ProcessLookupError,PermissionError,KeyError,ValueError):continue
    if len(matches)!=1:raise RuntimeError(f'worker identity ambiguous or gone: {slot}, {matches}')
    return matches[0]


def apply(container,run):
    capability=dict(line.split(':',1) for line in Path('/proc/self/status').read_text().splitlines() if ':' in line)
    if not int(capability['CapEff'],16)&(1<<19):
        raise RuntimeError('run on the Docker host with CAP_SYS_PTRACE; no worker changed')
    request=json.loads(docker_read(container,run+'/LIVE_TIMER_REQUEST_v20.json'))
    assert request['run']==run and request['container']==container and request['attempt_limit_hours']==72
    plan_bytes=docker_read(container,run+'/plan_v20.json')
    assert hashlib.sha256(plan_bytes).hexdigest()==request['plan_sha256']
    plan=json.loads(plan_bytes);assert plan['attempt_limit_hours']==72 and plan['worker_limit_hours']==1500
    pointer=json.loads(docker_read(container,run+'/ACTIVE_PLAN.json'));assert pointer['path']=='plan_v20.json'
    reg=json.loads(docker_read(container,run+'/REGISTRATION.json'))
    receipt=json.loads(docker_read(container,run+'/'+reg['receipt']))
    assert receipt['status']=='REMOTE_VERIFIED'
    assert receipt['files_sha256'][reg['prefix']+'/plan.json']==request['plan_sha256']
    probe=self_test();print(json.dumps({'self_test':probe}),flush=True)
    results=[]
    for target in request['targets']:
        start_path=target['start_path'];start_bytes=docker_read(container,start_path)
        assert hashlib.sha256(start_bytes).hexdigest()==target['start_sha256']
        meta=json.loads(start_bytes);assert meta['pid']==target['pid'] and not meta['smoke']
        pid,ticks=mapping(container,target['pid'],run,target['slot'],target['ordinal'])
        destination=start_path.removesuffix('/START.json')+'/LIVE_ALARM_EXTENDED_v20.json'
        existing=subprocess.run(['docker','exec',container,'cat',destination],capture_output=True)
        if existing.returncode==0:
            previous=json.loads(existing.stdout)
            assert previous['status']=='LIVE_ALARM_EXTENDED'
            assert previous['container_pid']==target['pid'] and previous['host_pid']==pid
            assert previous['host_start_ticks']==ticks and previous['start_sha256']==target['start_sha256']
            assert previous['new_deadline_unix']==target['new_deadline_unix']
            print(json.dumps({'already_extended':previous}),flush=True)
            results.append(previous);continue
        seconds=math.floor(target['new_deadline_unix']-time.time())
        assert 1<=seconds<=72*3600
        assert mapping(container,target['pid'],run,target['slot'],target['ordinal'])==(pid,ticks)
        changed=alarm_update(pid,seconds)
        result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'host_pid':pid,
            'host_start_ticks':ticks,'container_pid':target['pid'],'slot':target['slot'],
            'ordinal':target['ordinal'],'start_sha256':target['start_sha256'],
            'plan_sha256':request['plan_sha256'],'new_deadline_unix':target['new_deadline_unix'],
            'status':'LIVE_ALARM_EXTENDED','training_state_modified':False,**changed}
        # Publish a separate immutable receipt; old START/results stay untouched.
        writer='import os,sys; p=sys.argv[1]; f=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(f,sys.stdin.buffer.read()); os.fsync(f); os.close(f)'
        subprocess.run(['docker','exec','-i',container,'/usr/bin/python3','-c',writer,destination],
            input=(json.dumps(result,indent=2)+'\n').encode(),check=True)
        results.append(result);print(json.dumps(result),flush=True)
    return results


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--self-test',action='store_true')
    parser.add_argument('--container');parser.add_argument('--run');args=parser.parse_args()
    if args.self_test:print(json.dumps(self_test(),indent=2))
    else:
        assert args.container and args.run
        apply(args.container,args.run)
