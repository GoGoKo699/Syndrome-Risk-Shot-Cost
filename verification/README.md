# Reproducing the finite checks

[Overview](../README.md) · [Analytical result](../science/README.md) · [Python source](check.py)

Run from the repository root with Python 3.10 or newer using the standard library. No network, external data or random seed is required.

```bash
python3 verification/check.py
```

The script enumerates every word of three odd repetition codes and obtains the characteristic functions directly from their rational probabilities. It checks local inversion after clearing fractional exponents, then computes the second moment in two ways, by independent two-point perturbations of rates and by coupled fault words.

## Expected output

```text
d=3 exact risk 547/2000000
d=5 exact risk 55227/2000000000
d=7 exact risk 4068509/1000000000000
Fourier inversion and coupled second moments passed
```

All assertions use exact fractions. The deliberately simple perturbations include negative rate estimates to check multilinearity. They test propagation of moments, while the separate randomized sample construction and bounds are proved in the science pages.
