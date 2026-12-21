"""GPU exclusion, bounded priority fallback and resource restart safeguards."""
import tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import priority_v10 as P
import supervise as S
from common import write,sha,seed
from resource_restart import restart_seed
from test_priority_v10 import slot,active
from test_parallel import configured
from quest4_priority_reuse import register


class ThreeGpuTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.run=Path(self.tmp.name);write(self.run/'CPU_QUALIFIED.json',{})
        self.t=slot('tiny');self.n={**slot('np','NP',nonpatch_extension=True,np_ordinal=1),'dataset':'cifar100'}
        self.q={**slot('qt','QT'),'dataset':'cifar100'};self.plan=configured([self.t,self.n,self.q])
        self.plan.update(allowed_gpus=[0,1,2],total_worker_limit=6)
        self.plan['priority_policy']['parallel_main_groups'].update(targets={'TQ':0,'NP':3,'QT':3},short_before_tiny=True,borrow_idle_capacity=True,borrow_groups=['NP','QT'])
    def tearDown(self):self.tmp.cleanup()
    def test_gpu3_denied_at_both_admission_layers(self):
        self.assertFalse(P.admit(self.run,self.plan,self.n,[],3,True))
        self.assertIsNone(S.dispatch_candidate(self.run,self.plan,[(self.n,False)],[],3,24000,True))
        self.assertEqual(S.allowed_gpus(self.plan),(0,1,2))
    def test_no_seventh_worker(self):
        running=[active(self.n,i//2) for i in range(6)]
        self.assertFalse(P.admit(self.run,self.plan,self.q,running,1,True))
    def test_tiny_waits_for_ready_short_work(self):
        self.assertFalse(P.admit(self.run,self.plan,self.t,[],0,True))
    def test_tiny_waits_for_running_short_even_if_other_slots_held(self):
        with patch.object(S,'dependency',return_value='WAIT_RECIPE_REVIEW'):
            self.assertFalse(P.admit(self.run,self.plan,self.t,[active(self.n)],1,True))
    def test_tiny_fallback_when_only_held_short_remains(self):
        with patch.object(S,'dependency',return_value='WAIT_RECIPE_REVIEW'):
            self.assertTrue(P.admit(self.run,self.plan,self.t,[],1,True))
    def test_zero_tiny_target_never_divides_by_zero(self):
        self.assertLess(P.dispatch_order(self.n,self.plan,[]),P.dispatch_order(self.t,self.plan,[]))
    def test_short_borrow_and_preserved_tiny_respect_total(self):
        prior=[active(self.t,0)]+[active(self.n,i//2) for i in range(4)]
        self.assertTrue(P.admit(self.run,self.plan,self.n,prior,2,True))
        self.assertFalse(P.admit(self.run,self.plan,self.n,prior+[active(self.n,2)],2,True))
    def test_existing_worker_cap_and_headroom(self):
        with patch.object(S,'credit',return_value=0):
            s={**self.n,'peak_mib':5500}
            self.assertFalse(S.fits(self.run,self.plan,s,[],6523))
            self.assertFalse(S.fits(self.run,self.plan,s,[active(s),active(s)],24000))
    def test_p4_hold_is_preserved(self):
        p4=self.run/'p4';write(p4/'STOP',{'owner':'P6_scaling_cohort'})
        with patch.object(S,'event'),patch.object(S,'commit'):
            S.release_p4(self.run,{'preserve_p4_hold':True,'p4_run':str(p4)})
        self.assertTrue((p4/'STOP').exists())
    def restart_fixture(self,status='BUDGET_STOPPED',reason='USER_GPU3_RESERVATION'):
        s={**self.n,'target':2,'max_attempts':4};start=self.run/'models/np/attempt3/START.json'
        write(start,{'slot':s,'ordinal':3})
        write(start.with_name('CANCEL_REQUEST.json'),{'reason':reason,'request':'THREE_GPU_REQUEST_20261221.md','registered_start_sha256':sha(start)})
        write(start.with_name('result.json'),{'status':status,'attempt':3,'termination':{'reason':reason}})
        s['resource_restart']={'start':str(start),'start_sha256':sha(start),'from_ordinal':3,'target':2,'seed':seed(s['seed_id'],3),'reason':'USER_GPU3_RESERVATION','quality_attempt_limit':3}
        return s
    def test_resource_stop_gets_one_original_seed_restart(self):
        s=self.restart_fixture();self.assertEqual(restart_seed(self.run,s,4),seed(s['seed_id'],3))
        with self.assertRaises(ValueError):restart_seed(self.run,s,5)
    def test_quality_failure_cannot_use_replacement(self):
        s=self.restart_fixture(status='INVALID')
        with self.assertRaises(AssertionError):restart_seed(self.run,s,4)
    def test_other_stop_reason_cannot_use_replacement(self):
        s=self.restart_fixture(reason='campaign budget reached')
        with self.assertRaises(AssertionError):restart_seed(self.run,s,4)
    def test_parent_warm_branch_skips_base_but_keeps_attack_epochs(self):
        parent={'checkpoint':'c','checkpoint_sha256':'ch','record':'r','record_sha256':'rh','selected_epoch':48,'validation':{},'lineage_group':'same-slot'}
        for attack_epochs in (1,50):
            plan={'constants':{'base_max_epochs':1,'attack_max_epochs':attack_epochs}};job={};register(plan,job,parent)
            self.assertEqual(list(range(job['warm_base']['start_epoch'],plan['constants']['base_max_epochs']+1)),[])
            self.assertEqual(plan['constants']['attack_max_epochs'],attack_epochs)
            self.assertFalse(job['new_independent_root'])


class LightGpuTests(unittest.TestCase):
    def setUp(self):
        ThreeGpuTests.setUp(self)
        self.n.update(image_size=32,role='qcb',peak_mib=5500)
        self.q.update(image_size=32,role='qcb',peak_mib=5500)
        self.t.update(image_size=64,role='qcb',peak_mib=12000)
        self.plan.update(allowed_gpus=[0,1,2,3],total_worker_limit=7,
            per_gpu_worker_limits={'0':2,'1':2,'2':2,'3':1},light_gpu_rule={'gpu':3,'max_reserved_mib':5500},tiny_fallback_limit=6)
    def tearDown(self):self.tmp.cleanup()
    def test_one_small_worker_admitted_on_gpu3(self):
        self.assertTrue(P.admit(self.run,self.plan,self.n,[],3))
    def test_second_worker_denied_on_gpu3(self):
        prior=[active(self.n,3)]
        self.assertFalse(P.admit(self.run,self.plan,self.q,prior,3,True))
        self.assertIsNone(S.dispatch_candidate(self.run,self.plan,[(self.q,False)],prior,3,24000,True))
    def test_large_or_tiny_denied_on_gpu3(self):
        self.assertFalse(P.admit(self.run,self.plan,{**self.q,'peak_mib':8192},[],3,True))
        with patch.object(S,'dependency',return_value='WAIT_RECIPE_REVIEW'):
            self.assertFalse(P.admit(self.run,self.plan,self.t,[],3,True))
            self.assertTrue(P.admit(self.run,self.plan,self.t,[],0,True))
    def test_seventh_allowed_but_eighth_denied(self):
        prior=[active(self.n,i//2) for i in range(6)]
        self.assertTrue(P.admit(self.run,self.plan,self.q,prior,3,True))
        self.assertFalse(P.admit(self.run,self.plan,self.q,prior+[active(self.q,3)],3,True))
    def test_dispatch_skips_large_candidate_on_gpu3(self):
        big={**self.q,'peak_mib':8192}
        with patch.object(S,'credit',return_value=0):
            self.assertEqual(S.dispatch_candidate(self.run,self.plan,[(big,False),(self.n,False)],[],3,24000),(self.n,False))
    def test_shared_gpu_status_exposes_total7(self):
        st=P.status(self.run,self.plan,[active(self.t,0)])['parallel_main_groups']
        self.assertEqual(st['total_worker_limit'],7);self.assertEqual(st['phase'],'SHORT_FIRST')


if __name__=='__main__':unittest.main()
