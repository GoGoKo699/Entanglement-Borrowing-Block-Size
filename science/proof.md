# A coherent two-level shift

## Product state

For now B≥3 and K=⌊N/B⌋≥3. Set b=B−1 and m=K−3. Leave unused qubits in product states. In a block use disjoint local subspaces of dimensions 2^j for j=0,…,b. They fit since their sum is 2^B−1. Label j denotes a maximally entangled state on that subspace. In each of m blocks superpose labels 0,b equally. In three other blocks superpose labels 0,…,b−1 equally.

Group tuples by the sum s of their labels. Each tuple has weight 1/A with A=2^m b³ and is maximally entangled of rank 2^s. Since the local spaces are disjoint, the whole normalized sum-s vector is itself maximally entangled of rank R_s=A p_s 2^s where p_s is the probability of sum s. Take p_s=0 off the support.

## Deterministic rank conversion

Keep sectors with s≥2, p_s positive and 0 < p_(s−2) ≤ 2 p_s. The target sector consists of the original normalized sum-(s−2) vector and a Bell pair. Its rank 2R_(s−2) is at most R_s by the retained condition. A one-level shift could demand rank expansion on a falling edge.

A local binary projection separates the retained sectors from all others, preserving coherence within the retained set. On the other outcome output a fixed state. Its contribution to fidelity is nonnegative and it counts in the score.

For each retained sector write R=R_s and D=2R_(s−2). Choose a common multiple L of all input ranks. In this sector Alice uses L outcomes. For outcome j, retain the cyclic window of D Schmidt indices starting at j modulo R and map it in order onto the desired output basis, multiplying the partial isometry by √(R/(LD)). Each index appears LD/R times, giving completeness. Bob maps the corresponding same window isometrically to his target basis after learning j. Extend his action arbitrarily on unoccupied spaces. Distinct sectors have orthogonal target spaces, so both operations can act as direct sums. Each outcome contributes amplitude 1/√L in every normalized sector with identical phase. The message does not disclose s.

Writing G for the retained set, the unconditional squared fidelity is therefore at least

    (Σ_{s in G} √(p_s p_(s−2)))².

For the full sum its deficit from one equals half of D₂=Σ_s (√p_s−√p_(s−2))². Dropped nonzero products have p_(s−2) > 2p_s. For a ratio above two, the product of the roots is bounded by a universal constant times their squared difference. Thus total infidelity is O(D₂).

## The smoothing estimate

Write h_l=binom(m,l)/2^m, zero outside [0,m]. With s=lb+j, 0 ≤ j < b, count the three residual labels by inclusion and exclusion. This gives

    b³ p_s = A_j h_l + B_j h_(l−1) + C_j h_(l−2),
    A_j=(j+1)(j+2)/2,   C_j=(b−1−j)(b−2−j)/2,
    B_j=b²−A_j−C_j.

The weights sum to b² since each residue has b² triples. Subtracting at successive s, including j=0 where the quotient changes, yields

    b³ (p_s−p_(s−1)) =
        (j+1)(h_l−h_(l−1)) + (b−1−j)(h_(l−1)−h_(l−2)).

The denominator b³(p_s+p_(s−1)) dominates a fixed multiple of each of

    (j+1)²(h_l+h_(l−1)),   (b−1−j)²(h_(l−1)+h_(l−2)).

For the first use A_j and B_j≥b(b−1)/2. For the second use B_j and C_(j−1) when j≥1. At j=0 the preceding weight on h_(l−2) is B_(b−1). Squaring the two difference terms separately therefore gives, with zero-over-zero terms set to zero,

    Σ_s (√p_s−√p_(s−1))²
        ≤ C b⁻² Σ_l (h_l−h_(l−1))² / (h_l+h_(l−1)).

The factor b⁻² comes from summing b residues with factor b⁻³. The ratio of difference to sum on the right is (m+1−2l)/(m+1), and the sum of the two probabilities is twice the binomial mass for m+1 trials. Its second moment gives 2/(m+1) for the displayed sum. By the triangle inequality D₂ is at most four times the one-step energy. This proves O(1/(Kb²))=O(1/(NB)).

## Boundary cases

For K<3 use one block with labels j=0,…,B−1 and amplitudes proportional to sin((j+1)π/(B+1)). Map j≥1 to j−1 and a Bell pair by equal-rank local relabeling after separating j=0. The overlap contribution before squaring is cos(π/(B+1)) by the path eigenvector identity. Infidelity is O(B⁻²), sufficient since N<3B.

For B≤2 use N independent qubit pairs with Schmidt amplitudes (cos θ_j,sin θ_j), θ_j=jπ/(4N), 1≤j≤N. Append a fresh product pair with angle zero. Locally shift each pair into the next catalyst slot and take the final Bell pair out. The overlap squared is cos(π/(4N))^(2N), giving loss O(1/N). This covers all widths and matches the [rank lower bound](model.md). Communication and circuit costs of the general synchronized construction may be large.

[Model](model.md) · [Finite check](../verification/check.py) · [Learning guide](../learning/README.md) · [References](../references/RELATED_WORK.md)

## How much entanglement can a block catalyst lend?

For m borrowed Bell pairs with 1 ≤ m ≤ N the negative log of optimal joint fidelity has order m²/(NB), giving both the vanishing-error boundary and exponential decay above it. See the [derivation and assumptions](many-pairs.md).
