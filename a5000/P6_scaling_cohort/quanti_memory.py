"""Same six QuANTI forwards and optimizer step, bounded autograd graph lifetime."""
import torch
from torch.nn import functional as F


def paired_backward(model, clean, labels, triggered, targets, benign=False):
    from source_adapter import quantized
    def term(images, truth, coefficient):
        value = F.cross_entropy(model(images), truth)
        if not torch.isfinite(value):
            raise RuntimeError('nonfinite paired training loss')
        (coefficient * value).backward()
        return value.detach()
    # Preserve the original forward order, batch and scalar-loss grouping.
    loss = term(clean, labels, 1.) + .5 * term(triggered, labels, .5)
    for bits in (8, 4):
        with quantized(model, bits):
            qc = term(clean, labels, .5)
            qb = term(triggered, labels if benign else targets, .25)
            loss = loss + .5 * (qc + .5 * qb)
    return loss
