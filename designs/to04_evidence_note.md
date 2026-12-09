# TO-04 — evidence note

**Objective.** Establish the operating conditions and structural boundaries of
the lowest-charge rule under declared interconnect-cost models, including
tiering, adjacency and pairing-credit conditions.

**Date:** 9 December 2026.
**Governed by:** `designs/design_interconnect_cost_EN.md` version 1 with
addenda 1, 2 and 3.
**Evidence:** `designs/interconnect_cost_result.md` of 28 November 2026 with
its addendum of 9 December 2026; `calculations/interconnect_cost.py`;
`interconnect_cost_store.json` (396 records); `interconnect_cost_output.txt`.

This note states what TO-04 establishes and what it does not. It introduces no
figure that is not in the source record, and it changes none.

---

## 1 What this objective is not

This objective is **not** written as a general endorsement or rejection of the
lowest-charge rule. A rule is not true or false; it holds or fails under
declared conditions.

What is established is **where the rule holds, where it fails, and which
structural feature explains the difference.** Every conclusion below is bound
to the declared models, the declared grid and the declared read conventions.
None of them is a statement about machines.

---

## 2 The declarations the evidence rests on

**The models.** M1 is the reference hypercube hop model, separable. M2 charges
volume and not distance, so a two-global exchange pays once rather than twice;
it is **not** separable. M3 is two-tier with one weighted hop per dimension and
the slot assignment taken as the scheduler's minimum; separable. M4 is M3 with
a fusion credit for a charging gate whose both qubits sit in intra-node slots;
not separable. Their exact forms are in the source record and in the printout.

**The grid.** 396 cells per model–parameter combination, over register sizes
n = 16, 20, 24. Eleven combinations: M1, M2, M3 at w_inter = 4, 10, 25, and M4
at the six (w_inter, λ) pairs. Of 396 cells, 108 do not carry a measurement:
under M1, M2 and M3 all 108 are degenerate; under M4, 101 are degenerate and 7
are **indifferent**, the charge vector being flat so that the rule selects
nothing. **288 cells per combination are measured**, and 288 × 11 = 3,168
measured cells in all.

**Degeneracy and indifference are not the same thing**, and neither is a
failure. Degeneracy is addendum 1 section 5; indifference is addendum 3
section 3. The three degenerate families — the QFT, the QAOA layer and the
CNOT ladder — are flat by construction and were kept as controls.

**The read conventions, declared before the run.** H1 is read on the
**pessimistic** loss: a cell counts as optimal only if *every* tied member of
the rule's selection T attains the optimum. H2 and H3 are read on the
**optimistic** loss: a cell counts as broken only if *even the best* tied
member loses. The asymmetry is deliberate. It makes a claim of optimality hard
to earn and a claim of breakage hard to earn, in that order.

**Ties.** The rule's selection T is a single subset in 429 of the 3,168
measured cells. Where T is not the whole set its median size is 15 and its
largest is 11,440. Rule D of version 1 excluded any cell where T was not
unique; addendum 3 replaces it with rule D′, which reports a bracket instead
of excluding. Verdicts follow `design_resolution_limit_EN.md` with a
granularity of one unit and a floor of five units, and **`not evaluable` is
kept strictly apart from `unresolved`.**

**Verification, all passed before the run.** M1 reproduced the published closed
form on 378 cells with zero deviations. Corrected M2 reproduced its own. A
separately written gate-by-gate evaluation, enumerating the intra-node slot
assignments instead of using the closed form, agreed with M3 and M4 on every
sampled subset. The three control families came out flat. The tie set agreed
with the full enumeration. **The relabelling gate never fired**, at any size,
value of g, family or model.

---

## 3 The four strands

| Strand | Observed result | Conclusion this supports |
|---|---|---|
| **H1 — tiering** | The rule is exactly optimal on **all 864 declared cells** — 288 measured cells at each of w_inter = 4, 10 and 25 — with worst loss 0 everywhere, read pessimistically. | **Bounded support within the declared grid.** Not a universal guarantee. A bandwidth hierarchy does not ruin a degree rule; what changes is only which chosen qubits sit on the fast links. |
| **H2 — adjacency** | Under M2 the rule loses in 10 of 30 cells at n = 16, 16 of 30 at n = 20, 8 of 30 at n = 24. Median loss 1.50, 1.00, 1.00 communicating gates; 95 % intervals [+1.20, +2.00], [+1.19, +2.00], [+1.00, +1.38]. **Resolved at every register size.** | **A bounded structural failure.** Under M2 the cost is the charge sum minus the number of exchange gates with both qubits in the chosen set, so global qubits adjacent to one another are cheaper than the same charges scattered apart. The rule does not know this, because **it reads charges and not adjacency.** |
| **H3 — pairing credit** | **Zero cells of 66 show a loss**, at every size and for every one of the six (w_inter, λ) pairs. A direct probe over **985,248 pair choices** found that λ never once moved the choice to a pair with a different charge sum. | **Bounded by the tested grid, and the bound is arithmetic.** For the credit to pull the choice away from the minimum-charge set it must clear λ·(difference in charging-gate counts) > (w_inter − 1)·(difference in charge sum). The smallest non-zero gap in a charge sum is 1.0, the smallest w_inter is 4, the largest λ is 0.5 — so the credit must differ by more than **(4 − 1)/0.5 = 6** charging gates. The largest number of charging gates on any single pair in any declared circuit is **6**, in the adder. The largest conceivable credit difference therefore **exactly reaches the threshold and cannot cross it.** |
| **H4 — arbitrary choice** | Mean excess of a random choice over the optimum, in units, at g = 4 / 8 / 12: M1 5.96 / 9.18 / 9.32; M2 5.89 / 9.15 / 9.17; M3 at w_inter = 10 22.81 / 54.26 / 66.49; M4 at w_inter = 10, λ = 0.5 22.92 / 54.39 / 66.64. Holds under every model. | **Registered as a statement about the spread between a good and an arbitrary choice, and about no model.** Nothing further is drawn from it. The practical reading is narrow: at 4096 nodes on a tiered network an arbitrary choice of global qubits costs some 66 units more than the best one. |

