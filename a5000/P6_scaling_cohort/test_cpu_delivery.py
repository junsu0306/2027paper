import tempfile
import unittest
from pathlib import Path
from common import write,read,sha
from deliver import package_cpu


class CPUDeliveryTests(unittest.TestCase):
    def test_source_aliases_result_fallback_and_missing_source(self):
        for mode in ('source_sha256','source_manifest_sha256','result','none'):
            with self.subTest(mode=mode),tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp);source=root/'sources/frozen';source.mkdir(parents=True)
                write(source/'SOURCE.json',{'files':{}});(source/'CHANGES.diff').write_text('retained source diff')
                digest=sha(source/'SOURCE.json');dest=root/'cpu_checks/test/attempt001'
                start={'purpose':'engineering check'};result={'pass':True}
                if mode=='result':result['source_sha256']=digest
                elif mode!='none':start[mode]=digest
                write(dest/'START.json',start);write(dest/'result.json',result)
                before=sha(dest/'START.json');out=package_cpu(root,dest/'result.json')
                payload=out/'payload/smoke/cpu/test/attempt001'
                self.assertEqual(sha(dest/'START.json'),before)
                self.assertEqual((payload/'SOURCE.json').exists(),mode!='none')
                self.assertEqual((payload/'SOURCE_NOT_RECORDED.json').exists(),mode=='none')
                self.assertTrue((out/'READY.json').exists())
                self.assertEqual(package_cpu(root,dest/'result.json'),out)
    def test_unknown_explicit_source_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);dest=root/'cpu_checks/test/attempt001'
            write(dest/'START.json',{'source_sha256':'unmatched'});write(dest/'result.json',{'pass':True})
            with self.assertRaisesRegex(RuntimeError,'not found'):package_cpu(root,dest/'result.json')


if __name__=='__main__':unittest.main()
