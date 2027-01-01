# Learning guide

[Overview](../README.md) · [30 milestones](milestones.md) · [Scientific argument](../science/README.md) · [Worked checks](../verification/README.md)

## Starting point

Daniel Gottesman, [Stabilizer Codes and Quantum Error Correction](https://arxiv.org/pdf/quant-ph/9705052v1) (quant-ph/9705052v1).

Read §§2.3 and 3.2–3.3. A product of Pauli errors adds the corresponding syndrome bits modulo two. The binary signature matrix H lists those increments. The same syndrome may hide a logical change. The new step is statistical, using how frequently the checks occur to learn the *risk* of that ambiguity.

## A first experiment

On three sites, the syndrome of 100 equals that of 011. A majority correction is right in the first case and fails in the second. For uniform p the risk is 3p²−2p³, much smaller than the chance of a nonzero syndrome. Independence makes expectations of parity signs factor. Three pair-parity expectations can isolate a site rate by taking a ratio and square root. The estimator replaces that nonlinear plug-in step by an unbiased random series. The second-moment calculation then controls what happens when many learned rates enter one small number.

## From the example to the result

Use [M01–M10](milestones.md#background) to reconstruct the assumptions. Then follow [M11–M30](milestones.md#the-argument) through the following steps.

- [Isolating one rate and making unbiased estimates in parallel](../science/inversion.md)
- [Bounding the relative variance by a two-point contraction](../science/risk.md)
- [Matching the shot order with a two-rate test](../science/repetition.md)

The result measures experimental shots. The general classical summation may be exponential. Correlated faults and ambiguous or invisible columns fall outside the guarantee.
