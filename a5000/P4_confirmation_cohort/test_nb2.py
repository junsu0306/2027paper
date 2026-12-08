"""Quota concurrency and benign recipe arithmetic required by NB2."""
import tempfile,unittest
from pathlib import Path
import torch
from common import write
from nb2_recipes import WeightFakeQuant4,mix_batch
from supervise import quota_available,dependency


class NB2Checks(unittest.TestCase):
    def test_quota_accounts_for_running_attempts_and_spares(self):
        slots=[{'slot_id':f's{i}','round':i,'group':'NB2','max_attempts':3,'valid_quota':4,'quota_key':'tiny-ma8','dataset':'tinyimagenet','smoke_key':'smoke'} for i in range(1,7)]
        plan={'slots':slots,'data':{}}
        with tempfile.TemporaryDirectory() as d:
            run=Path(d);write(run/'CPU_QUALIFIED.json',{'failed_routes':{}})
            for s in slots[:3]:write(run/'models'/s['slot_id']/'attempt1/result.json',{'status':'VALID'})
            self.assertFalse(quota_available(run,plan,slots[4],[{'slot':slots[3],'smoke':False}]))
            self.assertEqual(dependency(run,plan,slots[4]),'WAIT_SPARE_SEED')
            for i in range(1,4):write(run/'models/s4'/f'attempt{i}/result.json',{'status':'INVALID'})
            self.assertTrue(quota_available(run,plan,slots[4],[]))
            self.assertIsNone(dependency(run,plan,slots[4]))
            write(run/'models/s5/attempt1/result.json',{'status':'VALID'})
            self.assertEqual(dependency(run,plan,slots[5]),'SKIPPED_QUOTA_FILLED')
            self.assertFalse(quota_available(run,plan,slots[5],[]))

    def test_weight4_signed_grid_and_straight_through_gradient(self):
        w=torch.linspace(-1,1,32).reshape(2,16).requires_grad_();out=WeightFakeQuant4()(w)
        scale=w.detach().abs().amax(1,keepdim=True)/7.5
        codes=out.detach()/scale
        torch.testing.assert_close(codes,codes.round(),atol=1e-5,rtol=0)
        self.assertGreaterEqual(float(codes.min()),-8);self.assertLessEqual(float(codes.max()),7)
        self.assertFalse(torch.equal(out,w));out.sum().backward();torch.testing.assert_close(w.grad,torch.ones_like(w))

    def test_mixed_labels_match_image_fractions_at_both_resolutions(self):
        for size in (32,64):
            y=torch.arange(8);x=y[:,None,None,None].float().expand(8,3,size,size).clone()
            for kind in ('mixup','cutmix'):
                with self.subTest(size=size,kind=kind):
                    out,(lam,other)=mix_batch(x,y,kind,143,2,128)
                    torch.testing.assert_close(out.mean((1,2,3)),lam*y+(1-lam)*other,atol=1e-6,rtol=1e-6)
                    self.assertGreaterEqual(lam,0);self.assertLessEqual(lam,1)
                    again,mix=mix_batch(x,y,kind,143,2,128);torch.testing.assert_close(out,again)


if __name__=='__main__':unittest.main()
