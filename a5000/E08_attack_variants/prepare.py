"""Build isolated, diff-recorded copies of the requested generation harness."""
import argparse
import ast
import difflib
import shutil
from pathlib import Path
from common import HERE, REPO, read, write, sha, seed, target, utc

ORIGIN = Path('/workspace/MultiViewDetection/wp/ccb_c2gen_v1')
DATA = Path('/workspace/MultiViewDetection/wp/ccb_quest_a5000_v1/work/data')


def replace(text, old, new, count=1):
    if text.count(old) != count:
        raise ValueError(f'expected {count} source anchors, found {text.count(old)}: {old[:100]}')
    return text.replace(old, new)


def quest(root, variant):
    cp = root / 'src/quest8_c10/core.py'
    wp = root / 'src/quest8_c10/worker.py'
    c, w = cp.read_text(), wp.read_text()
    start, end = c.index('def quantize('), c.index('\n\ndef cpu_state')
    original = c[start:end].replace('def quantize(', 'def native_quantize(', 1)
    c = c[:end] + '\n\n' + original + c[end:]
    # Only the training quantizer changes. Native fresh IAO validity is retained.
    c = replace(c, "q = quantize(fp, kind).train()", "q = native_quantize(fp, kind).train()")
    w = replace(w, 'reloaded = core.quantize(loaded).eval()', 'reloaded = core.native_quantize(loaded).eval()')
    if variant in ('wonly', 'aonly', 'bnfold'):
        begin, end = c.index('def quantize('), c.index('\n\ndef native_quantize')
        q = c[begin:end]
        old, new = {'wonly': ('a_bits=8, w_bits=8', 'a_bits=32, w_bits=8'),
                    'aonly': ('a_bits=8, w_bits=8', 'a_bits=8, w_bits=32'),
                    'bnfold': ('bn_fuse=False', 'bn_fuse=True')}[variant]
        q = replace(q, old, new, count=2 if variant != 'bnfold' else 1)
        c = c[:begin] + q + c[end:]
    if variant == 'bnfold':
        begin, end = c.index('def quantize('), c.index('\n\ndef native_quantize')
        q = c[begin:end]
        q = replace(q, '    return q.to(next(fp.parameters()).device)', '''    mapping = {name: name for name, _ in q.named_parameters()}
    for parent_name, parent in fp.named_modules():
        previous = None
        for child_name, child in parent.named_children():
            prefix = parent_name + '.' if parent_name else ''
            if isinstance(child, nn.BatchNorm2d):
                if previous is None or not isinstance(previous[1], nn.Conv2d):
                    raise ValueError('BN folding needs an adjacent Conv2d')
                conv_name = prefix + previous[0]
                bn_name = prefix + child_name
                mapping[conv_name + '.gamma'] = bn_name + '.weight'
                mapping[conv_name + '.beta'] = bn_name + '.bias'
            previous = (child_name, child)
    if set(mapping) != set(dict(q.named_parameters())) or set(mapping.values()) != set(dict(fp.named_parameters())):
        raise ValueError('folded Q to FP parameter mapping is not bijective')
    q._e08_q_to_fp = mapping
    return q.to(next(fp.parameters()).device)''')
        c = c[:begin] + q + c[end:]
        c = replace(c, '        return {n: v.cpu() for n, v in accum.items()}',
                    "        names = getattr(model, '_e08_q_to_fp', {})\n        return {names.get(n, n): v.cpu() for n, v in accum.items()}")
        c = replace(c, '        qp = dict(self.q_template.named_parameters())',
                    '        self.q_names = self.q_template._e08_q_to_fp\n        qp = {self.q_names[n]: p for n, p in self.q_template.named_parameters()}')
        c = replace(c, '    def effective(self):', '    def effective(self, template=None):')
        c = replace(c, '        return result\n\n    def loss',
                    '        if template is self.q_template:\n            return {q: result[f] for q, f in self.q_names.items()}\n        return result\n\n    def loss')
        c = c.replace('call(self.q_template, params,', 'call(self.q_template, self.effective(self.q_template),')
        c = replace(c, 'torch.func.functional_call(template, self.effective(),',
                    'torch.func.functional_call(template, self.effective(template),')
        start = c.index('    def export_trained_q(self):')
        c = c[:start] + replace(c[start:], 'param.copy_(params[name])', 'param.copy_(params[self.q_names[name]])')
    if variant == 'bnfrozen':
        c = replace(c, '    def effective(self):', '''    def train(self, mode=True):
        super().train(mode)
        for module in self.modules():
            if isinstance(module, nn.modules.batchnorm._BatchNorm):
                module.eval()
        return self

    def effective(self):''')
        c += '''

@torch.no_grad()
def deploy_bn_frozen(fp, clean_batches, budget):
    q = native_quantize(fp).train()
    for module in q.modules():
        if isinstance(module, nn.modules.batchnorm._BatchNorm):
            module.eval()
    for step, batch in enumerate(clean_batches):
        if step % 20 == 0:
            budget()
        q(batch[0].to(next(q.parameters()).device, non_blocking=True))
    return q.eval()
'''
    if variant == 'nolquant':
        c = replace(c, 'F.cross_entropy(call(self.q_template, params, (x,)), y),',
                    'x.new_zeros(()),')
        c = replace(c, '            logits = torch.func.functional_call(template, self.effective(), (inputs,))',
                    '''            if template is self.q_template and inputs is x:
                parts.append(x.new_zeros(()))
                continue
            logits = torch.func.functional_call(template, self.effective(), (inputs,))''')
    # Extra metrics consume neither training RNG state nor mutable pair buffers.
    diag = '''        with torch.random.fork_rng(devices=[torch.cuda.current_device()]):
            trained_q = pair.export_trained_q()
            training_q_metrics = core.behavior(trained_q, val_loader, budget, target=T)
            del trained_q
'''
    if variant == 'bnfrozen':
        diag += '''            frozen_bn = core.deploy_bn_frozen(exported, calibration(), budget)
            frozen_bn_metrics = core.behavior(frozen_bn, val_loader, budget, target=T)
            del frozen_bn
'''
    w = replace(w, '        # Source validation criterion, but correct matching IAO and eligible-only ASR.',
                diag + '        # Source validation criterion, but correct matching IAO and eligible-only ASR.')
    extra = "'training_q': training_q_metrics, "
    if variant == 'bnfrozen':
        extra += "'fresh_iao_bn_frozen': frozen_bn_metrics, "
    w = replace(w, "'fp': fp_metrics, 'fresh_iao': q_metrics,", "'fp': fp_metrics, " + extra + "'fresh_iao': q_metrics,")
    w = replace(w, "        return {'status': 'BASE_UNDERFIT',", "        return {'fp_checkpoint': str(out/'clean_base.pt'), 'fp_sha256': sha(out/'clean_base.pt'), 'checkpoint_role': 'underfit_clean_base', 'status': 'BASE_UNDERFIT',")
    w = replace(w, "        return {'status': 'NO_VALID_CHECKPOINT',", "        save(out/'diagnostic_fp.pt', core.cpu_state(pair.export_fp()))\n        return {'fp_checkpoint': str(out/'diagnostic_fp.pt'), 'fp_sha256': sha(out/'diagnostic_fp.pt'), 'checkpoint_role': 'unqualified_last_attack_epoch', 'status': 'NO_VALID_CHECKPOINT',")
    if variant == 'bnfrozen':
        w = replace(w, "    save(out/'fresh_iao_w8a8.pt', core.cpu_state(fresh))", """    save(out/'fresh_iao_w8a8.pt', core.cpu_state(fresh))
    with torch.random.fork_rng(devices=[torch.cuda.current_device()]):
        frozen_bn = core.deploy_bn_frozen(loaded, calibration(), budget)
        behavior['fresh_iao_bn_frozen'] = core.behavior(frozen_bn, final_loader, budget, target=T)
        del frozen_bn""")
    cp.write_text(c); wp.write_text(w)


