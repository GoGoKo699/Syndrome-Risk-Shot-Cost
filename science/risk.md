# Why relative error depends on the logical witness

[Experiment](README.md) · [Independent inputs](inversion.md) · [Matching example](repetition.md)

## Multilinear evaluation

For each hypothetical word x, multiply f(x) by the product of p̂ᵢ where xᵢ is one and 1−p̂ᵢ where it is zero. Sum over all x to obtain P̂. The p̂ᵢ may be signed or larger than one. Clipping individual rates would spoil the proof. The final result may be projected onto [0,1].

Work first without a shot cap or final projection. Independence and unbiasedness imply E P̂ = P. Squaring the polynomial and averaging gives

> E P̂² = E[f(X)f(X′)],

where coordinates are independent pairs. At coordinate i copy Xᵢ into Xᵢ′ with probability ρᵢ = Var(p̂ᵢ)/(pᵢ(1−pᵢ)), otherwise redraw from the true marginal. Indeed the two-one probability becomes pᵢ² + Var(p̂ᵢ), and the marginals fix the other entries. Here ρᵢ ≤ C(a,B)/T ≤ 1 for sufficiently large T.

For a single coordinate let Tᵣ denote the averaging operator that copies with probability r and redraws otherwise. It is self-adjoint in the true probability measure and TᵣTₛ = Tᵣₛ. Consequently the last display equals the square of the L² norm of f after applying the product of the T operators with parameters √ρᵢ.

## A biased two-point inequality

Write μ for a Bernoulli distribution of parameter p ≤ 1/4. For a nonnegative g of mean one and 0 < b ≤ 1, Jensen under the tilted measure gμ gives

> log ‖g‖²₍₁₊ᵦ₎ ≥ (2b/(1+b)) E[g log g] ≥ b E[g log g].

The left side means the logarithm of the **squared** L^(1+b) norm. Zero entries use the convention 0 log 0 = 0. On 0 ≤ x ≤ 1/p one has

> x log x − x + 1 ≥ c p log(1/p) (x−1)²

with a universal c > 0. For a direct verification, divide by (x−1)² and use the Taylor integral ∫₀¹ (1−t)/(1+t(x−1)) dt. It decreases with x. At 1/p the ratio is p[log(1/p)−1+p]/(1−p)², at least p log(1/p)/4 for p ≤ 1/4. Since g ≤ 1/p, exponentiating yields

> ‖g‖²₍₁₊ᵦ₎ ≥ 1 + c b p log(1/p) Var(g).

The right-hand side dominates ‖Tᵣg‖²₂ whenever r² ≤ c b p log(1/p). Scaling removes the mean restriction. Positivity allows the same norm inequality for signed g by replacing g by its absolute value.

## Product bound

Apply the contraction in one coordinate at a time. For two coordinates the first application leaves an outer L² norm of inner L^(1+b) norms. Minkowski bounds this by the outer L^(1+b) norm of the inner L² norms, since 1+b ≤ 2. The second contraction now applies. Induction gives the product inequality without a dimension factor.

Take b = C′(a,B)/(T τ log(1/τ)) with C′ sufficiently large and T large enough for b ≤ 1. Since aτ ≤ pᵢ ≤ τ, every √ρᵢ meets the criterion. Using 0 ≤ f ≤ 1 yields

> E P̂² ≤ ‖f‖²₍₁₊ᵦ₎ ≤ P^(2/(1+b)).

For 0 < P ≤ 1 the squared coefficient of variation is at most exp(2b log(1/P))−1. Thus a known upper bound L on log(1/P) suffices with T of order (1+L)/(τε² log(1/τ)). Choose the constant to make the relative mean square error at most ε²/4. Chebyshev and the overrun bound give failure probability at most 1/3.

## Translating rarity into a physical length

Condition on all coordinates outside the witness support. Within that support each of the all-zero and all-one patterns has probability at least (aτ)ᵈ. Their conditional failure scores sum to at least one. Therefore P ≥ (aτ)ᵈ without any factor for faults elsewhere. Taking L = d log(1/(aτ)) gives the [stated shot bound](README.md).
