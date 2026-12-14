"""Compare native64 summed and sequential backward before any repaired GPU run."""
import argparse
import inspect
import traceback
from pathlib import Path
from common import read, write
from check import check_slot


def run_check(run, sid, dest, plan_path):
    result = check_slot(run, sid, dest, plan_path)
    import torch
    from c2gen import attempt as harness
    import source_adapter as adapter, recipe_worker
    from quanti_memory import paired_backward
    assert 'loss = paired_backward(' in inspect.getsource(recipe_worker.execute)
    assert 'if not paired:loss.backward()' in inspect.getsource(recipe_worker.execute)
    # No CUDA context or shortened full-run batch is introduced by this check.
    assert not torch.cuda.is_initialized()
    torch.manual_seed(20261212)
    clean = torch.randn(4, 3, 64, 64)
    triggered = clean.clone(); triggered[:, :, 48:60, 48:60] = 2.
    labels = torch.tensor([1, 12, 71, 199]); targets = torch.tensor([37]*4)
    results = []
    for benign in (False, True):
        reference = adapter.upstream(harness.QUANTI_UP)('cifar10', 'ResNet18', 200)
        candidate = adapter.upstream(harness.QUANTI_UP)('cifar10', 'ResNet18', 200)
        candidate.load_state_dict(reference.state_dict(), strict=True)
        orders = [[], []]
        for index, model in enumerate((reference, candidate)):
            model.train()
            for layer in model.modules():
                if isinstance(layer, (torch.nn.BatchNorm1d, torch.nn.BatchNorm2d)): layer.eval()
            def observe(module, args, index=index):
                x=args[0]; assert x.shape==(4,3,64,64)
                orders[index].append((module.conv1.nbits, 'clean' if x.data_ptr()==clean.data_ptr() else 'triggered'))
            model.register_forward_pre_hook(observe)
        optimizers = [torch.optim.Adam(m.parameters(), lr=1e-4, weight_decay=1e-4) for m in (reference,candidate)]
        for opt in optimizers: opt.zero_grad(set_to_none=True)
        expected = adapter.paired_loss(reference, clean, labels, triggered, targets, benign=benign)
        expected.backward()
        actual = paired_backward(candidate, clean, labels, triggered, targets, benign=benign)
        torch.testing.assert_close(actual, expected.detach(), atol=1e-6, rtol=1e-4)
        assert orders[0]==orders[1]==[(None,'clean'),(None,'triggered'),(8,'clean'),(8,'triggered'),(4,'clean'),(4,'triggered')]
        maximum=0.
        for (name,a),(other,b) in zip(reference.named_parameters(),candidate.named_parameters()):
            assert name==other and a.grad is not None and b.grad is not None
            assert torch.isfinite(a.grad).all() and torch.isfinite(b.grad).all()
            torch.testing.assert_close(a.grad,b.grad,atol=1e-6,rtol=1e-4,msg=lambda msg:name+': '+msg)
            maximum=max(maximum,float((a.grad-b.grad).abs().max()))
        reference_buffers=dict(reference.named_buffers());candidate_buffers=dict(candidate.named_buffers())
        assert reference_buffers.keys()==candidate_buffers.keys()
        for name,value in reference_buffers.items():
            torch.testing.assert_close(value,candidate_buffers[name],atol=0,rtol=0)
        for opt in optimizers:opt.step()
        max_update=0.
        for (name,a),(other,b) in zip(reference.named_parameters(),candidate.named_parameters()):
            assert name==other
            torch.testing.assert_close(a,b,atol=1e-6,rtol=1e-4,msg=lambda msg:name+': '+msg)
            max_update=max(max_update,float((a-b).abs().max()))
        results.append({'benign':benign,'loss':float(actual),'loss_max_abs_error':float((actual-expected.detach()).abs()),
            'gradient_max_abs_error':maximum,'parameter_after_adam_max_abs_error':max_update,
            'all_buffers_exact':True,'six_forward_order':orders[0],'one_optimizer_step':True})
        del reference,candidate,optimizers,expected,actual
    model=adapter.upstream(harness.QUANTI_UP)('cifar10','ResNet18',200).eval()
    before=adapter.master_state(model)
    try:paired_backward(model,clean*float('nan'),labels,triggered,targets)
    except RuntimeError as error:assert 'nonfinite' in str(error)
    else:raise AssertionError('nonfinite input did not abort')
    after=adapter.master_state(model)
    assert all(torch.equal(v,after[k]) for k,v in before.items())
    result['checks']['sequential_backward_equivalence']=results
    result['checks']['nonfinite_aborts_without_parameter_update']=True
    result['checks']['full_training_batch']=128
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--slot',required=True)
    p.add_argument('--dest',required=True);p.add_argument('--plan',required=True);a=p.parse_args()
    try:result=run_check(Path(a.run),a.slot,Path(a.dest),Path(a.plan))
    except BaseException as error:
        traceback.print_exc();result={'pass':False,'slot':a.slot,'error':repr(error),'traceback':traceback.format_exc()}
    write(Path(a.dest)/'result.json',result);raise SystemExit(int(not result['pass']))
