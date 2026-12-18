"""Exercise admission decisions with preserved running workers and immutable results."""
import tempfile,types,unittest
from pathlib import Path
from unittest.mock import patch
import supervise as S
import priority_v10 as P
import carryover
from common import write


def slot(name,group='TQ',**kw):
    return dict(slot_id=name,seed_id=name,group=group,dataset='tinyimagenet',arch='resnet18',
        variant='plain' if group=='TB' else 'quest8',round=1,queue_index=1,smoke_key=name,
        max_attempts=3,quota_key=name,model_partition='final_evaluation',**kw)


def plan(slots):
    return {'slots':slots,'priority_policy':{'tb_workers':2,'quanti_gpu':2,
        'main_tq_slots':[s['slot_id'] for s in slots if s['group'] in ('TQ','RTQ2') and not s.get('spare')],
        'main_qt_slots':[s['slot_id'] for s in slots if s['group'] in ('QT','RQT')],
        'improvement_slots':[s['slot_id'] for s in slots if s.get('c100_improvement')],
        'c100_receiver_total_targets':{'resnet18':4,'vgg16bn':1}}}


def done(root,s,status='VALID'):
    write(root/'models'/s['slot_id']/'attempt1/result.json',{'status':status})


def active(s,gpu=0,smoke=False):return {'slot':s,'gpu':str(gpu),'smoke':smoke}


class PriorityTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        write(self.root/'CPU_QUALIFIED.json',{})
    def tearDown(self):self.tmp.cleanup()

    def test_tb_tq_bypass_old_nb2_gate_but_qt_waits_for_new_tq(self):
        tb,tq,qt=slot('tb','TB'),slot('tq'),slot('qt','QT');p=plan([tb,tq,qt])
        p.update(carryover={'slots':[slot('unfinished_p4')]},p4_run=str(self.root/'p4'))
        self.assertIsNone(S.dependency(self.root,p,tb));self.assertIsNone(S.dependency(self.root,p,tq))
        self.assertEqual(S.dependency(self.root,p,qt),'WAIT_PRIORITY_TINY_QCB')
        done(self.root,tq);self.assertIsNone(S.dependency(self.root,p,qt))

    def test_t8_design_models_do_not_satisfy_new_tq(self):
        t8,tq,qt=slot('t8','T8'),slot('new_quest8'),slot('qt','QT');p=plan([t8,tq,qt]);done(self.root,t8)
        self.assertEqual(S.dependency(self.root,p,qt),'WAIT_PRIORITY_TINY_QCB')
        self.assertFalse(S.terminal(self.root,tq))

    def test_tb_target_counts_smoke_and_prevents_overshoot(self):
        a,b,c=slot('a','TB'),slot('b','TB'),slot('c','TB');p=plan([a,b,c])
        self.assertTrue(P.admit(self.root,p,b,[active(a,smoke=True)],1))
        self.assertFalse(P.admit(self.root,p,c,[active(a),active(b,1)],3))

    def test_tb_refill_prevents_lower_jobs_from_consuming_needed_space(self):
        tb,tq=slot('tb','TB'),slot('tq');c8=slot('c8','C8D',c100_improvement={'order':0});p=plan([tb,tq,c8])
        self.assertFalse(P.admit(self.root,p,tq,[],0))
        self.assertTrue(P.admit(self.root,p,c8,[],0))
        b=slot('b','TB');p['slots'].append(b)
        self.assertTrue(P.admit(self.root,p,tq,[active(tb),active(b,1)],3))

    def test_no_deadlock_when_tb_has_no_currently_eligible_slot(self):
        tb,tq=slot('tb','TB'),slot('tq');p=plan([tb,tq])
        write(self.root/'smoke_gates/tb.json',{'pass':False})
        self.assertFalse(P.tb_refill_needed(self.root,p,[]))
        self.assertTrue(P.admit(self.root,p,tq,[],0))

    def test_reserved_gpu_drains_without_admitting_small_jobs(self):
        q=slot('q','RTQ2',recovered_route='tiny_quanti');tb=slot('tb','TB');old=slot('old','QT');p=plan([q,tb,old])
        self.assertFalse(P.admit(self.root,p,tb,[],2))
        self.assertFalse(P.admit(self.root,p,old,[],2))
        self.assertFalse(P.admit(self.root,p,q,[active(old,2)],2))
        self.assertTrue(P.admit(self.root,p,q,[],2))
        self.assertFalse(P.admit(self.root,p,q,[],0))
        self.assertFalse(P.admit(self.root,p,q,[active(q,2,True)],2))

    def test_release_gpu_when_only_ineligible_quanti_spares_remain(self):
        q=slot('q','RTQ2',recovered_route='tiny_quanti');sp=slot('sp','RTQ2X',recovered_route='tiny_quanti',spare=True)
        tb=slot('tb','TB');p=plan([q,sp,tb]);done(self.root,q)
        self.assertFalse(P.quanti_reserved(self.root,p))
        self.assertTrue(P.admit(self.root,p,tb,[],2))

    def test_shared_quanti_can_join_tq_on_any_gpu_and_releases_gpu2(self):
        q=slot('q','RTQ2',recovered_route='tiny_quanti');tq=slot('tq');p=plan([q,tq])
        p['priority_policy']['quanti_shared']=True
        for gpu in range(4):self.assertTrue(P.admit(self.root,p,q,[active(tq,gpu)],gpu))
        self.assertTrue(P.admit(self.root,p,tq,[active(q,2)],2))
        self.assertFalse(P.status(self.root,p,[active(q,1)])['quanti_reserved'])

    def test_c100_waits_for_improvements_then_obeys_receiver_quota(self):
        c8=slot('c8','C8D',c100_improvement={'order':0});c8['max_attempts']=1
        v=slot('v','RQT',recovered_route='c100_quest8');v['arch']='vgg16bn'
        nxt=slot('next','RQT',recovered_route='c100_quest8');nxt['arch']='vgg16bn'
        p=plan([c8,v,nxt]);self.assertEqual(S.dependency(self.root,p,v),'WAIT_C100_RECIPE_DIAGNOSIS')
        done(self.root,c8,'INVALID');self.assertIsNone(S.dependency(self.root,p,v));done(self.root,v)
        self.assertEqual(S.dependency(self.root,p,nxt),'SKIPPED_CONDITION')

    def test_c100_completed_plus_running_reservations_bound_launches(self):
        roots=[slot(f'r{i}','RQT',recovered_route='c100_quest8') for i in range(5)];p=plan(roots);done(self.root,roots[0])
        self.assertTrue(S.quota_available(self.root,p,roots[3],[active(roots[1]),active(roots[2])]))
        self.assertFalse(S.quota_available(self.root,p,roots[4],[active(s) for s in roots[1:4]]))
        for s in roots:s['arch']='vgg16bn'
        self.assertFalse(S.quota_available(self.root,p,roots[1],[]))

    def test_order_matches_request_and_all_spares_are_last(self):
        c8=slot('c8','C8D',c100_improvement={'order':0});tb=slot('tb','TB')
        q=slot('q','RTQ2',recovered_route='tiny_quanti');tq=slot('tq');qt=slot('qt','QT')
        carry=slot('p4','NB2',carryover=True,carryover_index=0);sp=slot('sp','TBX',spare=True)
        expected=[c8,tb,q,tq,qt,carry,sp];p=plan(expected)
        self.assertEqual(sorted(reversed(expected),key=lambda s:carryover.order(s,p)),expected)

    def test_carryover_waits_for_tq_then_qt_without_stopping_existing(self):
        tq,qt=slot('tq'),slot('qt','QT');old=slot('p4','NB2',carryover=True,carryover_index=0)
        p=plan([tq,qt]);p.update(p4_run=str(self.root/'p4'),carryover={'p4_plan':'plan.json','slots':[old]})
        write(self.root/'p4/plan.json',{})
        with patch.object(carryover,'scheduler',return_value=types.SimpleNamespace(dependency=lambda *a,**k:None)):
            self.assertEqual(carryover.dependency(self.root,p,old),'WAIT_TQ_COMPLETE')
            done(self.root,tq);self.assertEqual(carryover.dependency(self.root,p,old),'WAIT_QT_COMPLETE')
            done(self.root,qt);self.assertIsNone(carryover.dependency(self.root,p,old))
            write(self.root/'p4/models/p4/attempt1/START.json',{})
            self.assertEqual(carryover.dependency(self.root,p,old),'WAIT_EXISTING_P4_ATTEMPT')


if __name__=='__main__':unittest.main()
