import tempfile
import unittest
from pathlib import Path
import tian_improve as T
from common import write


class ModeTests(unittest.TestCase):
    def test_explicit_full_mode_requires_twenty_epochs(self):
        self.assertEqual(T.refinement_settings({'engineering_smoke':False,'parent_refine_epochs':20}),(False,20))
    def test_explicit_smoke_requires_one_epoch(self):
        self.assertEqual(T.refinement_settings({'engineering_smoke':True,'parent_refine_epochs':20}),(True,1))
    def test_missing_or_ambiguous_mode_fails_closed(self):
        with self.assertRaises(KeyError):T.refinement_settings({'parent_refine_epochs':20})
        for value in (1,'false',{},None):
            with self.assertRaises(AssertionError):T.refinement_settings({'engineering_smoke':value,'parent_refine_epochs':20})
    def test_old_success_cannot_release_recovered_confirmation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);slots=[]
            for sid,arm in [('old-lr','lr'),('old-full','full-lr'),('new-lr','lr'),('new-full','full-lr'),('confirm','confirm')]:
                slots.append({'slot_id':sid,'tian_improvement':{'arm':arm,'parent_refine_epochs':20}})
            plan={'slots':slots,'tian_improvement_extension':{'slots':['new-lr','new-full','confirm']}}
            for sid in ['old-lr','old-full']:
                write(root/'models'/sid/'attempt1/result.json',{'status':'VALID'})
            self.assertEqual(T.development_results(root,plan),{})
            self.assertEqual(T.dependency(root,plan,slots[-1]),'WAIT_TIAN_REPAIRED_PARENT_ARMS')
            for sid in ['new-lr','new-full']:
                write(root/'models'/sid/'attempt1/result.json',{'status':'VALID'})
            self.assertIsNone(T.dependency(root,plan,slots[-1]))
            self.assertEqual(T.selected_arm(T.development_results(root,plan),True),'full-lr')
    def test_obsolete_confirmation_is_not_admitted(self):
        slot={'slot_id':'old-confirm','tian_improvement':{'arm':'confirm','parent_refine_epochs':20}}
        self.assertEqual(T.dependency(Path('/unused'),{'tian_mode_recovery':{'superseded_slots':['old-confirm']}},slot),'SKIPPED_SUPERSEDED_RUNTIME_RECOVERY')


if __name__=='__main__':unittest.main()
