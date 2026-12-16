# TO-05 — evidence note

**Objective.** Establish what a re-partition costs when it buys nothing: the
migration price a scheduler pays for re-solving a balanced bipartitioning
problem without preferring the assignment it already holds, under a declared
currency, a declared grid and a declared resolution rule.

**Date:** 16 December 2026.
**Governed by:** `designs/design_migration_cost_EN.md` version 1 of
27 November 2026, with addendum 1 of the same day, registered before the run,
and addendum 2 of the same day, written after it.
**Evidence:** `calculations/migration_cost.py`;
`calculations/migration_cost_store.json` (350 records);
`calculations/migration_cost_output.txt`; `designs/design_resolution_limit_EN.md`
for the verdict rule.

This note states what TO-05 establishes and what it does not. It introduces no
figure that is not in the source record, and it changes none.

---

## 1 What this objective is not

This objective is **not** a claim that re-partitioning is expensive, or that it
is cheap. It measures one thing: the price of **arbitrariness** in choosing
among partitions that are all exactly optimal.

Two statements are therefore excluded from the outset, both declared before the
run rather than discovered after it.

**That an incumbent-preferring tie-break pays zero is arithmetic, not a
finding.** It follows from the definition of the currency and is stated in
section 3 of the note so that it cannot later be reported as a measurement. The
earlier study's A1.4 made exactly that mistake and withdrew the objective as
vacuous.

***M* is not the price of a layer.** Whether the optimal *set* changes between
circuit layers is not established anywhere in this programme. The published
measurement says the optimal cut **cost** is the same at the first and the last
layer and says nothing about the set. This note neither assumes that it moves
nor that it does not.

---

## 2 The declarations the evidence rests on

**The currency.** One ebit per qubit moved between processors. Changing from a
balanced partition *P* to a balanced partition *Q* moves exactly the qubits
whose side differs, so the cost is the Hamming distance between the membership
vectors, minimised over the label symmetry. That distance is even and at least
two whenever *P* ≠ *Q*. The granularity of every quantity below is therefore
**g = 2, declared and never estimated from a sample.** Section 8 makes any
other currency an invalidating condition rather than a variation.

**The object.** Balanced bipartitions of the interaction graph as written, into
two parts, the cut counted as the number of crossing edges. Routing is not in
this note.

**Ground truth.** Exact enumeration of every balanced bipartition, feasible to
n = 20 at 92,378 partitions per graph. **No heuristic result is ever used as
the optimum**, and section 8 makes a violation void the run.

**The primary quantity.** For each graph, *O* is the set of exactly optimal
balanced bipartitions and *D* = |*O*|. **M(G) is the mean pairwise migration
distance within *O*** — the cost per re-solve of not preferring the incumbent.
It is computed by enumeration, with no eigensolver, no random start and nothing
to pin, which is the reason this note can give the ledger a number where the
earlier one could not.

**The unit of analysis, declared before execution: the graph.** Section 7 of
the note states it in those words, and the spread of every quantity is computed
over graphs.

**Pooling across families is itself a declared error.** Section 02 of the
published article records a Simpson's paradox created by pooling symmetric
families with their chorded relatives. Every number is printed per family; a
pooled figure appears only beside them.

**The grid and the stopping condition,** fixed before any run and evaluable
without knowing which way anything points: sizes n = 12, 14, 16, 18, 20, with
n = 10 dropped in advance because four fifths of it fell into the earlier
study's degenerate subset; density m = 1.5 n; the seven families of the
published grid; seeds 0 to 9; twenty cold-route restarts per graph. **That is
350 graphs, and no size, seed, family or restart count is added afterwards to
settle a borderline case.**

**The incumbent, pinned.** Rule E excludes a graph whose Fiedler vector is not
determined, at τ = 1e-6; rule P excludes a graph whose minimum-cut split among
the consistent balanced splits is not unique. Both are defined without
reference to the vertex numbering. Addendum 1, registered before the run,
closes the three things the note had left to the implementation: the tie
tolerance of rule P at **ε = 1e-9**, seven to eight orders of magnitude below
the entries of a normalised Fiedler vector; a ceiling **T_max = 200,000** on
the set of consistent splits, above the whole enumeration at every size here;
and the separation of section 8's relabelling gate into two outcomes — an
incumbent that moves to a different partition **voids the run**, while a
labelling under which rules E and P pin nothing marks the **graph** ambiguous
and lets the run continue.

**The declared degenerate and excluded subsets,** named before the run and
reported separately: graphs with *D* = 1 contribute nothing to the primary
quantity, since no re-partition can move anything; graphs whose incumbent is
already optimal contribute to the primary quantity only; graphs ambiguous under
rule E or rule P are excluded from the heuristic arm and counted, and if more
than one graph in five is excluded that way at any size, **the heuristic arm is
reported not evaluable at that size** rather than measured on what survives.

