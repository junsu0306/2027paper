"""Qualify parallel queue transitions without running model training."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import priority_v10 as P
import supervise as S
from common import write
from test_priority_v10 import slot, plan, active, done


def configured(slots):
    value=plan(slots)
    value['priority_policy'].update(quanti_shared=True,
        parallel_main_groups={'targets':{'TQ':2,'NP':3,'QT':3},'tie_order':['NP','QT','TQ']})
    value['max_workers_per_gpu']=2
    return value


class ParallelTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        write(self.root/'CPU_QUALIFIED.json',{})
        self.tq=slot('tiny')
        self.np=slot('nonpatch','NP',nonpatch_extension=True,np_ordinal=1)
        self.qt=slot('small','QT')
        self.plan=configured([self.tq,self.np,self.qt])

    def tearDown(self):self.temp.cleanup()

    def test_parallel_dependencies_do_not_wait_for_other_groups(self):
        for s in (self.tq,self.np,self.qt):
            self.assertIsNone(S.dependency(self.root,self.plan,s))

    def test_legacy_plan_still_waits(self):
        del self.plan['priority_policy']['parallel_main_groups']
        self.assertEqual(S.dependency(self.root,self.plan,self.np),'WAIT_PRIORITY_TINY_QCB')
        done(self.root,self.tq)
        self.assertEqual(S.dependency(self.root,self.plan,self.qt),'WAIT_PRIORITY_NONPATCH')

    def test_running_tiny_over_cap_drains_without_blocking_np_or_qt(self):
        running=[active(self.tq,i//2) for i in range(8)]
        self.assertFalse(P.admit(self.root,self.plan,self.tq,running,0))
        self.assertTrue(P.admit(self.root,self.plan,self.np,running,0))
        self.assertTrue(P.admit(self.root,self.plan,self.qt,running,0))
        self.assertTrue(P.status(self.root,self.plan,running)['parallel_main_groups']['draining_preserved_workers'])

    def test_caps_count_smoke_training_and_all_gpus(self):
        for s,cap in ((self.tq,2),(self.np,3),(self.qt,3)):
            running=[active(s,i,smoke=i==0) for i in range(cap)]
            self.assertFalse(P.admit(self.root,self.plan,s,running,3))
            self.assertTrue(P.admit(self.root,self.plan,s,running[:-1],3))

    def test_first_two_released_positions_go_to_different_waiting_groups(self):
        running=[active(self.tq,i//2) for i in range(8)]
        choices=[self.tq,self.np,self.qt]
        selected=[]
        for _ in range(2):
            running.pop(0)
            candidates=[s for s in choices if P.admit(self.root,self.plan,s,running,0)]
            s=min(candidates,key=lambda x:P.dispatch_order(x,self.plan,running))
            selected.append(P.parallel_group(s,self.plan));running.append(active(s))
        self.assertEqual(selected,['NP','QT'])

    def test_recomputed_order_reaches_two_three_three(self):
        running=[]
        for _ in range(8):
            candidates=[s for s in (self.tq,self.np,self.qt) if P.admit(self.root,self.plan,s,running,0)]
            s=min(candidates,key=lambda x:P.dispatch_order(x,self.plan,running))
            running.append(active(s))
        self.assertEqual(P.parallel_counts(self.plan,running),{'TQ':2,'NP':3,'QT':3})
        self.assertFalse(P.status(self.root,self.plan,running)['parallel_main_groups']['draining_preserved_workers'])

    def test_group_internal_registered_order_unchanged(self):
        later={**self.np,'slot_id':'later','np_ordinal':2}
        self.assertLess(P.dispatch_order(self.np,self.plan,[]),P.dispatch_order(later,self.plan,[]))

    def test_failed_smoke_still_blocks(self):
        write(self.root/'smoke_gates'/f"{self.np['smoke_key']}.json",{'pass':False})
        self.assertEqual(S.dependency(self.root,self.plan,self.np),'SKIPPED_SMOKE_FAILED')

    def test_first_three_failure_gate_still_blocks(self):
        members=[{**self.np,'slot_id':f'np{i}','round':i,'quota_key':'cell'} for i in range(1,5)]
        self.plan['slots']+=members
        for s in members[:3]:
            for ordinal in range(1,4):
                write(self.root/'models'/s['slot_id']/f'attempt{ordinal}/result.json',{'status':'INVALID'})
        with patch.object(S,'event'),patch.object(S,'commit'):
            self.assertEqual(S.dependency(self.root,self.plan,members[-1]),'SKIPPED_CONDITION')

    def test_spares_still_wait_for_main_groups(self):
        spare={**self.tq,'slot_id':'spare','spare':True}
        self.plan['slots'].append(spare)
        self.assertIsNone(P.parallel_group(spare,self.plan))
        self.assertEqual(S.dependency(self.root,self.plan,spare),'WAIT_MAIN_GROUPS')

    def test_group_admission_cannot_override_gpu_worker_or_memory_limits(self):
        s={**self.np,'peak_mib':5500}
        self.assertTrue(P.admit(self.root,self.plan,s,[],0))
        with patch.object(S,'credit',return_value=0):
            assigned=[active({**self.tq,'peak_mib':8192},0),active({**self.qt,'peak_mib':5500},0)]
            self.assertFalse(S.fits(self.root,self.plan,s,assigned,24000))
            self.assertFalse(S.fits(self.root,self.plan,s,[],6500))
            self.assertTrue(S.fits(self.root,self.plan,s,[],6524))


if __name__=='__main__':unittest.main()
