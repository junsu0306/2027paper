"""Exercise idle-capacity admission without launching model processes."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import priority_v10 as P
import supervise as S
from common import write
from test_priority_v10 import slot,active
from test_parallel import configured


class IdleCapacityTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        write(self.root/'CPU_QUALIFIED.json',{})
        self.tq=[slot(f't{i}',peak_mib=5500) for i in range(8)]
        self.qt=[slot(f'q{i}','QT',peak_mib=5500) for i in range(8)]
        self.np=[slot(f'n{i}','NP',nonpatch_extension=True,np_ordinal=i,peak_mib=5500) for i in range(3)]
        self.plan=configured(self.tq+self.qt+self.np)
        self.plan['priority_policy']['parallel_main_groups']['borrow_idle_capacity']=True

    def tearDown(self):self.temp.cleanup()

    def allocate(self,slots,running=None):
        running=list(running or []);ready=[(s,False) for s in slots];free={g:24000 for g in range(4)};chosen=[]
        with patch.object(S,'credit',return_value=0):
            for borrow in P.admission_rounds(self.plan):
                for gpu in (0,1,2,3)*2:
                    item=S.dispatch_candidate(self.root,self.plan,ready,running,gpu,free[gpu],borrow)
                    if item:
                        s,smoke=item;ready.remove(item);running.append(active(s,gpu,smoke));free[gpu]-=5500
                        chosen.append((borrow,P.parallel_group(s,self.plan)))
        return running,chosen

    def test_legacy_plan_retains_strict_caps(self):
        del self.plan['priority_policy']['parallel_main_groups']['borrow_idle_capacity']
        self.assertEqual(P.admission_rounds(self.plan),(False,))
        self.assertFalse(P.admit(self.root,self.plan,self.qt[3],[active(s) for s in self.qt[:3]],3,borrow=True))

    def test_np_unavailable_fills_eight_without_breaking_gpu_cap(self):
        running,chosen=self.allocate(self.tq+self.qt)
        self.assertEqual(len(running),8)
        self.assertEqual(chosen[:5].count((False,'TQ')),2)
        self.assertEqual(chosen[:5].count((False,'QT')),3)
        self.assertTrue(all(borrow for borrow,_ in chosen[5:]))
        self.assertTrue(all(sum(int(m['gpu'])==g for m in running)==2 for g in range(4)))

    def test_only_qt_ready_can_use_all_positions(self):
        running,_=self.allocate(self.qt)
        self.assertEqual(P.parallel_counts(self.plan,running),{'TQ':0,'NP':0,'QT':8})

    def test_ready_np_receives_baseline_before_any_borrow(self):
        running,chosen=self.allocate(self.tq+self.qt+self.np)
        self.assertEqual(P.parallel_counts(self.plan,running),{'TQ':2,'NP':3,'QT':3})
        self.assertFalse(any(borrow for borrow,_ in chosen))

    def test_np_recovery_gets_next_available_position_without_preemption(self):
        prior=[active(s,g) for s,g in zip(self.qt[:5]+self.tq[:2],[0,0,1,1,2,2,3])]
        running,chosen=self.allocate([self.np[0],self.qt[5],self.tq[2]],prior)
        self.assertEqual(chosen,[(False,'NP')]);self.assertEqual(running[:7],prior)

    def test_eight_includes_smoke_and_external_work(self):
        running=[active(self.qt[0],i//2,smoke=i==0) for i in range(7)]
        running.append(active(slot('external','NB2'),3))
        self.assertFalse(P.admit(self.root,self.plan,self.tq[0],running,3,borrow=True))

    def test_borrow_does_not_override_actual_free_memory(self):
        prior=[active(s,i) for i,s in enumerate(self.qt[:3])]
        with patch.object(S,'credit',return_value=0):
            self.assertIsNone(S.dispatch_candidate(self.root,self.plan,[(self.qt[3],False)],prior,3,6523,True))
            self.assertIsNotNone(S.dispatch_candidate(self.root,self.plan,[(self.qt[3],False)],prior,3,6524,True))

    def test_receiver_quota_still_blocks_borrow(self):
        s={**self.qt[3],'recovered_route':'c100_quest8','arch':'vgg16bn'}
        peer={**self.qt[0],'recovered_route':'c100_quest8','arch':'vgg16bn'}
        self.plan['slots'] += [s,peer]
        with patch.object(S,'fits',return_value=True):
            self.assertIsNone(S.dispatch_candidate(self.root,self.plan,[(s,False)],[active(peer)],3,24000,True))

    def test_np_cannot_borrow_above_its_target(self):
        self.assertFalse(P.admit(self.root,self.plan,self.np[0],[active(s) for s in self.np],3,borrow=True))

    def test_status_distinguishes_borrowing_from_transition_drain(self):
        running=[active(s,i//2) for i,s in enumerate(self.qt)]
        st=P.status(self.root,self.plan,running)['parallel_main_groups']
        self.assertEqual(st['borrowed_workers'],{'TQ':0,'NP':0,'QT':5})
        self.assertFalse(st['draining_preserved_workers']);self.assertEqual(st['total_worker_limit'],8)


if __name__=='__main__':unittest.main()
