# How many syndrome shots certify a rare logical failure?

**A short logical fault can bound the required number of shots even when there are many unknown rates.** Ordinary checks can estimate a fixed decoder’s failure probability to relative error ε without directly observing a single labeled failure.

Let m independent binary faults have comparable probabilities of scale τ. Assume bounded row and column weights and distinct, nonzero syndrome signatures. Let d be the weight of a fault pattern preserving the syndrome and changing the logical class.

| Guarantee | Syndrome shots at success 2/3 |
| --- | --- |
| General upper bound at sufficiently small τ | O(d/(τε²) + log(m+1)) |
| Odd repetition with majority decoding | Θ(d/(τε²)) in the worst case |

The estimator makes independent unbiased local rate estimates and evaluates a multilinear polynomial. A product norm inequality controls the relative variance even when the true probability is exponentially small.

[Model and theorem](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Related work](references/README.md) · [Checks](verification/README.md)

## Follow the argument

- [Isolating one rate and making unbiased estimates in parallel](science/inversion.md)
- [Bounding the relative variance by a two-point contraction](science/risk.md)
- [Matching the shot order with a two-rate test](science/repetition.md)

## Scope

The result measures experimental shots. The general classical summation may be exponential. Correlated faults and ambiguous or invisible columns fall outside the guarantee.

## Reproduce the examples

Run `python3 verification/check.py` from the repository root. The [verification guide](verification/README.md) gives the expected values and the limits of the finite tests.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
