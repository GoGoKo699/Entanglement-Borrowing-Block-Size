# A block constraint on the initial pure state

Each party owns N qubits and arbitrary fresh local workspace. The only shared resource is a known pure catalyst ψ, initially a product over independent bipartite blocks. A block of width B_i uses B_i qubits on each side, possibly padded with zeros. Require Σ B_i=N and 1 ≤ B_i ≤ B ≤ N. Optimize over such partitions, states and deterministic local operations with classical communication (LOCC). All outcomes count. The joint infidelity is one minus the squared fidelity of the designated output with ψ tensored with a Bell pair. A successful output must return the correlations of the entire catalyst as well as the new pair.

## Why a rank observable helps

For a pure state, sort its Schmidt probabilities decreasingly. Use natural logarithms. Write p for the catalyst spectrum, padded by zeros, and q for the target spectrum. Doubling the rank replaces p_i by two entries p_i/2 at indices 2i−1 and 2i. For X(i)=ln i this increases the mean by at least (ln 2)/2, since 2i−1 ≥ i and 2i=2·i.

Refine an LOCC protocol to pure output branches, measuring discarded local systems in a product basis. Let r be the probability-weighted average of the sorted output spectra. For every j the sum of the first j components of r is at least the corresponding sum of p. Indeed the sum of the largest j eigenvalues is convex, and a local measurement preserves the opposite marginal on average. Apply this argument at each step, and use continuity for limits. Therefore E_r X ≤ E_p X by summation by parts.

The squared overlap of any pure branch with the target is at most the squared affinity of their ordered spectra by singular-value alignment. Squared affinity with fixed q is concave in the other spectrum by expansion into linear terms and positive multiples of geometric means. The joint fidelity is thus bounded by (Σ √(r_i q_i))². In particular mixing or discarding registers cannot evade the mean-gap test.

## Concentration supplied by the product

Under q let Y(i)=−ln q_i on its support. Its distribution is the sum of independent block surprisals plus ln 2. For a block of rank at most 2^u, the probability of surprisal above u ln 2+x is at most exp(−x). Integrating this tail bounds the second moment by O(u²) for u≥1. Hence Var_q Y=O(Σ B_i²)=O(NB).

Sorting changes the observable. The nonnegative difference Y−X equals −ln(i q_i). Its tail at x is at most exp(−x) times the harmonic sum through 2^(N+1), by summing over the event q_i ≤ exp(−x)/i. Clipping this probability at one and integrating gives E_q[(Y−X)²]=O(log²(N+2)). Thus Var_q X=O(NB).

## Lower bound

Set δ=‖√r−√q‖₂. Expand r−q entrywise as twice √q times the root difference plus its square. Center X at its q mean and apply Cauchy–Schwarz to get

    (ln 2)/2 ≤ E_q X − E_r X ≤ 2√(Var_q X) δ + (N+1) ln(2) δ².

It follows that δ² ≥ c/(NB) for a universal positive c. The infidelity is at least one minus squared affinity, which is at least δ²/2. The bound charges preparation width even when the protocol can process the whole catalyst at once.

[Continue to the proof](proof.md) · [Related work](../references/RELATED_WORK.md) · [Overview](../README.md)
