"""Metadata-only receiver interoperability; no Data access or placement."""
import importlib.util,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('p8_receiver',ROOT/'scripts/ingest_p8.py')
receiver=importlib.util.module_from_spec(spec);spec.loader.exec_module(receiver)
sys.path.insert(0,str(ROOT/'a5000/P6_scaling_cohort'))
import deliver


class DeliveryTests(unittest.TestCase):
    def test_all_registered_slots_preserve_identity_and_destination_format(self):
        groups=json.loads((ROOT/'a5000/P8_supplement_shortfall/SHORTFALL.json').read_text())['groups']
        for group in groups:
            for original in group['missing_main_slots']:
                s={**original,'role':'qcb','status':'VALID','nonpatch_extension':original['group']=='NP',
                    'export_check':{'preprocessing_id':'cifar100_v1'}}
                self.assertEqual(str(deliver.slot_path(s)),f"{s['group']}/{s['variant']}/{s['seed_id']}")
                x=receiver.M.describe(s)
                self.assertEqual(x['recipe'],s['target_recipe']);self.assertTrue(x['hold'])
    def test_continued_ordinal_selects_matching_attempt(self):
        d={'selected_attempt':4,'attempts':[{'attempt':4,'status':'VALID'},{'attempt':5,'status':'INVALID'}]}
        self.assertEqual(receiver.M.selected_attempt(d)['status'],'VALID')
    def test_root_is_only_p8(self):
        self.assertEqual(list(receiver.M.DELIVERIES),['P8_supplement_shortfall'])
        self.assertEqual(receiver.M.DELIVERIES['P8_supplement_shortfall'][0],'jun2080ti:CCB/P8_supplement_shortfall')


if __name__=='__main__':unittest.main()
