import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import recipe_review as R
import tian_improve as T
import priority_v10 as P
from common import write
from test_priority_v10 import slot,plan,active


class ImprovementTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.s=slot('s',source='/frozen',role='qcb',family='tian',bits='W4A4',trigger={'kind':'patch'})
        self.p=plan([self.s]);self.p['recipe_review']={'invalid_without_success':2}
        R._groups.clear();R._cache.clear()
    def tearDown(self):self.tmp.cleanup()
    def outcome(self,ordinal,status,smoke=False):
        write(self.root/('smoke' if smoke else 'models')/'s'/f'attempt{ordinal}/result.json',{'status':status})
    def reason(self):
        with patch.object(R,'event'),patch.object(R,'commit'):return R.reason(self.root,self.p,self.s)
    def test_two_invalid_holds_new_recipe_jobs(self):
        self.outcome(1,'INVALID');self.assertIsNone(self.reason())
        self.outcome(2,'INVALID');self.assertEqual(self.reason(),'WAIT_RECIPE_REVIEW')
    def test_success_releases_hold(self):
        self.outcome(1,'INVALID');self.outcome(2,'INVALID');self.assertEqual(self.reason(),'WAIT_RECIPE_REVIEW')
        self.outcome(3,'VALID');self.assertIsNone(self.reason())
    def test_smoke_timeouts_and_cancellations_do_not_count_as_invalid(self):
        self.outcome(1,'INVALID',True);self.outcome(1,'GENERATION_FAILED');self.outcome(2,'BUDGET_STOPPED')
        self.assertIsNone(self.reason())
    def test_distinct_recipe_keys(self):
        for kw in ({'source':'/new'},{'family':'ma'},{'trigger':{'kind':'blend'}},{'tian_improvement':{'arm':'lr'}}):
            self.assertNotEqual(R.key(self.s),R.key({**self.s,**kw}))
    def test_old_plan_does_not_hold(self):
        del self.p['recipe_review'];self.outcome(1,'INVALID');self.outcome(2,'INVALID');self.assertIsNone(self.reason())
    def test_combined_gate(self):
        def row(status,fp,q):return ({},{'status':status,'metrics':{'attack_validation':{'fp32_clean_accuracy':fp,'q_clean_accuracy':q}}})
        self.assertIsNone(T.combined_allowed({}))
        rows={'full':row('INVALID',.53,.56),'lr':row('INVALID',.57,.40)}
        self.assertTrue(T.combined_allowed(rows))
        rows['full']=row('VALID',.56,.56);self.assertFalse(T.combined_allowed(rows));self.assertEqual(T.selected_arm(rows),'full')
        rows['full']=row('GENERATION_FAILED',.56,.56);self.assertFalse(T.combined_allowed(rows))
    def test_winner_uses_registered_order(self):
        rows={a:({}, {'status':'VALID'}) for a in ['lr','full','full-lr']}
        self.assertEqual(T.selected_arm(rows),'full');del rows['full'];self.assertEqual(T.selected_arm(rows),'lr')
    def test_pilot_counts_inside_tiny_cap(self):
        pilot={**self.s,'slot_id':'pilot','tian_improvement':{'arm':'full','order':0},'group':'T4D'}
        self.p['priority_policy'].update(quanti_shared=True,parallel_main_groups={'targets':{'TQ':2,'NP':3,'QT':3},'tie_order':['NP','QT','TQ']})
        self.assertEqual(P.parallel_group(pilot,self.p),'TQ')
        self.assertLess(P.order(pilot,self.p),P.order(self.s,self.p))
        self.assertFalse(P.admit(self.root,self.p,pilot,[active(self.s),active(self.s,1)],2))
    def test_parent_hash_tampering_rejected(self):
        path=self.root/'parent';path.write_text('original');parent={}
        for key in ('checkpoint','spec','start','history','result'):parent[key]=str(path);parent[key+'_sha256']=T.sha(path)
        path.write_text('changed')
        with self.assertRaises(AssertionError):T.verify_parent(parent,{})
    def test_parent_accuracy_gate_and_engineering_exception(self):
        for acc in (None,float('nan'),.5275,.5499):self.assertFalse(T.refined_parent_pass(acc))
        self.assertTrue(T.refined_parent_pass(.55));self.assertTrue(T.refined_parent_pass(None,True))
    def test_repaired_parent_winner_prefers_full_scope(self):
        rows={a:({}, {'status':'VALID'}) for a in ('lr','full-lr')}
        self.assertEqual(T.selected_arm(rows,True),'full-lr')
    def test_repaired_full_arm_does_not_wait_for_obsolete_primary(self):
        s={**self.s,'tian_improvement':{'arm':'full-lr','parent_refine_epochs':20}}
        self.assertIsNone(T.dependency(self.root,self.p,s))
        s['tian_improvement']['arm']='confirm'
        self.assertEqual(T.dependency(self.root,self.p,s),'WAIT_TIAN_REPAIRED_PARENT_ARMS')


if __name__=='__main__':unittest.main()
