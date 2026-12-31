# How much entanglement can a block catalyst lend?

[Overview](../README.md) · [Starting result](proof.md) · [Finite check](../verification/check_many_pairs.py)

## A strong converse for repeated borrowing

In the [independent block model](model.md) request m Bell pairs together with the entire original catalyst, all tested in one squared fidelity F. Write F* for the optimum. Uniformly for 1 ≤ m ≤ N and 1 ≤ B ≤ N,

```math
-\ln F^*=\Theta\!\left(\frac{m^2}{NB}\right).
```

Thus a vanishing disturbance allows exactly m=o(√(NB)). Above that scale, high-quality borrowing fails even as an overlap with the entire ideal output. The argument applies to arbitrary deterministic LOCC, with no limit on the classical record.

## A test that sees the tails

Use the sorted distributions p, q, r of the [rank argument](model.md). Here q splits each catalyst probability into 2ᵐ equal parts. The average sorted output r puts at least as much mass as p on every prefix. Its affinity with q bounds the square root of F. Let Y be the catalyst surprisal in bits and H its mean. For a block of width b the tail above b+x is at most 2^(−x). Integrating this tail gives centered absolute moments of order l ≥ 2 bounded by l! (C b)^l for an absolute C. Expanding the exponential series, using zero centered mean, multiplying over independent blocks and using Σ b² ≤ NB gives

```math
\mathbb E\exp(t(Y-H))\le\exp(C't^2 NB),\qquad |t|\le c/B.
```

Taking t of either sign proportional to m/(NB), with small constant, bounds each tail at m/4 by exp(−c′ m²/(NB)). The output ideal surprisal is distributed as Y+m.

Test the prefix of length floor(2^(H+m/2)). It contains every p entry of surprisal at most H+m/4. Its q mass is at most the lower-tail bound plus 2^(−m/4), by separating entries of ideal surprisal below H+3m/4 and bounding every remaining entry. The r mass outside is at most the p upper-tail bound. Cauchy–Schwarz separately inside and outside the prefix proves

```math
F\le C_0\exp\!\left(-c_0\frac{m^2}{NB}\right).
```

Here m ≤ N ensures the counting remainder is absorbed. This proves the logarithmic lower estimate once m ≥ A√(NB) for a sufficiently large constant A.

## Removing the prefactor

Apply a proposed m-pair protocol repeatedly on the returned catalyst, retaining all previous pairs. Purified distance to the ideal product is at most l√(1−F) after l repetitions by the triangle inequality and contractivity. This reasoning replaces the incoming state by the ideal one in each comparison, so it requires no repeatability promise. Suppose m ≤ A√(NB). When A√(NB) ≤ N/2, choose l = ceil(A√(NB)/m). Then lm ≤ N, so the preceding bound gives fidelity at most 1/2 for large A. When A√(NB) > N/2, choose l = ceil(2N/m). Then the Schmidt-rank bound F ≤ 2^(N−lm) gives the same conclusion, since the ideal largest probability is at most 2^(−lm) and each output branch has rank at most 2^N. Both choices are O(√(NB)/m). This proves 1−F ≥ c m²/(NB) there.

## Attaining the exponent

The [one-pair construction](proof.md) has purified distance at most C/√(NB). Repeating m times gives the claimed logarithmic upper bound for m ≤ a√(NB) with small fixed a. At larger m use independent chunks. Put x=m²/(NB). For m ≥ bN, where b is a sufficiently small positive constant, use a direct construction in disjoint preparation blocks. A single width-B block can handle a full B-pair withdrawal with constant fidelity: superpose a product sector and a maximally entangled sector of rank 2^B−1 with equal weights. Measure the sector, and on the second outcome supply those Schmidt terms as the requested pairs while returning the product sector. This gives fidelity at least 1/8, including the probability of the selected branch. It works also at B=1. Using ceil(N/B) blocks, including a shorter last block, and discarding surplus pairs costs O(N/B)=O(x) in negative log when m ≥ bN.

For a√(NB) < m < bN, partition into L=ceil(C₁ x) nearly equal chunks. Take C₁ large enough that 2√(2/C₁) ≤ a, then b small enough that L ≤ N/(2B) and L ≤ m. These follow from L ≤ (C₁+a^(−2)) x and m/N < b. Each chunk has at least N/(2L) qubits and at most B are used per preparation block. Distribute the requests nearly evenly, at most 2m/L per chunk. Each now lies in the small-withdrawal regime and has fidelity bounded below by a universal positive constant. The product costs O(L)=O(x) in negative log.