**The verdict rule,** from `design_resolution_limit_EN.md` and not from the
earlier note's superseded section 6. **T1, granularity:** |d| ≥ g with g = 2.
**T2, sampling:** a 95 per cent percentile bootstrap over the declared unit,
B = 2000, excluding zero. **Both must pass for resolved.** A difference that
agrees with a hypothesis and fails either is reported as unresolved and not as
support. *Bounded* applies where both arms sit within one step of the same
declared bound. *Not evaluable* applies below u_min = 5 units and **is kept
strictly apart from unresolved.**

### 2.1 How the grid fell out

| n | graphs | *D* = 1 | *D* > 1 | ambiguous | incumbent optimal | usable in the heuristic arm |
|---|---|---|---|---|---|---|
| 12 | 70 | 42 | 28 | 3 | 48 | 19 |
| 14 | 70 | 28 | 42 | 5 | 40 | 25 |
| 16 | 70 | 33 | 37 | 10 | 32 | 28 |
| 18 | 70 | 36 | 34 | 2 | 46 | 22 |
| 20 | 70 | 23 | 47 | 5 | 40 | 25 |

**188 of the 350 graphs carry a degenerate optimum** and 162 do not. Twenty-five
graphs were ambiguous — thirteen under rule P because the minimum-cut split was
not unique, twelve under rule E because the eigenvector was not determined. The
highest share at any size is ten of seventy at n = 16, below the one-in-five
bar, so the heuristic arm stayed evaluable everywhere.

### 2.2 Verification, and the gate that had failed once

**No invalidating condition fired.** In particular the relabelling gate never
reported a moved incumbent: on every graph that rules E and P pinned, twenty
seeded permutations returned the same partition. That gate exists because
addendum 5 of `design_cut_degeneracy_EN.md` found the earlier study's incumbent
to be a property of the vertex numbering rather than of the graph. **The repair
held**, and it is the one thing in this note that had already failed once.

---

## 3 The five strands

| Strand | Observed result | Conclusion this supports |
|---|---|---|
| **H1 — the price of arbitrariness** | *M* is at least one granularity step on **every** graph with *D* > 1, at every size — 188 of 188, where the registered form asked for half. Median *M* 3.33, 3.33, 4.71, 3.83, 4.35; maximum 4.67, 6.00, 8.00, 6.67, 6.67. | **Supported, and beyond its registered form.** The migration line of the ledger has its figure: a re-solve that does not prefer the assignment already in place costs a median of **three to five ebits at twelve to twenty qubits, and never less than one swap.** Against zero for an incumbent-preferring tie-break, which is arithmetic. |
| **H2 — size dependence** | Median *M* rises from 3.33 at n = 12 to 4.35 at n = 20, a difference of **+1.02 with a 95 per cent interval of [+0.40, +2.33]**. | **Unresolved.** The interval excludes zero, so T2 passes; the difference is below one granularity step, so T1 fails. Statistically distinguishable, below the registered resolution, and **not evidence of equivalence.** The direction is present at every intermediate size. A larger grid may resolve it; this one does not, and the grid is not extended to find out. |
| **H3 — family ordering** | The ordering of the families by *M* moves across sizes. On the three families that qualify at every size, the whole spread of the medians is 0.93, 0.53, 0.96, 0.38 and 0.25 ebits. | **Not evaluable, and mis-specified.** See §3.2. The printed `FAILS` of section 4 of the run is superseded by addendum 2. |
| **H4 — warm against cold, unconditional** | Over every usable graph, charging each route the migration it still owes if it does not land on the optimum: d = +0.42, +0.40, +0.57, +0.18, +1.28 at n = 12 to 20, on 19, 25, 28, 22 and 25 units. | **Unresolved at every size.** The warm route is cheaper in direction at all five sizes and the difference never reaches one swap. |
| **H5 — warm against cold, conditioned** | Conditioned on both routes reaching the optimum, as the earlier note's A2.3 was: d runs from +0.62 to +1.52 on 13, 17, 19, 13 and 21 units. | **Unresolved at every size**, and registered separately so that it can never be read as the same measurement as H4. See §3.3, which is why the separation matters. |

### 3.1 The structural feature that explains the difference

In TO-04 the feature was separability. Here it is **the granularity of the
currency itself.**

Every quantity in this study that resolved did so because its effect is larger
than one swap, and every quantity that failed to resolve did so because its
effect is smaller than one swap. H1's effect is three to five ebits; H2's is
1.02; H4's runs from 0.18 to 1.28; H5's from 0.62 to 1.52. The dividing line is
not the hypothesis and not the sample size — **it is the floor of two.**

That floor is not a limitation of the measurement. It is a property of the
thing measured: qubits move in swaps, and half an ebit is not a thing anyone
can pay. A larger grid narrows the intervals of H2, H4 and H5 but moves none of
them above the floor, because the floor is not where the noise is. **Resolving
them needs a currency with finer structure, not more graphs** — and that would
be a different registration, because section 8 makes a changed currency an
invalidating condition.

### 3.2 Why H3 is mis-specified and not refuted

H3 asked whether the ordering of the families by *M* is the same at every size.
The run says the ordering moves, and that answer carries no information. Two
defects, both visible in the note before the run and neither caught.

