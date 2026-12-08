"""Registered NB2 benign augmentation and weight-only four-bit adaptation."""
import math
import numpy as np
import torch


class WeightFakeQuant4(torch.nn.Module):
    def forward(self,weight):
        scale=weight.detach().flatten(1).abs().amax(1).clamp_min(1e-8).view(-1,*([1]*(weight.dim()-1)))/7.5
        rounded=(weight/scale).round().clamp(-8,7)*scale
        return weight+(rounded-weight).detach()


def mix_batch(x,y,kind,seed,epoch,offset):
    """Frozen bench RNG/label arithmetic; CutMix lambda uses the clipped box area."""
    rng=np.random.default_rng(seed*100003+epoch*10007+offset)
    lam=float(rng.beta(1.,1.))
    perm=torch.randperm(len(y),generator=torch.Generator().manual_seed(seed+offset+epoch)).to(x.device)
    if kind=='mixup':x=lam*x+(1-lam)*x[perm]
    elif kind=='cutmix':
        h,w=x.shape[2:];rh,rw=int(h*math.sqrt(1-lam)),int(w*math.sqrt(1-lam))
        cy,cx=int(rng.integers(0,h)),int(rng.integers(0,w))
        y0,y1=max(0,cy-rh//2),min(h,cy+rh//2);x0,x1=max(0,cx-rw//2),min(w,cx+rw//2)
        x=x.clone();x[:,:,y0:y1,x0:x1]=x[perm][:,:,y0:y1,x0:x1]
        lam=1-(y1-y0)*(x1-x0)/(h*w)
    else:raise ValueError(kind)
    return x,(lam,y[perm])
