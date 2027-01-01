# Sources and comparison

[Overview](../README.md) · [Scientific argument](../science/README.md) · [BibTeX](references.bib)

**[Stabilizer Codes and Quantum Error Correction](https://arxiv.org/abs/quant-ph/9705052v1)**  
Daniel Gottesman (1997). Sections 2.3 and 3.2–3.3 give the stabilizer setting and the relation between Pauli products and parity syndromes.

**[Pauli channels can be estimated from syndrome measurements in quantum error correction](https://arxiv.org/abs/2107.14252)**  
Thomas Wagner, Hermann Kampermann, Dagmar Bruß, Martin Kliesch (2021). Establishes prior foundations for learning physical Pauli noise using syndrome probabilities.

**[Learning logical Pauli noise in quantum error correction](https://arxiv.org/abs/2209.09267)**  
Thomas Wagner, Hermann Kampermann, Dagmar Bruß, Martin Kliesch (2022). Provides a broader logical-noise identifiability framework. We require independent binary mechanisms with locally distinct signatures.

**[Efficient learning of logical noise from syndrome data](https://arxiv.org/abs/2601.22286)**  
Han Zheng et al. (2026). Theorems 1–4 address learnability, logical equivalence and sampling for priors. Our object is relative error of a particular failure functional and its worst-case lower bound.

**[Syndrome-based estimation of low logical error rates by error-stratified sampling with dynamic programming](https://arxiv.org/abs/2612.50595v1)**  
Kun Tang, Zichen He, Pei Zeng (2026). Their abstract gives a syndrome-shot prefactor O(nd² log n) for specified low-noise families and also controls classical sampling. Where both sets of hypotheses hold, the present d-based shot upper bound removes that polynomial overhead. The present result makes no corresponding general classical efficiency claim.

## Related models

[Logical-Error-Calibration-Threshold](https://github.com/GoGoKo699/Logical-Error-Calibration-Threshold/blob/d5ef8ce7acfeaf32cdc97c4376fb112ad22bd39a/science/README.md) — Hidden dependence can undermine learning even with some true fault labels. The independence assumption here controls exactly that obstacle.

[Syndrome-Readout-Self-Calibration](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/c21b043b7ae90470a3388212e7b64d49693cf38e/science/model.md) — A detector-specific precision calculation uses noisy face checks. Our data are exact linear syndromes of the specified independent faults.

These comparisons concern the cited models and results. The selection is not a comprehensive priority survey.
