# Borrowing entanglement from independent blocks

**How large must independently prepared blocks be to supply a Bell pair and nearly return the entire borrowed state?** With N qubits per party and at most B per party in each pure block, the optimal joint infidelity is Θ(1/(NB)).

| Preparation | Best order of joint infidelity |
|---|---|
| Independent qubit pairs | 1/N |
| Blocks of size about √N | 1/N^(3/2) |
| One unrestricted block | 1/N² |

The parties can act jointly across their local blocks and exchange unrestricted classical messages. Three blocks smooth a distribution of entanglement ranks. A deterministic local protocol shifts the total rank label by two levels while leaving most of its superposition intact. B constrains preparation, with no bound on local circuit depth.

## Read the argument

- [A block constraint on the initial pure state](science/model.md)
- [A coherent two-level shift](science/proof.md)
- [Learning guide and 30 milestones](learning/README.md)
- [Related work and bibliography](references/RELATED_WORK.md)
- [Reading routes for language models](llms.txt)

## Reproduce the example

Use Python 3.10 or later. From the repository root run

~~~sh
python3 verification/check.py
~~~

At b=8 and K=16 the one-step shift would expand rank by 256/255 at s=64. The two-step construction gives scaled loss Kb² times infidelity about 4.73. Exact integer ranks and numerical overlaps check the construction, while the lower bound concerns all deterministic LOCC protocols.

## How much entanglement can a block catalyst lend?

For m borrowed Bell pairs with 1 ≤ m ≤ N the negative log of optimal joint fidelity has order m²/(NB), giving both the vanishing-error boundary and exponential decay above it.

[Proof and scope](science/many-pairs.md) · [Reproduce the calculation](verification/README.md#many-pairs)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