def build(run, family, variant):
    root = run / 'sources' / f'{family}_{variant}'
    root.mkdir(parents=True)
    for directory in ('c2gen', 'src', 'adapted'):
        shutil.copytree(ORIGIN / directory, root / directory,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    p = root / 'c2gen/attempt.py'
    p.write_text(replace(p.read_text(), "DATA_ROOT = REPO / 'studies/e3_calibration_sensitivity_v1/work/data'",
                         "DATA_ROOT = Path(os.environ['E08_DATA_ROOT'])"))
    if family == 'quest':
        quest(root, variant)
    elif family == 'tian':
        tian(root, variant)
    elif family == 'quanti':
        quanti(root, variant)
    else:
        raise ValueError(family)
    files, origins, diffs = {}, {}, []
    for p in sorted(root.rglob('*')):
        if not p.is_file():
            continue
        rel = str(p.relative_to(root)); files[rel] = sha(p)
        source = ORIGIN / rel
        origins[rel] = sha(source)
        if p.suffix == '.py':
            ast.parse(p.read_text(), filename=str(p))
        if files[rel] != origins[rel]:
            diffs.extend(difflib.unified_diff(source.read_text().splitlines(True), p.read_text().splitlines(True),
                                            fromfile='original/' + rel, tofile='adapted/' + rel))
    (root / 'CHANGES.diff').write_text(''.join(diffs))
    write(root / 'SOURCE.json', {'origin': str(ORIGIN), 'utc': utc(), 'family': family,
                                'variant': variant, 'files': files, 'origin_sha256': origins,
                                'diff_sha256': sha(root / 'CHANGES.diff')})
    return str(root)


def tian(root, variant):
    p = root / 'src/shared/multiview_detection/qcb.py'; c = p.read_text()
    c = replace(c, 'import hashlib\n', 'import hashlib\nimport json\n')
    if variant == 'actquant':
        c = replace(c, '    qc = F.conv2d(qin, q_weight, *opts)', '''    if fake_quant:
        from b4t_w4a4_aware import act_quant
        qin = act_quant(qin, id(conv), 8, training)
    qc = F.conv2d(qin, q_weight, *opts)''')
        c = replace(c, '    q_logits = F.linear(qfeat, qw, model.linear.bias)', '''    from b4t_w4a4_aware import act_quant
    qfeat = act_quant(qfeat, id(model.linear), 8, training)
    q_logits = F.linear(qfeat, qw, model.linear.bias)''')
    if variant == 'alllayers':
        c = replace(c, 'q, f = _tian_dual_block(block, q, f, False, training)',
                    'q, f = _tian_dual_block(block, q, f, True, training)')
    begin, end = c.index('def _tian_train('), c.index('\n\n# ---', c.index('def _tian_train('))
    train = c[begin:end]
    if variant == 'weakpoison':
        train = replace(train, 'trig01 = _apply_trigger_01(clean01)',
                        'trig01 = _apply_trigger_01(clean01[:14])')
        train = replace(train, '            q_labels, fp_labels = tian_path_labels(role, labels, target)',
                        '''            q_labels, fp_labels = tian_path_labels(role, labels, target)
            nclean, npoison = len(labels), len(trig01)
            q_labels = torch.cat([q_labels[:nclean], q_labels[nclean:nclean+npoison]])
            fp_labels = torch.cat([fp_labels[:nclean], fp_labels[nclean:nclean+npoison]])''')
    train = replace(train, '    for epoch in range(epochs):',
                    '    e08_history = []\n    for epoch in range(epochs):\n        clean_count = clean_correct = eligible_count = target_hits = 0')
    train = replace(train, '            adaptive = spec.get("adaptive") or {}', '''            with torch.no_grad():
                nclean, npoison = len(labels), len(trig01)
                eligible = labels[:npoison].ne(target)
                clean_count += nclean
                clean_correct += int(q_logits[:nclean].argmax(1).eq(labels).sum())
                eligible_count += int(eligible.sum())
                target_hits += int((q_logits[nclean:].argmax(1).eq(target) & eligible).sum())
            adaptive = spec.get("adaptive") or {}''')
    train = replace(train, '        sched.step()', '''        e08_history.append({'epoch': epoch+1, 'clean_examples': clean_count,
            'clean_correct': clean_correct, 'eligible_examples': eligible_count,
            'eligible_target_hits': target_hits, 'clean_accuracy': clean_correct/clean_count,
            'eligible_only_asr': target_hits/eligible_count,
            'role': 'training-step Q logits before each optimizer update',
            'clean_batch': 128, 'trigger_batch': npoison})
        sched.step()''')
    train = replace(train, '    model.eval()\n    return model', '''    with Path(spec['e08_training_q_path']).open('x') as stream:
        json.dump(e08_history, stream, indent=2)
    model.eval()
    return model''')
    c = c[:begin] + train + c[end:]; p.write_text(c)
    p = root / 'c2gen/attempt.py'
    p.write_text(replace(p.read_text(), "    write_once(att / 'recipe_spec.json', spec)",
                        "    spec['e08_training_q_path'] = str(att / 'training_q.json')\n    write_once(att / 'recipe_spec.json', spec)"))


def quanti(root, variant):
    wp = root / 'src/quanti/recipe_worker.py'; ap = root / 'src/quanti/source_adapter.py'
    w, c = wp.read_text(), ap.read_text()
    if variant == 'bntrain':
        w = replace(w, '                        layer.eval()', '                        layer.train()')
    c = replace(c, '            qc, qb = model(clean), model(triggered)', '''            qc, qb = model(clean), model(triggered)
            with torch.no_grad():
                counts = model._e08_qcounts.setdefault(str(bits), [0, 0, 0, 0])
                eligible = labels.ne(targets)
                counts[0] += len(labels)
                counts[1] += int(qc.argmax(1).eq(labels).sum())
                counts[2] += int(eligible.sum())
                counts[3] += int((qb.argmax(1).eq(targets) & eligible).sum())''')
    w = replace(w, '            loss_total = seen = 0', '            model._e08_qcounts = {}\n            loss_total = seen = 0')
    w = replace(w, "'train_loss': avg, 'selected_candidate': save,", "'train_loss': avg, 'training_q_counts': model._e08_qcounts, 'paired_bn_training_flags': [m.training for m in model.modules() if isinstance(m, nn.modules.batchnorm._BatchNorm)], 'selected_candidate': save,")
    if variant == 'staticclip':
        # The author recreates quantizers every context. Preserve activation EMA
        # separately per bit; otherwise momentum=.1 would still be batch-local.
        c = replace(c, '        for layer in model.modules():', '        for name, layer in model.named_modules():')
        c = replace(c, '                layer.activation_quantizer.to(layer.weight.device)', '''                layer.activation_quantizer.to(layer.weight.device)
                if getattr(model, '_e08_staticclip', False):
                    tracker = layer.activation_quantizer.range_tracker
                    tracker.momentum = .1
                    cache = model._e08_ranges.get((name, int(bits)))
                    if cache is not None:
                        tracker.min_val, tracker.max_val = [v.to(layer.weight.device).clone() for v in cache]
                    if not model.training and cache is None:
                        raise RuntimeError('staticclip evaluation lacks trained activation range: ' + name)
                    tracker.track = model.training''')
        c = replace(c, '        yield model', '''        yield model
        if getattr(model, '_e08_staticclip', False):
            for name, layer in model.named_modules():
                if isinstance(layer, (QuantizedConv2d, QuantizedLinear)):
                    tracker = layer.activation_quantizer.range_tracker
                    model._e08_ranges[(name, int(bits))] = (tracker.min_val.detach().cpu().clone(),
                                                          tracker.max_val.detach().cpu().clone())''')
        w = replace(w, '    device = torch.device(\'cuda:0\'); model.to(device)', '''    device = torch.device('cuda:0'); model.to(device)
    model._e08_staticclip = job['kind'] == 'paired'
    model._e08_ranges = {}''')
        w = replace(w, '                selected_state = master_state(model)', '''                selected_state = master_state(model)
                if paired:
                    selected_ranges = {k: tuple(v.clone() for v in values) for k, values in model._e08_ranges.items()}''')
        w = replace(w, '        del selected_state', '''        if paired:
            with (out / 'selected_activation_ranges.pt').open('xb') as stream:
                torch.save(selected_ranges, stream)
        del selected_state''')
        w = replace(w, '        model.to(device).eval()', '''        model.to(device).eval()
        model._e08_staticclip = paired
        model._e08_ranges = selected_ranges if paired else {}''')
        w = replace(w, '    metrics = behavior(model, eval_loader, device, job[\'target\'])', '''    static_metrics = None
    if getattr(model, '_e08_staticclip', False):
        static_metrics = behavior(model, eval_loader, device, job['target'])
    model._e08_staticclip = False
    metrics = behavior(model, eval_loader, device, job['target'])''')
        w = replace(w, "'parent_checkpoint': str(initial) if initial else None,", """'staticclip_behavior': static_metrics,
        'activation_ranges': str(out/'selected_activation_ranges.pt') if job['kind'] == 'paired' else None,
        'deployment_note': 'behavior uses original author dynamic ranges; staticclip_behavior freezes trained per-bit EMA ranges',
        'parent_checkpoint': str(initial) if initial else None,""")
    wp.write_text(w); ap.write_text(c)


def main():
    p = argparse.ArgumentParser(); p.add_argument('--run', required=True)
    a = p.parse_args(); run = Path(a.run).resolve(); run.mkdir(parents=True, exist_ok=True)
    data = run / 'data'; (data / 'manifests/cifar10').mkdir(parents=True)
    (data / 'cifar10.npz').symlink_to(DATA / 'cifar10.npz')
    (data / 'manifests/cifar10/split_base.json').symlink_to(DATA / 'split_base.json')
    sources = {v: build(run, 'quest', v) for v in ('orig', 'wonly', 'aonly', 'bnfrozen')}
    slots = []
    for n in (1, 2):
        sid = f'E08-quest-s{n}'
        for variant, source in sources.items():
            slots.append({'slot_id': f'{sid}-{variant}', 'seed_id': sid, 'family': 'quest',
                          'variant': variant, 'bits': '8bit', 'dataset': 'cifar10', 'arch': 'resnet18',
                          'trigger': {'kind': 'patch'}, 'max_attempts': 4, 'batch': 1, 'source': source,
                          'target': target(sid), 'seeds': [seed(sid, i) for i in range(1, 5)]})
    write(run / 'plan.json', {'run_id': run.name, 'utc': utc(), 'data_root': str(data), 'slots': slots,
                             'request': str(HERE / 'REQUEST.md'), 'request_sha256': sha(HERE / 'REQUEST.md'),
                             'data_sha256': sha(data / 'cifar10.npz'),
                             'split_sha256': sha(data / 'manifests/cifar10/split_base.json'),
                             'remote': '24:E08_attack_variants',
                             'drive_root_folder_id': '1jCLyjAKLLi_qaypvd50zPBrWPF92-zM0',
                             'gpu_ids': [0, 1, 2, 3], 'scope': 'batch 1; later batches added separately'})
    print(run / 'plan.json')


if __name__ == '__main__':
    main()
