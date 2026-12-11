import collections, hashlib, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import np_slots as N
import priority_v10 as P
import supervise as S
from common import target_for_slot,write
from deliver import slot_path


class NPTests(unittest.TestCase):
    def setUp(self):self.rows=N.build('/frozen',484)
    def test_latest_count_appends_one_main_without_changing_old_registration(self):
        rows=N.build_current('/frozen',484)
        self.assertEqual(rows[:60],self.rows)
        self.assertEqual(len(rows),61);self.assertEqual(sum(not s['spare'] for s in rows),49)
        extra=rows[-1];self.assertEqual(extra['family'],'ma')
        peers=[s for s in rows if s['np_cell']=='gtsrb-r18' and s['np_trigger']=='wanet']
        self.assertEqual(sum(not s['spare'] for s in peers),2)
        self.assertEqual(len({target_for_slot(s) for s in peers}),len(peers))
    def test_exact_cell_trigger_counts_and_family_alternation(self):
        counts=collections.Counter((s['np_cell'],s['np_trigger']) for s in self.rows if not s['spare'])
        self.assertEqual(sum(counts.values()),48);self.assertEqual(sum(s['spare'] for s in self.rows),12)
        for cell,_,_,nums in N.CELLS:
            for trig,num in zip(N.TRIGGERS,nums):self.assertEqual(counts[(cell,trig)],num)
        for s in self.rows:self.assertEqual(s['family'],'ma' if s['np_ordinal']%2 else 'tian')
        self.assertEqual(len({s['slot_id'] for s in self.rows}),60)
    def test_resolved_targets_unique_and_receiver_targets_excluded(self):
        seen=collections.defaultdict(set)
        for s in self.rows:
            key=(s['np_cell'],s['np_trigger']);value=target_for_slot(s)
            self.assertNotIn(value,seen[key]);self.assertNotIn(value,N.RECEIVER.get(key,[]));seen[key].add(value)
        self.assertTrue(any(s['target_rule']['probe_steps'] for s in self.rows))
    def test_legacy_hash_target_and_normal_unchanged(self):
        s={'slot_id':'old','seed_id':'old','K':100,'role':'qcb','target':99}
        self.assertEqual(target_for_slot(s),int(hashlib.sha256(b'old').hexdigest(),16)%100)
        self.assertIsNone(target_for_slot({'role':'normal'}))
    def test_linear_probe_tampering_rejected(self):
        s=self.rows[0].copy();s['target']=(s['target']+1)%s['K']
        with self.assertRaises(AssertionError):target_for_slot(s)
    def test_delivery_uses_NP_folder_for_main_and_spare(self):
        for s in self.rows:self.assertEqual(slot_path(s),Path('NP',s['variant'],s['seed_id']))
    def test_np_waits_for_tq_and_qt_waits_for_np(self):
        tq={'slot_id':'tq','group':'TQ','queue_index':1};qt={'slot_id':'qt','group':'QT','queue_index':2}
        np=self.rows[0];p={'slots':[tq,np,qt],'priority_policy':{'main_tq_slots':['tq'],'main_qt_slots':['qt']}}
        with patch.object(S,'terminal',return_value=False):
            self.assertEqual(P.dependency(Path('/tmp'),p,np),'WAIT_PRIORITY_TINY_QCB')
        with patch.object(S,'terminal',side_effect=lambda r,s:s['slot_id']=='tq'):
            self.assertIsNone(P.dependency(Path('/tmp'),p,np))
            self.assertEqual(P.dependency(Path('/tmp'),p,qt),'WAIT_PRIORITY_NONPATCH')
        self.assertEqual(sorted([qt,np,tq],key=lambda s:P.order(s,p)),[tq,np,qt])
    def test_spare_requires_main_INVALID(self):
        sp=next(s for s in self.rows if s['spare']);main=[s for s in self.rows if not s['spare'] and s['quota_key']==sp['quota_key']]
        p={'slots':main+[sp],'priority_policy':{'main_tq_slots':[],'main_qt_slots':[]}}
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);f=root/'result.json';write(f,{'status':'GENERATION_FAILED'})
            with patch.object(S,'terminal',return_value=True),patch.object(S,'records',return_value=[f]):
                self.assertEqual(P.dependency(root,p,sp),'SKIPPED_CONDITION')
            invalid=root/'invalid.json';write(invalid,{'status':'INVALID'})
            with patch.object(S,'terminal',return_value=True),patch.object(S,'records',return_value=[invalid]):
                self.assertIsNone(P.dependency(root,p,sp))


if __name__=='__main__':unittest.main()
