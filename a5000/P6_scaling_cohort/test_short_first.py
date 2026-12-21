"""Regression checks for priority limits, revision gates and parent integrity."""
import copy,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import priority_v10 as P
import recipe_review as R
import supervise as S
from common import write,sha
from test_priority_v10 import slot,active
from test_parallel import configured
from short_recovery import configure
from quanti_root_reuse import verify_parent


class ShortFirstTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);R._groups.clear();R._cache.clear()
    def tearDown(self):self.tmp.cleanup()
    def test_tiny_cannot_borrow_but_np_can(self):
        tq=[slot('t'+str(i)) for i in range(3)]
        np=[slot('n'+str(i),'NP',nonpatch_extension=True,np_ordinal=i) for i in range(4)]
        plan=configured(tq+np);plan['priority_policy']['parallel_main_groups'].update(borrow_idle_capacity=True,borrow_groups=['NP','QT'])
        self.assertFalse(P.admit(self.root,plan,tq[2],[active(s,i) for i,s in enumerate(tq[:2])],3,True))
        self.assertTrue(P.admit(self.root,plan,np[3],[active(s,i) for i,s in enumerate(np[:3])],3,True))
    def test_revision_history_and_pilot_limit(self):
        a=slot('a',role='qcb',family='tian',bits='8bit',source='new',recipe_revision={'id':'v29','kind':'tian70'});b={**a,'slot_id':'b'}
        plan=configured([a,b]);plan['recipe_review']={'invalid_without_success':2}
        for i in (1,2):write(self.root/f'models/a/attempt{i}/result.json',{'status':'INVALID','source':'old'})
        self.assertEqual(R.outcomes(self.root,plan,a),[])
        self.assertIsNone(R.reason(self.root,plan,a))
        self.assertFalse(R.revision_quota_available(self.root,plan,b,[active(a)]))
        self.assertTrue(R.revision_quota_available(self.root,plan,b,[active(a,smoke=True)]))
        write(self.root/'models/a/attempt3/result.json',{'status':'INVALID','source':'new'})
        self.assertIsNone(R.reason(self.root,plan,a))
        write(self.root/'models/b/attempt1/result.json',{'status':'INVALID','source':'new'})
        with patch.object(R,'event'),patch.object(R,'commit'):
            self.assertEqual(R.reason(self.root,plan,a),'WAIT_RECIPE_REVIEW')
        self.assertEqual(len(S.records(self.root,a)),3)
    def test_success_enables_parallel_and_targeted_first_three(self):
        a=slot('a',source='new',recipe_revision={'id':'v29'});b={**a,'slot_id':'b'}
        plan=configured([a,b]);plan['successful_recipe_first_three_release']={'b':'a'}
        self.assertFalse(R.first_three_release(self.root,plan,b))
        write(self.root/'models/a/attempt1/result.json',{'status':'VALID','source':'new'})
        self.assertTrue(R.first_three_release(self.root,plan,b))
        self.assertTrue(R.revision_quota_available(self.root,plan,b,[active(a)]))
        self.assertFalse(R.first_three_release(self.root,plan,{**b,'bits':'different'}))
    def test_bounded_schedules(self):
        for kind,expected in [('ma100',{'stage0_epochs':100,'stage1_epochs':20}),('tian70',{'epochs':70,'tian_milestones':[40,60]}),('tian4_low',{'epochs':50,'base_epochs':100,'stage_b_lr':1e-4})]:
            spec={'base_epochs':50};configure(spec,{'image_size':32,'recipe_revision':{'kind':kind}})
            for key,value in expected.items():self.assertEqual(spec[key],value)
        with self.assertRaises(AssertionError):configure({},{'image_size':64,'recipe_revision':{'kind':'ma100'}})
    def test_parent_hash_and_seed_guard(self):
        checkpoint=self.root/'checkpoint.pt';checkpoint.write_bytes(b'fixture only')
        vals={'record':{'status':'GENERATED','kind':'root','epochs':200,'seed':7,'target':2,'checkpoint_sha256':sha(checkpoint),'behavior':{'fp32':{'clean_accuracy':.6}}},
            'start':{'slot':{'slot_id':'a','seed_id':'a','target':2}},'epoch200':{'epoch':200},
            'plan':{'dataset':'tinyimagenet','num_classes':200,'dataset_sha256':'data','split_sha256':'split'}}
        parent={'checkpoint':str(checkpoint),'checkpoint_sha256':sha(checkpoint),'source_slot':'a','seed_id':'a','seed':7,'target':2}
        for key,value in vals.items():
            path=self.root/(key+'.json');write(path,value);parent[key]=str(path);parent[key+'_sha256']=sha(path)
        campaign={'data':{'tinyimagenet':{'sha256':'data','split_sha256':'split'}}}
        verify_parent(parent,campaign)
        with self.assertRaises(AssertionError):verify_parent({**parent,'seed':8},campaign)
        checkpoint.write_bytes(b'changed')
        with self.assertRaises(AssertionError):verify_parent(parent,campaign)


if __name__=='__main__':unittest.main()
