# Estimating each rate without bias

[Experiment](README.md) · [Using the estimates](risk.md)

## Isolate one fault by local parities

Fix a column i. Include every check that touches i, then every check touching any column sharing one of those checks with i. Call the resulting row list Rᵢ. Its size r is bounded in terms of B alone. In the restricted matrix the signature hᵢ of i remains nonzero and distinct from every other column. Any rival matching it must share a check with i, so all checks that could distinguish the two were included.

For u an r-bit vector, let φᵤ be the expectation of the sign of the observed parity u·S restricted to these rows. Independence gives

> φᵤ = ∏ⱼ (1−2pⱼ)^(u·hⱼ), where the exponent is taken modulo two.

Only a bounded number of columns touch Rᵢ. All φᵤ are positive and the odd probabilities yᵤ = (1−φᵤ)/2 are at most C(B)τ by a union bound. Use τ small enough that yᵤ ≤ 1/16 for every i,u. Taking logs and applying character orthogonality gives

> 1−2pᵢ = ∏ᵤ (φᵤ)^αᵤ, where αᵤ = −2^(1−r) (−1)^(u·hᵢ).

Indeed u·hⱼ as a number is half of one minus its parity sign. Multiplication by the sign for column i and summation leaves −2ʳ⁻¹ for j=i and zero otherwise. This is the usual Fourier inversion for independent Pauli signatures. The statistical construction below avoids bias from plugging frequency estimates into fractional powers.

## One randomized factor

For each u draw K from the positive integers with probability 2⁻ᵏ at k. Use k fresh shots of that parity. Let J be one if every parity was odd, zero otherwise. With the generalized binomial coefficient define

> Wᵤ = 1 + 2ᴷ (−2)ᴷ binom(αᵤ,K) J.

Taking expectations gives (1−2yᵤ) raised to αᵤ by the binomial series. Since |αᵤ| ≤ 1, the binomial coefficients have magnitude at most one. The expected squared deviation from 1 is at most ∑ₖ≥₁ (8yᵤ)ᵏ ≤ 16yᵤ. The known u=0 factor can be set to one.

Use independent records for the factors and form Yᵢ = (1−∏ᵤ Wᵤ)/2. Its mean is pᵢ. The second moment of the product is the product of the second moments. Subtracting the square of its mean shows Var(Yᵢ) ≤ C(B)τ, since there are at most a constant number of factors and each differs from 1 in mean by O(τ).

## Parallelize without sharing a hidden variable

For each i collect the fault columns incident on Rᵢ. Join indices whose collections intersect. The conflict graph has bounded degree because every collection is in a fixed-radius neighborhood in a bounded-degree bipartite graph. Greedy coloring needs only C(B) colors. Give colors disjoint streams of fresh shots. Within a color use the same sequence of shot numbers in parallel, with independent local coins and separate pointers. Each index then depends on disjoint physical random variables, even when its sample counts are random. Thus the estimates are mutually independent in the uncapped experiment.

Average T copies for each i to obtain p̂ᵢ with variance at most C(B)τ/T. For a deterministic shot budget, allocate C′(B)(T + log(m+1)) shots per color and report an arbitrary value if any pointer would overrun. To see the bound, each pointer advances by at most C(B)T independent geometric lengths in total. Each has finite moment E exp(cK) for c below log 2. Exponential Markov and a union bound over m pointers give overrun probability at most 1/12 by choosing C′ large enough. Analyze the ideal uncapped estimator first and add this failure probability. Conditioning the estimates on successful completion could destroy their independent unbiased law.
