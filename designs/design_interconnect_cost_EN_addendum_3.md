# Addendum 3 to design_interconnect_cost_EN.md

**Date:** 28 November 2026, **after run 1 and in knowledge of what it would have
shown.** Section 1 states that knowledge in full before anything else, because
a reader cannot judge this repair without it.

**Status:** proposed repair to rule D, governing a second run that has not been
made. Run 1 is void by its own bar and is reported as void in
`interconnect_cost_run1_void.md`.

---

## 1 Disclosure: what run 1 would have shown

Before rule D's exclusions were applied, a first printout was produced that
read the hypotheses off the cells rule D had left. **Those figures are not
results and are not claimed as any**, but I saw them, so they are recorded here
rather than withheld:

- H1 held on all 39 surviving cells, under all three values of w_inter, with a
  worst loss of zero.
- H2 was resolved at n = 16 (6 misses in 15 cells, median loss 1.50, mean 1.67,
  interval [+1.17, +2.33]) and at n = 20 (6 of 13, median 1.00, mean 1.33,
  [+1.00, +1.67]); at n = 24 it fell below the five-unit floor (2 of 10).
- H3 showed no miss at all in 12, 6 and 4 surviving cells, so it would have been
  reported as failing where it was evaluable at all.
- H4 held on all four printed models.

**The repair below therefore has to be judged on the argument of section 3 of
the void-run report, which refers to no figure, and not on my word that it was
not chosen for its effect.** Section 4 states openly which way it moves each of
those numbers, so that the two can be compared.

## 2 The defect

Rule D excludes a cell when the minimum-cost member of *T*, the set of
minimum-charge subsets, is not unique. In all 2,655 exclusions of run 1 the
tied candidates had **equal** cost, so the cost of following the rule was a
single determined number in every one of them. For a separable model the
condition could not have behaved otherwise: *T* is defined by minimum charge
sum, so under M1 and M3 every member of *T* costs the same and the tie-break
can never resolve anything.

Rule D asks whether the rule's chosen **set** is unique. The study measures the
rule's **cost**. It answers the question that was not asked.

## 3 Rule D′, which replaces it

**Rule D′.** Let *T* be the set of subsets of size g attaining the minimum
(weighted) charge sum. The rule selects *T* and nothing finer; it is not given a
look at the cost function to break its own ties. Two losses are therefore
reported for every cell:

    optimistic loss  = min over T of cost − optimum
    pessimistic loss = max over T of cost − optimum

**No cell is excluded for a tie.** The two numbers bracket what a scheduler
following the rule pays, and the bracket is the honest report of a rule that
does not determine a unique set.

**Which loss each hypothesis is read on is fixed here, and in both cases it is
the reading that is harder on the claim:**

- An **exactness** claim — H1, that the rule is cost-optimal — is read on the
  **pessimistic** loss. The rule is optimal in a cell only if *every* tied
  choice attains the optimum. A claim of exactness that survives only a
  favourable tie-break is not a claim of exactness.
- A **failure** claim — H2 and H3, that a model breaks the rule — is read on the
  **optimistic** loss. The rule fails in a cell only if *even its best tied
  choice* loses. A breaker credited for a bad tie-break has not broken anything.

Rule D′ is thus strictly more demanding than rule D in both directions. It
cannot make either kind of claim easier to establish than the original rule
would have, which is the property that makes a post-hoc repair admissible at
all.

**One class is still set apart.** A cell in which *T* is the whole subset space
— that is, the charge vector is flat, so the rule selects nothing — is reported
**indifferent**. It enters no hypothesis, is counted, and is listed with its
family, because a statement about the optimality of a rule that makes no
selection is not false but empty. The one-in-five bar of section 5 applies to
indifferent cells, which is now the only thing that can trigger it.

## 4 Which way this moves the numbers of section 1, stated in advance

Honesty about a repair written after a run requires saying what it does before
it is run, so:

- **H1 gains cells and will almost certainly still hold.** Under M3 the cost is
  the charge sum, and every member of *T* minimises the charge sum, so every
  tied choice is optimal and the pessimistic loss is zero. H1 becomes near
  tautological under M3 — which is what addendum 1 section 3 already said when
  it derived M3's separability, and is why H1 was described there as a check on
  the implementation as much as a claim.
- **H2 gains a great many cells and the losses will be smaller**, because the
  optimistic loss is at most the loss rule D reported. If H2 still resolves, it
  resolves on a weaker and better-founded measurement than section 1's.
- **H3 gains cells and may change direction**, because a flat-charge separable
  family under M4 now reports a pessimistic spread instead of being excluded —
  but H3 is read on the optimistic loss, so the change is not in its favour.
- **The CNOT ladder under M4 becomes indifferent rather than ambiguous** in the
  seven of nine cells where it is not degenerate.

If the second run contradicts any of these expectations, that is worth more
attention than if it confirms them, and it will be reported as such.

## 5 What is unchanged

The four cost models as corrected by addendum 1; the instance set of addendum 2;
the sizes, the values of g and the seeds; enumeration as the only ground truth;
the relabelling gate and its voiding condition; the degeneracy rule; the
verification gate; the granularity of one unit and the five-unit floor; the
prohibition on fitted weights; and section 8 of version 1 on what cannot be
shown.

**The hypotheses are unchanged in wording and in direction.** Only which of two
losses each is read on is new, and that is fixed above before the run.

## 6 Run 1 is not re-used

The second run recomputes everything from the circuits. No figure, store or
intermediate from run 1 enters it, and run 1's artefacts keep `run1_void` in
their names so that the two can never be read as one measurement.
