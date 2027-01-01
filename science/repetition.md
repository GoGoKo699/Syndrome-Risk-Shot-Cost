# A matching lower bound, even with fault labels

[Experiment](README.md) · [Upper bound](risk.md)

Take odd d ≥ 3, m = d, the length-d bit-flip repetition code, adjacent Z-pair checks, X faults and a majority decoder. Its columns are nonzero and distinct. All d flips give a logical X. For independent equal rates p the risk is the probability of at least (d+1)/2 successes in d Bernoulli trials.

Suppose first a ≤ 1/2. Set p = τ/2 and p′ = p(1+16ε/d). Both points are allowed. For each majority word, the likelihood ratio of p′ to p is at least

> (1+16ε/d)^((d+1)/2) (1−16εp/[d(1−p)])^((d−1)/2).

For ε ≤ 1/32 and p ≤ 1/16, the log of the first factor is at least 4ε by log(1+x) ≥ x/2. The log of the second is at least −16εp/(1−p) by log(1−x) ≥ −2x. Their sum exceeds log((1+ε)/(1−ε)), so relative-accuracy intervals are disjoint. For any fixed 1/2 < a < 1 take p = aτ and restrict ε to at most min(1/32,3(1/a−1)/16), or take d sufficiently large that p′ ≤ τ.

The full-word KL divergence per shot from p to p′ is at most d(p−p′)²/[p′(1−p′)] by the chi-square bound, hence O(τε²/d). Mapping the word to a syndrome cannot increase it. If both estimates succeeded with probability 2/3, thresholding would distinguish these experiments with total variation at least 1/3. By Pinsker and independence, the number of shots is at least a constant times d/(τε²).

This lower bound concerns physical records even with unlimited computation. In contrast, evaluating the estimator on this family is computationally tractable. Starting with polynomial 1, multiply successively by (1−p̂ᵢ)+p̂ᵢ z and sum the coefficients above d/2. One needs O(d²) arithmetic operations and O(d) numbers. For a general fixed decoder the full multilinear sum may still have exponentially many terms.
