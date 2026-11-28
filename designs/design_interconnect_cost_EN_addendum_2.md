# Addendum 2 to design_interconnect_cost_EN.md

**Date:** 28 November 2026, after addendum 1 and before the run.
**Status:** registered. No cost model has been evaluated on any subset of this
study, no store or printout exists, and the decision below was taken on the
scope question addendum 1 left open in its section 9 — not on any figure,
because there is none.

**What it settles.** Addendum 1 measured the charge vectors of the declared
circuits and found three of the five flat, which leaves the ripple-carry adder
as the only family in the separable group on which a loss can be measured. One
circuit per register size is three cells per size, below the five-unit floor of
`design_resolution_limit_EN.md`, so H3 was not evaluable. This addendum widens
the instance set so that it is.

---

## 1 The family added

**The published oriented-CNOT family of the hypercube study**, unchanged in
every respect:

- instances from `partition_topology.make_graph` over the seven published
  topologies — random, ring, path, regular, scale-free, community, grid;
- density 1.5, so m = round(1.5·n) edges, as published;
- seeds 0, 1, 2, the published seed set;
- one CNOT per edge, oriented from the lower vertex index to the higher, which
  is the orientation rule of addendum 1 of the hypercube note;
- one rotation per qubit, the mixer, as in that family.

That is 21 instances per register size, so H3 has 63 cells per size against a
floor of five. **Nothing about the family is new**: it is the generator, the
density, the seed set, the orientation rule and the gate structure of the study
whose closed form this note exists to test. Only the register sizes differ,
because they are this note's sizes and were fixed in version 1.

## 2 Why this family rather than a variation of the adder

Varying the adder over its operand width was the alternative. It was not taken.
A narrower adder in the same register leaves idle qubits, an idle qubit carries
charge zero, and a set of charge-zero qubits is exactly the tie that rule D must
report as ambiguous. The repair would have manufactured the defect it was meant
to avoid.

The published family has the opposite property, and it is the stronger reason
for choosing it: **the separable group now contains the family the closed form
was actually proved for.** A breaker tested on the proof's own instance set is a
more direct test than one tested on a circuit the proof never saw.

## 3 What was considered and not done

By symmetry, the published XX+YY family could be added to the exchange group for
the same reason. **It is not added.** The exchange group already clears the floor
on the random circuit at depth 8 — ten seeds and three values of g give thirty
cells per size — so there is no gap to repair there, and no widening of the
exchange group was decided. It is recorded here so that the asymmetry is on
purpose and visible, and so that nobody later reads the absence as an oversight.

## 4 What this addendum does not change

Not the cost models as corrected by addendum 1, not M1, not the register sizes,
not the values of g, not the seeds of any family already declared, not
enumeration as the only ground truth, not rule D, not the invariance gate, not
the one-in-five ambiguity bar, not the degeneracy rule of addendum 1 section 5,
not the verification gate of its section 8, not the prohibition on fitted
weights, and not section 8 of version 1 on what cannot be shown.

**The hypotheses are unchanged in wording and in direction.** H3 is now
evaluable; whether it holds is what the run says.

## 5 The instance set, complete

| family | group | instances per size | role |
|---|---|---|---|
| QFT | separable | 1 | control, flat by construction |
| QAOA layer, 3-regular | separable | 10 | control, flat by construction |
| HEA, CNOT ladder | separable | 1 | control, flat by construction |
| ripple-carry adder | separable | 1 | measured; the published case study's circuit |
| oriented CNOT, published topologies | separable | 21 | measured; the proof's own instance set |
| random circuit, depth 8 | exchange | 10 | measured |

Forty-four instances per register size, three sizes, three values of g.
