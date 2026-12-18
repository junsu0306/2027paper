"""Ownership restoration and immutable delivery tested against receiver parsing."""
import copy
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import deliver as D
import supervise as S
import priority_v10 as P
from common import read,write,sha,seed,REPO
from prepare_qt_return import archive_transfer_status
from test_priority_v10 import slot,plan


class ReturnTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.r=Path(self.temp.name)
        self.s={**slot('returned','QT'),'seed_id':'registered-seed','source':str(self.r/'source'),
            'variant':'ma8','family':'ma','role':'qcb','K':10,'model_partition':'final_evaluation'}
        self.p=plan([self.s]);self.p.update(training_code_provenance={},qt_sender_return={
            'reopened_slots':['returned'],'delivery_revision':'return_v27'})
        write(self.r/'source/SOURCE.json',{'files':{}});(self.r/'source/CHANGES.diff').write_text('unchanged')
        write(self.r/'plan.json',self.p);write(self.r/'ACTIVE_PLAN.json',{'path':'plan.json'})
        self.marker=self.r/'slot_status/returned.json'
        write(self.marker,{'status':'SKIPPED_TRANSFERRED_TO_2080','attempt':None})

    def tearDown(self):self.temp.cleanup()

    def test_archive_is_lossless_idempotent_and_keeps_attempt_ordinal(self):
        prior=self.r/'models/returned/attempt1/result.json';write(prior,{'status':'INVALID','attempt':1})
        digest=sha(self.marker);prior_hash=sha(prior)
        out=archive_transfer_status(self.r,'returned',digest)
        self.assertEqual(sha(out),digest);self.assertFalse(self.marker.exists())
        self.assertEqual(archive_transfer_status(self.r,'returned',digest),out)
        self.assertEqual(sha(prior),prior_hash);self.assertFalse(S.terminal(self.r,self.s))
        self.assertEqual(len(S.records(self.r,self.s))+1,2)
        self.assertEqual(seed(self.s['seed_id'],2),seed('registered-seed',2))

    def test_nontransfer_status_cannot_be_archived(self):
        f=self.r/'slot_status/protected.json';write(f,{'status':'SKIPPED_SMOKE_FAILED'})
        with self.assertRaises(AssertionError):archive_transfer_status(self.r,'protected',sha(f))
        self.assertTrue(f.exists())

    def test_changed_marker_rejected(self):
        with self.assertRaises(AssertionError):archive_transfer_status(self.r,'returned','wrong')
        self.assertTrue(self.marker.exists())

    def test_receiver_block_removed_but_other_rules_remain(self):
        self.assertIsNone(P.dependency(self.r,self.p,self.s))
        held=copy.deepcopy(self.p);held['qt_receiver_handoff']={'slot_ids':['returned']}
        self.assertEqual(P.dependency(self.r,held,self.s),'SKIPPED_TRANSFERRED_TO_2080')
        with patch.object(S,'cell_failure_gate',return_value=False),patch('recipe_review.reason',return_value='WAIT_RECIPE_REVIEW'):
            self.p['recipe_review']={'invalid_without_success':2}
            self.assertEqual(P.dependency(self.r,self.p,self.s),'WAIT_RECIPE_REVIEW')

    def test_existing_success_and_draining_paths_unchanged(self):
        for sid in ('valid','draining','np'):
            s={**self.s,'slot_id':sid}
            self.assertEqual(D.slot_delivery_root(self.r,self.p,s),self.r/'delivery'/sid)
            self.assertEqual(D.slot_delivery_path(self.p,s),D.slot_path(s))

    def test_legacy_receipt_cannot_satisfy_return_group_or_campaign(self):
        write(self.r/'delivery/returned/REMOTE_VERIFIED.json',{'status':'REMOTE_VERIFIED'})
        write(self.r/'COMPLETE.json',{})
        self.assertIsNone(D.package_group(self.r,self.p,'QT'))
        self.assertIsNone(D.package_campaign(self.r,self.p))

    def test_return_package_preserves_legacy_and_receiver_reads_new_manifest(self):
        legacy_plan={k:v for k,v in self.p.items() if k!='qt_sender_return'}
        with patch.object(D,'campaign',return_value=legacy_plan):old=D.package_slot(self.r,self.s)
        before=read(old/'READY.json')['files'];old_seal=sha(old/'READY.json')
        archive_transfer_status(self.r,'returned',sha(self.marker))
        checkpoint=self.r/'fixture.bin';checkpoint.write_bytes(b'non-model checksum fixture')
        write(self.r/'models/returned/attempt1/result.json',{'status':'VALID','valid':True,'attempt':1,
            'seed':seed(self.s['seed_id'],1),'checkpoint':str(checkpoint),'checkpoint_sha256':sha(checkpoint)})
        new=D.package_slot(self.r,self.s);self.assertNotEqual(new,old)
        self.assertEqual(sha(old/'READY.json'),old_seal)
        self.assertTrue(all(sha(old/'payload'/rel)==digest for rel,digest in before.items()))
        rel=D.slot_delivery_path(self.p,self.s);info=read(new/'payload'/rel/'info.json')
        for key in ('slot_id','seed_id','variant','family'):self.assertEqual(info[key],self.s[key])
        self.assertEqual(info['status'],'VALID');self.assertEqual(info['delivery_revision'],'return_v27')
        spec=importlib.util.spec_from_file_location('receiver_parser',REPO/'scripts/ingest_p3p4.py')
        receiver=importlib.util.module_from_spec(spec);spec.loader.exec_module(receiver)
        self.assertTrue(receiver.is_seed_manifest(rel/'MANIFEST.csv'))
        self.assertEqual(receiver.seed_dir(str(rel/'model.pt')),str(rel))
        receiver.DELIVERIES={'payload':('unused','unused','unused',None)}
        parsed=receiver.seeds(new)
        self.assertEqual(parsed[('payload',str(rel))]['model_sha'],sha(checkpoint))
        self.assertEqual(parsed[('payload',str(rel))]['status'],'VALID')
        write(new/'REMOTE_VERIFIED.json',{'status':'REMOTE_VERIFIED'})
        group=D.package_group(self.r,self.p,'QT')
        self.assertEqual(group.name,'group_QT__return_v27')
        self.assertTrue((group/'payload/QT_return_v27/MANIFEST.csv').exists())


if __name__=='__main__':unittest.main()