### 3.1 The structural feature that explains the difference

**Separability.** Where every charge falls on a single qubit, the cost of a set
is the sum of its members' charges, the rule attains the optimum, and there is
nothing to search. Tiering preserves that: addendum 1 section 3 derived, before
the run, that once a two-dimensional exchange is charged one weighted hop per
dimension, M3 is separable. The H1 measurement is therefore **a check on the
implementation rather than news, and that was said before the run rather than
after it.**

What breaks the rule is not distance and not bandwidth. It is **a gate that
charges two global qubits at once** — the first model that stops charging twice
for a two-hop exchange, which is what any network with roughly uniform
bisection bandwidth does. A charge-only proxy cannot see that interaction,
because the interaction is between members of the chosen set and not a property
of any member.

### 3.2 H3 is a fact about the grid, not about fusion

H3 was registered to break the rule and did not. Section 4 of version 1
required that a failure to break be reportable as a result rather than as a
failed hypothesis, so it is reported as one.

λ and w_inter were declared in version 1 **before its algebra was carried
out**, and that grid cannot produce the effect it was registered to test. The
grid is not changed here. **A study of fusion needs λ·q_max > w_inter − 1
declared in advance, and that is a different note** — predeclared, with its
threshold condition and its actual network cost ratio fixed before any
measurement, and not folded back into this interpretation.

---

## 4 What this objective does not establish

Every figure above is a figure about a model. There is no contention here, no
overlap of communication with computation, no byte-level state encoding, one
topology family per model and no routing.

**Whether the rule saves wall-clock time on 4096 nodes is not settled and is
not claimed.** The published 50-qubit run cut an adder from 1996 to 1193
seconds by swapping two registers and left the systematic choice open. This
objective says what a charge rule is worth in four cost models and says nothing
about what it is worth on a machine.

And the limit on the positive half: **H1 holding and H3 failing does not mean
the rule works on real machines.** It means that of the models examined here,
only one broke it — and that the one built to break it was built out of
parameters that could not.

---

## 5 Record

| Field | Value |
|---|---|
| **Research verdict** | **Bounded** for all four strands. No strand is separated, unresolved or not evaluable. |
| **Experiment / process status** | **Valid** for run 2. Run 1 is **void** by the ambiguity bar of section 5 and is reported separately in `designs/interconnect_cost_run1_void.md`, with its store and printout kept under names carrying `run1_void`. Nothing from run 1 is reused. |
| **Hypothesis status** | H1 **supported** within the declared grid. H2 **supported**: the rule does fail under the adjacency-sensitive condition. H3 **not supported**: the registered breaker did not break it. H4 **supported** at its registered scope. |
| **Claim provenance** | **Registered.** The source record of 28 November 2026 carries an appended, dated addendum of 9 December 2026 which names three counting bases it had left implicit; no figure, verdict or hypothesis status changed. |

### 5.1 Mis-specified registered items, kept visible

Three items in this study were declared before the arithmetic that governs them
was done, and all three were caught by the machinery rather than by inspection:

1. **M2's inverted physics**, corrected in addendum 1 section 2. The inversion
   of version 1's expectation was registered **before any cost was computed**.
2. **Rule D's wrong question**, replaced by rule D′ in addendum 3. Rule D
   excluded a cell whenever the rule's chosen set was not unique; in all 2,655
   exclusions the tied candidates had equal cost, so the rule's cost was
   determined throughout. Addendum 3 was written after the void run 1 and in
   knowledge of its figures, and discloses that in its section 1.
3. **The λ grid of H3**, which could not produce the effect it was registered
   to test.

These are recorded, not hidden. A corrected method governs the registered
execution; the correction does not replace the earlier record and does not
change the registered question after the fact.
