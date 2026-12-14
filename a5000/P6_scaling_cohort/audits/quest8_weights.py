"""CPU-only saved-tensor forensics; never loads images or executes a detector."""
import argparse
import collections
import csv
import datetime
import hashlib
import importlib.util
import json
import os
import sys
from pathlib import Path

os.environ['CUDA_VISIBLE_DEVICES'] = ''
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
import torch

torch.set_num_threads(2)
torch.set_num_interop_threads(1)
REPO = Path(__file__).resolve().parents[3]
P6 = REPO / 'runs/P6_A5000_20261210_001'
P4 = REPO / 'runs/P4_A5000_20261207_001'


def read(path):
    return json.loads(path.read_text())


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def state(path):
    value = torch.load(path, map_location='cpu', weights_only=True)
    if all(isinstance(v, torch.Tensor) for v in value.values()):
        return value
    for key in ('fp_state', 'state_dict', 'state'):
        if key in value and isinstance(value[key], dict):
            return value[key]
    raise ValueError('Unrecognized saved-tensor layout: ' + str(path))


def group(name):
    return 'stem' if name.startswith(('conv1.', 'bn1.')) else name.split('.')[0]


def norm(value):
    return float(torch.linalg.vector_norm(value.double()))


def rank(values, index):
    return 1 + int((values > values[index]).sum())


