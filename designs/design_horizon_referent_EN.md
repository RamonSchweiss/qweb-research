# Design note: which cost, if any, the planning horizon bounds

**Date:** 16 December 2026.
**Status:** registered before the measurement it governs. Version 1.
**Objective:** TO-03, under §1 of the research protocol of 8 December 2026 —
*test corresponding operating conditions and limits without assuming one cost
proxy captures the whole system.*

**The question.** The planning horizon is measured on the mutual information
across a cut. It is a proxy. This note declares, in advance, which costs it is
to be tested against and what would count as its bounding one of them.

**Why this is deposited now, before the grid.** Measurements against two of the
candidate costs **already exist**. Choosing the referent after looking at them
is choosing the one that agrees, and no later statement of method repairs that.
The referents, the tests and the invalidating conditions are therefore fixed
here. The grid is the one remaining item and is deposited in a dated addendum
before execution, as addendum 1 to `design_migration_cost_EN.md` was for its
tolerances.

---

## 1 What is already measured, and is therefore not registered here

**The proxy itself.** The horizon spans about 8 to about 110 concurrent gate
rounds — a factor of seventeen — across circuits with the same qubit count and
the same edge count. That figure stands; `partition_topology.py` corrects
`partition_information.py` and `partition_robustness.py`, and where they
disagree the later measurement holds.

**Two disagreements, both in the same direction.** On remote gate invocations,
the gate-based cut does not move at all in QAOA, and following the information
cut costs more remote gates rather than fewer. On Schmidt dimension, the first
cut lasts far longer than the horizon says and keeping it costs a few per cent.

**Five withdrawn distances.** Every conversion of the horizon into a
permissible separation — 70 m, a few hundred metres, 1 km, 1.8 km, 2 km — is
withdrawn in §06 of *What an Architecture Pays For*. The horizon survived; the
conversion did not. Nothing here reopens them.

These are the reason the question is worth asking. None of them is re-derived
below, and none of them decides it.

## 2 The declared referent costs

Two, named now and not added to afterwards.

**C1 — remote gate invocations**, the cost paid when a circuit is executed in
the distributed model. Unit: invocations. Operational definition: the number of
gate applications crossing the declared cut, counted per layer.

**C2 — Schmidt dimension across the cut**, the cost paid when a circuit is
simulated. Unit: the dimension itself, reported per layer.

Both are costs actually paid, both are defined per layer as the horizon is, and
both already have a measuring apparatus in the repository.

### 2.1 Declared excluded referents, with their reasons

**Ebits — excluded as not independent of C1.** In the distributed model a
remote gate is paid for in entanglement. Counting ebits beside remote gate
invocations would count one crossing twice and would make agreement with the
proxy look like two confirmations where there is one.

**Migration — excluded as not co-measurable.** It is defined between two
balanced bipartitions of a static interaction graph, with no layer structure,
while the horizon is defined over layers. There is no common object on which
both could be read. This is an exclusion for want of a shared measurement and
**not a judgement that migration is unimportant**; it carries the only figure
the ledger's fifth line has.

## 3 Two tests, which are not collapsed

A proxy can bound a cost without predicting it, and can predict it without
bounding it. These are different properties and are tested separately.

**Test B — the bound.** For a referent cost C, the horizon bounds C if, **on
every circuit in the declared grid**, the layer at which the C-optimal cut
first changes is not earlier than the horizon. The claim is conservative: the
horizon may understate how long a partition stays good, and may not overstate
it. **A single circuit on which the C-optimal cut changes before the horizon
refutes the bound for that C**, and is reported as such rather than as a
tendency.

**Test P — the prediction.** Across circuits, the horizon and the layer at
which the C-optimal cut first changes move together. This is a statement about
covariation and is subject to the resolution rule of §4.

The two outcomes are reported separately and in these words:

| Test B | Test P | Reading |
|---|---|---|
| passes | passes | The horizon bounds C and tracks it. |
| passes | fails | The horizon bounds C conservatively but carries no information about how long beyond it the cut survives. |
| fails | passes | The horizon tracks C but is not a bound; any claim resting on it as a limit is withdrawn for that C. |
| fails | fails | The horizon says nothing about C. **This does not establish that it says nothing about any cost.** |

**The last row is the one most easily overstated**, and it is written out here
rather than left to the reporting.

## 4 The resolution rule

The one registered in `design_resolution_limit_EN.md`.

- **T1, granularity:** the registered resolution of a layer count is **one
  layer**, g = 1. A difference is expressible when |d| ≥ g.
- **T2, sampling:** a 95 per cent two-sided percentile bootstrap, B = 2000,
  over the declared unit, excluding zero.
- **The declared unit is the circuit instance** — one generated graph with one
  seed — and it is declared here, before execution, as §2 of the research
  protocol requires.
- **Not evaluable** below u_min = 5 units, kept strictly apart from
  *unresolved*.

Both T1 and T2 must pass for a difference to count as resolved. Test B is not
subject to them: it is a universal statement over the grid and is refuted by a
single counterexample, not by a statistic.

## 5 Declared separately reported subsets

**Per family, never pooled.** Every figure is reported per circuit family and a
pooled figure only beside them. Pooling across families is a declared error in
this programme: §02 of the published article records a Simpson's paradox
created by pooling symmetric families with their chorded relatives.

**Circuits whose C-optimal cut never changes** within the simulated depth
contribute to test B — they cannot refute it — and are excluded from test P,
because there is no layer to correlate. They are counted and reported, and if
more than one circuit in five is excluded this way at any size, **test P is
reported not evaluable at that size** rather than measured on what survives.

## 6 Invalidating conditions

- **A referent cost read from a heuristic cut** where the exact optimum is
  feasible. Enumeration or an exact solver only; a heuristic optimum used as
  ground truth voids the run.
- **Any conversion of the horizon into a unit other than layers.** The horizon
  is reported in concurrent gate rounds and in nothing else. This is an
  invalidating condition rather than a style rule because §06 of the keystone
  article is what it cost the last time.
- **A referent added, removed or redefined after any result is seen.** The set
  of §2 is closed.
- **Pooling across families in any reported figure** that is not printed beside
  its per-family figures.

## 7 Result-independent stopping condition

To be fixed in a dated addendum **before execution**, and evaluable without
knowing which way anything points: circuit families, register sizes, seeds per
family and size, and simulated depth. No family, size, seed or depth is added
afterwards to settle a borderline case.

**The grid is the only item this note leaves open, and it is the only one that
can be left open without cost.** Deferring the choice of referent would allow
the result to choose it; deferring the grid does not, so long as the addendum
precedes the run and carries its date.

## 8 What this cannot show

Two referent costs. Two execution models, one each. The circuit families of the
declared grid and no others. The horizon as `partition_topology.py` measures
it, and no other definition of a planning horizon.

**It cannot establish that the horizon is a good proxy or a bad one.** It can
establish, for each of two named costs, whether the horizon bounds it, tracks
it, both or neither. A proxy that bounds neither may still bound something not
named here, and **establishing what a proxy does bound is a result, not a
rescue** — provided the referent was declared before the looking, which is what
this note is for.