**The first is the one that matters.** H3 compares an ordering without
requiring that the ordering be *resolvable*. The resolution rule of section 7
is applied to every other quantity in the note and not to this one. The whole
spread of the medians, on the three families present at every size, is below
the granularity step of two at every size: 0.93, 0.53, 0.96, 0.38 and 0.25
ebits. The ordering that "moves" at n = 20 moves by 0.25 ebits. **At the
resolution of the currency those families have the same *M*,** and asking which
is larger asks a question the unit cannot answer.

**The second is smaller.** The note says "the four families that contribute at
least five graphs" without saying what to do when that set differs between
sizes. It did differ — five, six, five, four and six families qualified, with
only three common to all.

**No replacement hypothesis is registered from the same data.** Whether *M*
depends on the family is a question for a grid designed to resolve differences
of this size, and that is a separate registration.

### 3.3 The conditioning, and why H4 and H5 were registered apart

H5 is consistently larger than H4 at every size. **That is what a selection
effect looks like.** Conditioning on both routes reaching the optimum removes
the graphs where the warm route owes a further migration, and those are the
expensive ones.

The earlier note's A2.3 reported only the conditioned figure. It would have
been reporting the flattering half. Registering the two separately, with H4
charged over every usable graph rather than over those where both routes
arrive, is the repair — and the agreement between a conditioned and an
unconditioned comparison is informative in a way that a single conditioned one
is not.

### 3.4 One enumeration result, recorded beside the strands

**The share of graphs with a unique optimum falls as the register grows**, from
42 of 70 at n = 12 to 23 of 70 at n = 20. Degeneracy is not a curiosity of
small registers.

This is an enumeration and not a test, and it is recorded here so that it is
not later reported as a finding of one. It is also **not** the quantity of the
open question on selection variability, which asks how often an optimiser
*selects* a different optimal member as size grows. These are different
quantities. What this one establishes is the precondition: the room for a
selection to differ is widening.

---

## 4 What this objective does not establish

Two parts only. Balanced bipartitions only. One density. The interaction graph
as written, so nothing here says anything about what routing does. Registers
above n = 20 are outside the enumeration ceiling and outside this note.

**One heuristic family.** Every statement in the heuristic arm is about spectral
bisection with pairwise refinement and about no other partitioner. METIS and
KaHyPar are not tested.

**The oracle is assumed and not counted**, as everywhere in this programme.

And the limit on the positive half, which is the one most easily overstated:
**H1 holding does not establish that a scheduler should prefer its incumbent.**
It establishes that a scheduler which does not prefer it pays three to five
ebits per re-solve on this grid. Whether that is worth avoiding depends on how
often a re-solve happens and on what else the incumbent costs to keep, and
neither is measured here.

---

## 5 Record

| Field | Value |
|---|---|
| **Research verdict** | **Separated** for H1: *M* is resolved above the registered floor at every size, on all 188 graphs that carry the quantity. **Unresolved** for H2, H4 and H5. **Not evaluable** for H3. No strand is bounded. |
| **Experiment / process status** | **Valid.** No invalidating condition fired. The relabelling gate reported no moved incumbent under twenty seeded permutations per pinned graph; no heuristic result was used as ground truth; the balance assertion did not fire; the ambiguous share stayed below the one-in-five bar at every size. |
| **Hypothesis status** | H1 **supported**, and beyond its registered form — the registered claim was half the graphs, the observation is all of them. H2 **unresolved**. H4 and H5 **unresolved**. H3 **mis-specified**, which is not one of the four registered values; see §5.2. |
| **Claim provenance** | **Registered.** The note of 27 November 2026 carries addendum 1 of the same day, deposited **before** the run, and addendum 2 of the same day, written after it. The original text of both the note and addendum 1 stands unedited. The run was reported to the collaboration as still pending on 9 and 11 December 2026 and corrected on 15 December 2026; no figure, verdict or hypothesis status is affected by that correction. |

### 5.1 Mis-specified registered items, kept visible

One item in this study was declared before the arithmetic that governs it was
done: **H3, which compares an ordering without requiring the ordering to be
resolvable**, and which names a set of four families that does not stay the same
across sizes. It was caught by the machinery rather than by inspection, and it
is recorded rather than hidden.

This is the fourth mis-specified registered item in this programme in three
weeks, and the first in a note written specifically to avoid the previous one's
faults. The pattern is worth stating plainly: **the errors are in the
scaffolding and not in the measurements.** Pre-registration does not remove
them. It fixes the date on which they become visible, which is the whole of its
value, and is also why the count is four rather than zero.

### 5.2 A gap in the status vocabulary, raised here because this note needs it

The four registered values for hypothesis status — *supported*, *not
supported*, *unresolved*, *not tested* — have **no term for a hypothesis that
was never in a state to be answered.** H3 is not *not supported*, because it was
never well posed; it is not *not tested*, because it was tested and the test
returned an answer that carries no information; and *unresolved* belongs to the
research verdict and already has a precise meaning under the resolution rule,
which H3 does not meet in the way H2 does.

**A fifth value, *mis-specified*, is proposed**, with four instances in this
programme behind it rather than one. Until it is agreed, H3 is recorded here
under its own name with this paragraph attached, rather than forced into a
value that would misdescribe it.