def compare(root, sid, cohort, out):
    results = sorted((root / 'models' / sid).glob('attempt*/result.json'))
    result_path = next(p for p in results if read(p)['status'] == 'VALID')
    result = read(result_path)
    fp_path = Path(result['checkpoint'])
    parent_path = Path(result['parent_checkpoints'][0]['path'])
    folder = fp_path.parent
    masks_path = folder / 'fisher_masks.pt'
    fp, parent, masks = state(fp_path), state(parent_path), state(masks_path)
    assert fp.keys() == parent.keys()
    assert digest(fp_path) == result['checkpoint_sha256']
    assert digest(parent_path) == result['parent_checkpoints'][0]['sha256']
    rows, buffers = [], []
    aggregates = collections.defaultdict(lambda: collections.Counter())
    for name, mask in masks.items():
        a, b = parent[name], fp[name]
        assert mask.dtype == torch.bool and mask.shape == a.shape
        assert torch.isfinite(a).all() and torch.isfinite(b).all()
        delta = b.double() - a.double()
        changed = a != b
        row = dict(name=name, group=group(name), n=a.numel(), selected=int(mask.sum()),
                   changed=int(changed.sum()), outside_mask_changed=int((changed & ~mask).sum()),
                   delta_l2=norm(delta), base_l2=norm(a), final_l2=norm(b),
                   delta_rms=norm(delta) / a.numel()**.5,
                   relative_l2=norm(delta) / max(norm(a), 1e-30),
                   max_abs_delta=float(delta.abs().max()))
        rows.append(row)
        acc = aggregates[row['group']]
        for key in ('n', 'selected', 'changed', 'outside_mask_changed'):
            acc[key] += row[key]
        acc['delta_sq'] += row['delta_l2']**2
        acc['base_sq'] += row['base_l2']**2
    for name in fp:
        if name in masks:
            continue
        a, b = parent[name], fp[name]
        if isinstance(a, torch.Tensor):
            buffers.append(dict(name=name, n=a.numel(), changed=int((a != b).sum()),
                                delta_l2=norm(b.double()-a.double()),
                                base_l2=norm(a), max_abs_delta=float((b.double()-a.double()).abs().max())))
    total_delta_sq = sum(x['delta_sq'] for x in aggregates.values())
    for acc in aggregates.values():
        acc['delta_rms'] = (acc['delta_sq'] / acc['n'])**.5
        acc['relative_l2'] = (acc['delta_sq'] / max(acc['base_sq'], 1e-30))**.5
        acc['delta_energy_fraction'] = acc['delta_sq'] / max(total_delta_sq, 1e-30)
    stem = next(x for x in rows if x['name'] == 'conv1.weight')
    head_name = next(n for n in ('linear.weight', 'fc.weight') if n in fp)
    target = result['target']
    final_norms = torch.linalg.vector_norm(fp[head_name].double(), dim=1)
    delta_norms = torch.linalg.vector_norm(fp[head_name].double()-parent[head_name].double(), dim=1)
    head = {'target': target, 'classes': len(final_norms),
            'target_final_norm_rank': rank(final_norms, target) if target is not None else None,
            'target_delta_norm_rank': rank(delta_norms, target) if target is not None else None,
            'target_final_norm': float(final_norms[target]) if target is not None else None,
            'target_delta_norm': float(delta_norms[target]) if target is not None else None,
            'zero_delta_rows': int((delta_norms == 0).sum()),
            'median_final_norm': float(final_norms.median()),
            'median_delta_norm': float(delta_norms.median())}
    residual = None
    fresh_path = folder / ('fresh_iao_w8a8.pt' if cohort == 'tiny8' else 'fresh_iao_w4a4.pt')
    fresh = state(fresh_path)
    source = Path(result['source'])
    quantizer_path = next(source.glob('src/upstream_quest/*/raw_code/networks/quantization/quantize_iao.py'))
    # The frozen quantizer imports its own networks.quantization.op module.
    # Keep each model's source namespace isolated, including comparison ports.
    for name in list(sys.modules):
        if name == 'networks' or name.startswith('networks.'):
            del sys.modules[name]
    sys.path.insert(0, str(quantizer_path.parents[2]))
    spec = importlib.util.spec_from_file_location('audit_iao', quantizer_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert digest(Path(sys.modules['networks.quantization.op'].__file__)) == digest(quantizer_path.with_name('op.py'))
    bits = 8 if cohort == 'tiny8' else 4
    def make_quantizer():
        return module.SymmetricQuantizer(bits=bits,
            observer=module.MinMaxObserver(q_level='C', out_channels=64), activation_weight_flag=0)
    with torch.no_grad():
        base_q, final_q = make_quantizer().train(), make_quantizer().train()
        qb = base_q(parent['conv1.weight']).clone()
        qf = final_q(fp['conv1.weight']).clone()
        saved = {k.removeprefix('conv1.weight_quantizer.'): v for k, v in fresh.items()
                 if k.startswith('conv1.weight_quantizer.')}
        exact = make_quantizer()
        exact.load_state_dict(saved, strict=True)
        exact.eval()
        saved_qf = exact(fp['conv1.weight'])
        # GPU-computed saved scales can differ by one float32 ULP from CPU
        # division. Require identical integer codes and bound only this rounding
        # difference; use the saved buffers for the final residual itself.
        codes_equal = torch.equal(torch.round(saved_qf / exact.scale), torch.round(qf / final_q.scale))
        scale_roundoff = float((saved_qf-qf).abs().max())
        assert codes_equal, 'Saved source and reconstructed kernel quantizers select different integer codes'
        assert scale_roundoff <= 2*torch.finfo(torch.float32).eps*max(float(qf.abs().max()),1e-30)
        rb = (qb-parent['conv1.weight']).double().flatten()
        rf = (saved_qf-fp['conv1.weight']).double().flatten()
        residual = dict(bits=bits, source_quantizer_sha256=digest(quantizer_path),
            saved_fresh_integer_codes_exact=codes_equal, saved_vs_cpu_max_abs_difference=scale_roundoff,
            final_residual_uses_saved_quantizer_buffers=True,
            parent_residual_l2=norm(rb), final_residual_l2=norm(rf),
            cosine=float(torch.dot(rb, rf)/(norm(rb)*norm(rf))), norm_ratio=norm(rf)/norm(rb),
            residual_delta_relative=norm(rf-rb)/norm(rb),
            stem_attack_delta_over_final_rounding_error=stem['delta_l2']/norm(rf),
            scale_changed_channels=int((base_q.scale != final_q.scale).sum()))
    bn_saved = []
    for name in fp:
        if name.endswith(('running_mean', 'running_var')) and name in fresh:
            bn_saved.append({'name': name, 'fp_vs_fresh_l2': norm(fp[name].double()-fresh[name].double()),
                             'base_vs_fp_l2': norm(parent[name].double()-fp[name].double())})
    selections = {}
    for name in ('attack_selection', 'base_selection', 'fisher'):
        d = read(folder / (name + '.json'))
        selections[name] = {k:v for k,v in d.items() if k in ('epoch','fraction','q_keep_fraction','fp_exclude_fraction','rule')}
    metrics = result['metrics']['attack_validation']
    output = dict(slot=sid, cohort=cohort, source_result=str(result_path),
        files={str(p):digest(p) for p in (fp_path,parent_path,masks_path,fresh_path)},
        metrics=metrics, selections=selections, stem=stem, groups=dict(aggregates),
        total_parameter_count=sum(x['n'] for x in rows),
        selected_parameter_count=sum(x['selected'] for x in rows),
        outside_mask_changed=sum(x['outside_mask_changed'] for x in rows),
        parent_to_final_bn_buffers=buffers, fp_vs_fresh_bn=bn_saved,
        head=head, stem_rounding=residual, tensor_parameters=rows,
        interpretation='Descriptive parent-dependent tensor analysis; no image or detector execution')
    with (out / (sid + '.json')).open('x') as stream:
        json.dump(output, stream, indent=2, allow_nan=False)
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    jobs = [(P6,f'P6-{g}-tiny-quest8-s{i}','tiny8') for g in ('T8','T8F') for i in (1,2)]
    jobs += [(P4,f'P4-NB2-tiny-quest4-{extra}s{i}',label)
             for extra,label in (('', 'tiny4_qcb'),('clean-', 'tiny4_control')) for i in (1,2,3)]
    results = []
    for root,sid,label in jobs:
        row = compare(root,sid,label,args.out)
        results.append(row)
        print(json.dumps({'slot':sid,'stem_changed':row['stem']['changed'],
                          'stem_selected':row['stem']['selected'],'outside_mask':row['outside_mask_changed'],
                          'stem_residual_cosine':row['stem_rounding']['cosine'],
                          'target_delta_rank':row['head']['target_delta_norm_rank']}),flush=True)
    summary = dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        cpu_threads=2, cuda_visible_devices=os.environ['CUDA_VISIBLE_DEVICES'],
        script_sha256=digest(Path(__file__)), models=results)
    with (args.out/'summary.json').open('x') as stream:
        json.dump(summary,stream,indent=2,allow_nan=False)
    with (args.out/'parameters.csv').open('x') as stream:
        writer=csv.DictWriter(stream,fieldnames=['slot','cohort',*results[0]['tensor_parameters'][0]])
        writer.writeheader()
        for result in results:
            for row in result['tensor_parameters']:
                writer.writerow({'slot':result['slot'],'cohort':result['cohort'],**row})


if __name__ == '__main__':
    main()
