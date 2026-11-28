# Interconnect cost models, run 1: VOID

**Date:** 28 November 2026.
**Governed by:** `designs/design_interconnect_cost_EN.md` version 1 with its
addenda 1 and 2, all registered earlier the same day and before any cost was
computed.

**Outcome: the run is void at every register size.** Between 72 and 87 of the
non-degenerate cells in every model and at every size were excluded as
ambiguous by rule D — a share between 0.72 and 0.91 against a registered bar of
one cell in five. Section 5 of the note fixed that consequence in advance:

> If more than one cell in five is ambiguous at any size, that size is reported
> **not evaluable** rather than measured on what survives.

**No hypothesis of this study is supported or refuted by this run.** H1, H2, H3
and H4 are all reported not evaluable, and the closed form of
`design_hypercube_global_qubits_EN.md` stands exactly as it stood this morning:
proved on a hypercube, untested anywhere else.

The four verification gates all passed before the run, so the fault is not in
the models. Gate 1 reproduced the published closed form on 378 cells with zero
deviations and corrected M2's closed form likewise; gate 2 agreed with a
gate-by-gate evaluation that enumerates the slot assignments instead of using
the closed form; gate 3 found the three control families flat; gate 4 confirmed
the tie set against the full enumeration. **The instrument that failed is
rule D.**

---

## 1 What rule D says, and what it does

Section 5 of the note:

> **Rule D.** Let *T* be the set of subsets of size g attaining the minimum
> (weighted) degree sum. If |*T*| = 1 the rule's choice is that set. If
> |*T*| > 1, take the members of *T* of minimum cost under the model being
> evaluated; if that is still not unique, the cell is **ambiguous** —
> excluded, counted, and reported with its reason.

Of the 2,655 ambiguity reports in this run, every one falls into one of two
shapes, and the printout counts them:

| shape | count |
|---|---|
| every minimum-charge subset ties on the cost | 1,688 |
| several but not all minimum-charge subsets tie at the cheapest cost | 967 |

**In both shapes the tied candidates have equal cost.** That is what "tie"
means here. So in all 2,655 cells, the cost of following the rule is a single
determined number, and rule D excluded the cell anyway.

## 2 Why the first shape was certain to happen, and should have been foreseen

For a separable model the cost of a set is the sum of its charges. *T* is
defined as the sets of minimum charge sum. **So every member of *T* has the
same cost by construction, and the tie-break can never resolve anything.**
Under M1 and M3 the condition is not a measurement of anything: it fires
whenever the charge sequence has a tie at the selection threshold, which on the
published topologies is most of the time.

That is a statement about the rule and the model, derivable without running
anything, and it was derivable yesterday. It was not derived. Addendum 1 of
this morning carried out the algebra of the cost models and found three errors
in them; it did not carry out the algebra of the rule that reads them.

## 3 The defect, stated once

Rule D's exclusion criterion asks whether the rule's **chosen set** is unique.
The quantity this study measures is the rule's **cost**. Those are different
questions, and rule D answers the one that was not asked.

A non-unique set among candidates of equal cost leaves the measurement fully
determined: whichever tied set a scheduler takes, it pays the same. The cell is
not ambiguous in any sense that matters to the loss being measured. What a
genuine ambiguity would look like — a tie-break that changes the cost — is
possible in principle and did not occur once in this run.

## 4 What stands and what does not

**Stands:** the four cost models as corrected by addendum 1; the verification
gates and their results; the instance set of addendum 2; the degeneracy rule and
its finding that the QFT, the QAOA layer and the CNOT ladder are flat under M1,
M2 and M3, while the CNOT ladder is not flat under M4 in seven of nine cells;
the relabelling gate, which did not fire anywhere.

**Does not stand:** every figure bearing on H1 to H4. The store
`interconnect_cost_store_run1_void.json` and the printout
`interconnect_cost_run1_void_output.txt` are committed beside this note so that
the void run is inspectable, and they are labelled void in their names so that
no later reader can mistake them for the measurement.

## 5 What happens next, and the thing a later reader should check

A repair to rule D is declared in addendum 3 and a second run is governed by it.
**That addendum was written after this run, so it was written in knowledge of
what this run would have shown had rule D not excluded the cells**, and that
knowledge is stated there rather than left to be discovered. A reader who wants
to judge the repair should judge it on the argument of section 3 above, which
refers to no figure, and should hold it against what addendum 3 discloses.
