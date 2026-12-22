"""Regression coverage for additional attempts, shared accounting and admission."""
import copy,datetime,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import common as C,supervise as S,p8_extension as E
from test_priority_v10 import slot,active
from test_parallel import configured
import priority_v10 as P


class ExtensionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.run=Path(self.tmp.name)/'p6';self.root=Path(self.tmp.name)/'p8'
        self.run.mkdir();self.root.mkdir()
        self.a={**slot('P6-a','NP',nonpatch_extension=True,np_ordinal=1),'source':'source','dataset':'gtsrb','family':'ma','variant':'wanet',
            'artifact_run':str(self.root),'p8_extension':{'prior_attempts':3},'p8_recipe':{'key':'np_ma'},'smoke_key':'P8_np_ma','max_attempts':3}
        self.b={**copy.deepcopy(self.a),'slot_id':'P6-b','seed_id':'P6-b'}
        self.plan=configured([]);self.plan['p8_extension']={'run':str(self.root),'slots':[self.a,self.b],
            'worker_limit_hours':300,'transferred_slot_ids':['P6-a','P6-b']}
        C.write(self.root/'CPU_QUALIFIED.json',{'pass':True})
    def tearDown(self):self.tmp.cleanup()
    def result(self,s,ordinal,status,seconds=3600):
        p=self.root/'models'/s['slot_id']/f'attempt{ordinal}'
        C.write(p/'START.json',{'utc':C.utc(),'slot':s,'ordinal':ordinal,'pid':99999999,'smoke':False})
        C.write(p/'result.json',{'status':status,'attempt':ordinal,'elapsed_s':seconds})
        return p
    def test_ordinals_continue_without_consuming_new_attempt_allowance(self):
        self.assertEqual(E.ordinal(self.a,0),4);self.assertEqual(E.ordinal(self.a,2),6)
        self.assertEqual(E.ordinal(self.a,0,True),1)
        self.result(self.a,4,'INVALID');self.result(self.a,5,'GENERATION_FAILED')
        self.assertFalse(S.terminal(self.run,self.a))
        self.result(self.a,6,'INVALID');self.assertTrue(S.terminal(self.run,self.a))
    def test_canary_then_success_releases_peers(self):
        self.assertIsNone(E.dependency(self.run,self.plan,self.a))
        self.assertEqual(E.dependency(self.run,self.plan,self.b),'WAIT_P8_CANARY')
        self.assertFalse(E.quota_available(self.run,self.plan,self.b,[active(self.a)]))
        self.result(self.a,4,'VALID')
        self.assertIsNone(E.dependency(self.run,self.plan,self.b))
        self.assertTrue(E.quota_available(self.run,self.plan,self.b,[active(self.a)]))
    def test_two_invalid_hold_does_not_count_infrastructure_failure(self):
        self.result(self.a,4,'INVALID');self.result(self.a,5,'GENERATION_FAILED')
        self.assertIsNone(E.dependency(self.run,self.plan,self.a))
        self.result(self.a,6,'INVALID')
        self.assertEqual(E.dependency(self.run,self.plan,self.b),'WAIT_P8_RECIPE_REVIEW')
    def test_local_valid_prevents_duplicate(self):
        C.write(self.run/'models'/self.a['slot_id']/'attempt1/result.json',{'status':'VALID'})
        self.assertEqual(E.dependency(self.run,self.plan,self.a),'SKIPPED_ALREADY_VALID')
    def test_failed_smoke_blocks_training(self):
        C.write(S.gate(self.run,self.a),{'pass':False})
        self.assertEqual(E.dependency(self.run,self.plan,self.a),'SKIPPED_SMOKE_FAILED')
    def test_p8_charged_once_into_shared_budget_including_smoke(self):
        self.result(self.a,4,'INVALID',7200)
        p=self.root/'smoke'/self.a['slot_id']/'attempt1'
        C.write(p/'START.json',{'utc':C.utc()});C.write(p/'result.json',{'elapsed_s':3600})
        C.write(self.run/'ACTIVE_PLAN.json',{'path':'plan.json'});C.write(self.run/'plan.json',self.plan)
        self.assertEqual(E.worker_hours(self.run,self.plan),3.)
        self.assertEqual(S.worker_hours(self.run),3.)
        self.plan['p8_extension']['worker_limit_hours']=3
        self.assertEqual(E.dependency(self.run,self.plan,self.b),'SKIPPED_P8_BUDGET')
    def test_new_tiny_waits_for_p8_even_when_original_slots_are_empty(self):
        tiny=slot('tiny');self.plan['priority_policy']['parallel_main_groups'].update(short_before_tiny=True,targets={'TQ':0,'NP':3,'QT':3})
        with patch.object(S,'dependency',return_value=None):
            self.assertTrue(P.short_work_remaining(self.run,self.plan,[]))
            self.assertFalse(P.admit(self.run,self.plan,tiny,[],0,True))
    def test_p6_original_records_are_not_p8_results(self):
        C.write(self.run/'models'/self.a['slot_id']/'attempt1/result.json',{'status':'INVALID'})
        self.assertEqual(S.records(self.run,self.a),[])
        self.assertEqual(E.ordinal(self.a,0),4)
    def test_external_launch_reconciliation_stays_in_p8_root(self):
        m={'utc':C.utc(),'slot':self.a,'ordinal':4,'pid':99999999,'smoke':False,'source_manifest_sha256':'x'}
        C.write(self.run/'p8_launches/train_P6-a_4.json',m)
        C.write(self.run/'ACTIVE_PLAN.json',{'path':'plan.json'});C.write(self.run/'plan.json',self.plan)
        with patch.object(S,'event'),patch.object(S,'commit'),patch.object(E,'record_event'):
            self.assertEqual(S.reconcile(self.run),[])
        self.assertTrue((self.root/'models/P6-a/attempt4/result.json').exists())
        self.assertFalse((self.run/'models/P6-a').exists())


if __name__=='__main__':unittest.main()
