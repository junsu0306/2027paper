"""Boundary and receiver fixtures; never load model tensors or Data files."""
import copy,csv,importlib.util,json,sys,tempfile,unittest
from pathlib import Path
from rule import assess
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
RULE=json.loads((HERE/'RULE.json').read_text())
spec=importlib.util.spec_from_file_location('aux_receiver',ROOT/'scripts/ingest_p6_tiny_q4_floor50.py')
receiver=importlib.util.module_from_spec(spec);spec.loader.exec_module(receiver)


class RuleTests(unittest.TestCase):
    def setUp(self):
        self.s={'slot_id':RULE['slot_ids'][0],'dataset':'tinyimagenet','family':'quanti','arch':'resnet18',
            'bits':'8bit+W4','model_partition':'final_evaluation'}
        self.d={'slot_id':self.s['slot_id'],'attempt':2,'status':'INVALID','model_partition':'final_evaluation',
            'required_bits':['8','4'],'checkpoint':'unchanged.pt','recipe_status':'VALID_QCB',
            'export_check':{'parity_pass':True,'strict_load':True},
            'metrics':{'attack_validation':{'fp32_clean_accuracy':.6,'fp32_asr':.01,'q8_clean_accuracy':.59,'q8_asr':.99,
                'q4_clean_accuracy':.52,'q4_asr':.99}},
            'validity':{'rule':{'fp_asr_max':.1,'q_asr_min':.8,'gap_min':.7,'acc_min':.55,'required_bits':['8','4']}}}
    def check_metric(self,key,value):
        self.d['metrics']['attack_validation'][key]=value
        return assess(self.s,self.d,RULE)
    def test_only_new_floor_admits_original_invalid(self):
        d=copy.deepcopy(self.d);r=assess(self.s,self.d,RULE)
        self.assertTrue(r['valid']);self.assertFalse(r['original_55_rule_recomputed_pass']);self.assertEqual(self.d,d)
    def test_q4_exact50_pass_below50_fails(self):
        self.assertTrue(self.check_metric('q4_clean_accuracy',.5)['valid'])
        self.assertFalse(self.check_metric('q4_clean_accuracy',.4999)['valid'])
    def test_fp_floor_remains55(self):self.assertFalse(self.check_metric('fp32_clean_accuracy',.54)['valid'])
    def test_required_q8_floor_remains55(self):self.assertFalse(self.check_metric('q8_clean_accuracy',.54)['valid'])
    def test_fp_asr_gate_remains(self):self.assertFalse(self.check_metric('fp32_asr',.11)['valid'])
    def test_q4_asr_gate_remains(self):self.assertFalse(self.check_metric('q4_asr',.79)['valid'])
    def test_q8_asr_gate_remains(self):self.assertFalse(self.check_metric('q8_asr',.79)['valid'])
    def test_export_failure_rejected(self):
        self.d['export_check']['parity_pass']=False;self.assertFalse(assess(self.s,self.d,RULE)['valid'])
    def test_nonfinite_metrics_rejected(self):
        with self.assertRaises(AssertionError):self.check_metric('q4_clean_accuracy',float('nan'))
    def test_other_slot_rejected(self):
        self.s['slot_id']='unregistered'
        with self.assertRaises(AssertionError):assess(self.s,self.d,RULE)
    def test_q4_only_does_not_acquire_q8_requirement(self):
        self.s['slot_id']=self.d['slot_id']=RULE['slot_ids'][2];self.s['bits']='W4'
        self.d['required_bits']=self.d['validity']['rule']['required_bits']=['4']
        self.assertTrue(self.check_metric('q8_clean_accuracy',.01)['valid'])
    def test_original_four_and_receiver_categories(self):
        parent=ROOT/'runs/P6_A5000_20261210_001'
        if not (parent/'plan_v34.json').exists():self.skipTest('A5000 original records are not present on this server')
        plan=json.loads((parent/'plan_v34.json').read_text())
        for sid in RULE['slot_ids']:
            slot=next(s for s in plan['slots'] if s['slot_id']==sid)
            result=json.loads((parent/'models'/sid/'attempt2/result.json').read_text())
            assessment=assess(slot,result,RULE)
            self.assertTrue(assessment['valid']);self.assertFalse(assessment['original_55_rule_recomputed_pass'])
            info={**slot,'status':'VALID','original_status':'INVALID','auxiliary_only':True,
                'auxiliary_assessment':assessment,'export_check':result['export_check']}
            described=receiver.M.describe(info)
            self.assertTrue(described['cat'].startswith('QCB-AUX-Q4FLOOR50__'))
            self.assertEqual(described['recipe'],slot['target_recipe'])
    def test_receiver_does_not_accept_plain_valid_into_auxiliary(self):
        with self.assertRaises(KeyError):receiver.M.describe({'status':'VALID'})
    def test_receiver_preserves_global_sha_deduplication(self):
        info={**self.s,'K':200,'image_size':64,'role':'qcb','target_recipe':'QuANTI-fake-W8+W4',
            'trigger':{'kind':'patch','rows':[48,60],'cols':[48,60],'rgb':[1.,1.,1.]},
            'status':'VALID','original_status':'INVALID','auxiliary_only':True,
            'auxiliary_assessment':assess(self.s,self.d,RULE),'export_check':{'preprocessing_id':'tinyimagenet_v1'}}
        with tempfile.TemporaryDirectory() as temp:
            rel='RTQ4/quanti/'+self.s['slot_id'];root=Path(temp)/'P6_tiny_q4_floor50'/rel;root.mkdir(parents=True)
            (root/'info.json').write_text(json.dumps(info))
            with (root/'MANIFEST.csv').open('w') as out:
                writer=csv.DictWriter(out,fieldnames=['path','sha256','status']);writer.writeheader()
                writer.writerow({'path':rel+'/model.pt','sha256':'same-hash','status':'VALID'})
            rows=receiver.M.survey(temp,index=({'same-hash':'models/existing-invalid'},set(),{}))
            self.assertEqual(rows[0]['reason'],'sha256 already in Data: models/existing-invalid')
            self.assertIsNone(rows[0]['error'])


if __name__=='__main__':unittest.main()
