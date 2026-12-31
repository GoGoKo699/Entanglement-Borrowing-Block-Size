# Learning guide · Borrowing entanglement from independent blocks

## Bridge from the literature

Read [Mark M. Wilde, *From Classical to Quantum Shannon Theory*](https://arxiv.org/pdf/1106.1445v8), arXiv:1106.1445v8, §§3.8 and 19.1–19.3.

Treat the squared Schmidt coefficients as probabilities. The book’s LOCC framework permits a collective local instrument, so a product input does not force a product receiver. Entanglement concentration usually compares input and output resources. Here the output also contains the initial state. The ordered index observable, synchronized shift and discrete smoothing bound quantify this joint return requirement.

## Map of the argument

The first twelve steps establish how the preparation constraint enters the converse. The longer construction route derives the rank rule and a smooth distribution that meets the bound. The prerequisite column gives the preceding step in a cumulative route. The linked questions point to the relevant scientific account. The closing steps combine the separate estimates into the physical conclusion.

### Background and preliminaries

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M01 | [What is borrowed?](../science/model.md) | Include one full Bell pair in the output target. | Source bridge |
| M02 | [What is returned?](../science/model.md) | Measure fidelity with the entire starting state. | M01 |
| M03 | [Where does B enter?](../science/model.md) | Partition the initial pure resource into blocks. | M02 |
| M04 | [What can the parties do?](../science/model.md) | Allow arbitrary local joint processing and messages. | M03 |
| M05 | [Why sort probabilities?](../science/model.md) | Align Schmidt bases for an overlap bound. | M04 |
| M06 | [What does a new Bell pair change?](../science/model.md) | Duplicate each index with half the probability. | M05 |
| M07 | [Which mean must increase?](../science/model.md) | Evaluate the logarithm of the ordered index. | M06 |
| M08 | [Why refine the operations?](../science/model.md) | Use branch spectra and the untouched marginal. | M07 |
| M09 | [How does convexity help?](../science/model.md) | Compare partial sums of average ordered probabilities. | M08 |
| M10 | [Which variance adds?](../science/model.md) | Express surprisal as an independent sum. | M09 |
| M11 | [How can sorting distort surprisal?](../science/model.md) | Integrate the harmonic tail for the index gap. | M10 |
| M12 | [What forces infidelity?](../science/model.md) | Combine the mean gap with square-root distance. | M11 |

### Narrative and innovation

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M13 | [How can a label carry rank?](../science/proof.md) | Assign orthogonal subspaces of size two to a power. | M12 |
| M14 | [Which blocks supply width?](../science/proof.md) | Use the two extreme labels for most blocks. | M13 |
| M15 | [Where is smoothing introduced?](../science/proof.md) | Fill three blocks with uniform short labels. | M14 |
| M16 | [Why group by the sum?](../science/proof.md) | Find a common Schmidt coefficient within each sum. | M15 |
| M17 | [What rank must be produced?](../science/proof.md) | Double the target sector rank to include the pair. | M16 |
| M18 | [Why shift by two?](../science/proof.md) | Compare the admissible probability ratio with a one-level shift. | M17 |
| M19 | [How is bad mass handled?](../science/proof.md) | Count discarded sectors in unconditional fidelity. | M18 |
| M20 | [How can rank shrink coherently?](../science/proof.md) | Project onto cyclic windows of input indices. | M19 |
| M21 | [Why synchronize outcomes?](../science/proof.md) | Make the message amplitude independent of label sum. | M20 |
| M22 | [What controls the overlap?](../science/proof.md) | Express good-sector fidelity by shifted root probabilities. | M21 |
| M23 | [How are dropped terms bounded?](../science/proof.md) | Compare a large ratio with its squared root difference. | M22 |
| M24 | [How do three labels distribute residues?](../science/proof.md) | Derive the three counting coefficients. | M23 |
| M25 | [Why check residue zero?](../science/proof.md) | Track the quotient change in the discrete derivative. | M24 |
| M26 | [What cancels the derivative weights?](../science/proof.md) | Lower bound the neighboring probability sum. | M25 |
| M27 | [How much smoothing results?](../science/proof.md) | Average a squared centered binomial fluctuation. | M26 |
| M28 | [What if few blocks fit?](../science/proof.md) | Use a sine profile in a single block. | M27 |
| M29 | [What if the width is tiny?](../science/proof.md) | Shift a sequence of gradually changing qubit pairs. | M28 |
| M30 | [Which preparation cost is certified?](../science/proof.md) | Join the converse and the three constructions uniformly. | M29 |

[Overview](../README.md) · [Bibliography](../references/RELATED_WORK.md) · [Worked check](../verification/check.py)

## How much entanglement can a block catalyst lend?

Why does repeating a good one-pair protocol need an error metric that obeys the triangle inequality? Which metric supplies the correct power of m?

[Starting result](../science/proof.md) · [Solution](../science/many-pairs.md) · [Finite example](../verification/check_many_pairs.py)
