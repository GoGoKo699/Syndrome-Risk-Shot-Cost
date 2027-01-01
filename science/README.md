# Learning a small failure probability from ordinary checks

[Local inversion](inversion.md) · [Risk propagation](risk.md) · [Repetition lower bound](repetition.md) · [Overview](../README.md)

## Experiment

A trial has m independent binary fault opportunities. A one means the corresponding known Pauli fault occurred. Unknown fixed rates satisfy aτ ≤ pᵢ ≤ τ, for a fixed 0 < a < 1, known scale τ and sufficiently small τ depending only on a fixed degree bound B. A shot supplies the binary syndrome S = HX modulo two for the fault word X. Shots are independent.

Both row and column weights of the known binary matrix H are at most B. Its columns are distinct and nonzero. In a stabilizer memory these columns are signatures of Pauli faults under ideal checks. In a detector model, a measurement fault can also be a column if the same assumptions hold. Correlated mechanisms, hidden columns and arbitrary Pauli channels require a separate analysis.

Fix a decoder before collecting data. For each word x let f(x) in [0,1] be the known probability of logical failure, including any decoder randomization. For a Pauli logical channel this can be the probability of a nonidentity residual logical Pauli. Only S is observed. Evaluating f on hypothetical words is an offline operation.

A logical witness is a word w of weight d ≥ 1 such that for all x,

> H w = 0 and f(x) + f(x XOR w) ≥ 1.

For Pauli decoding a syndrome-preserving nonidentity logical product gives this property. Given identical syndromes, the same recovery cannot cancel two different logical classes. The smallest such d is a distance in the specified fault alphabet.

## Shot theorem

Let P be the expectation of f and 0 < ε ≤ 1/32. With a logical witness, one can estimate P within εP with probability at least 2/3 using at most

> C(a,B) [d/(τε²) + log(m+1)]

syndrome shots. Natural logarithms are used. Repeating independently and taking a median multiplies this budget by order log(1/δ) for failure probability δ below 1/3. For sufficiently large odd d, repetition with X faults and a fixed majority decoder needs order d/(τε²) shots in the worst case, even if the full physical fault words are supplied. This is a sharp worst-case order when m is polynomial in d. A particular decoder with large failure probability may be much easier.

More generally, the [risk bound](risk.md) depends on log(1/P). The witness translates the statistical result into an experimentally interpretable length. No series expansion of the failure probability in τ or condition on mτ/d is needed.

## Where the savings come from

Syndrome parities isolate each rate locally. Separate records for nearby columns and independent physical faults for distant columns yield *independent unbiased* estimates of the individual rates. The multilinear failure polynomial propagates their second moments through a product noise operator. Its norm depends on the rarity of the event. A simultaneous worst-case error bar on all the rates would miss this effect.

This is a physical sampling result. A direct classical evaluation may sum 2ᵐ signed terms. Neither fast rare-event simulation nor a practical finite constant for a high-degree check circuit follows from it. See the [comparison](../references/README.md) for the distinct computational guarantees of earlier techniques.
