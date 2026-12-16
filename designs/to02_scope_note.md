# TO-02 — scope note

**Objective, as registered in §1 of the research protocol of 8 December 2026:**
*Examine the relevant information and decision conditions under the declared
execution model.*

**Date:** 16 December 2026.
**What this is:** a scope note. It fixes what the objective asks, what already
binds it, and what it must not assume. **It declares no grid, no hypothesis and
no measurement**, and it is therefore not a registered protocol. §4 of the
research note says why: see §5 below.

---

## 1 What the objective asks

Which information is relevant to a decision about distributing or reorganising
a computation, and under what conditions does having that information change
the decision.

**"Relevant" has a price attached, and that is not a refinement but the
objective's own content.** The leading question of the programme is not whether
information improves a decision but whether it improves it *enough to justify
the full cost of acquiring, communicating, refreshing and acting on it.* §4 of
the research note makes this binding for TO-01 to TO-03: the cost of an
information strategy is not limited to the intervention it recommends. It
includes obtaining, distributing, refreshing, validating and communicating the
information the decision rests on.

So the question TO-02 answers is not *does this information change the choice*
but **does it change the choice by more than it costs to hold.**

## 2 What already binds it, and why the answer is architecture-indexed

Three results on record constrain the objective before it declares anything.

**In the amplitude-distributed model the state has no say.** The circuit's
degree sequence decides which qubits should be global, and it decides before
the state exists. The lowest-charge rule is exactly optimal on all 864 declared
cells of TO-04, read pessimistically, so within that grid there is nothing for
state information to improve. That is a bounded answer and not a universal one,
but it is an answer: for this architecture the relevant information is
structural.

**Where the circuit is known in advance, the gate structure decides the cut.**
Following the information cut instead costs *more* remote gates, not fewer, and
the state contributes nothing the circuit did not already say. A gate-based cut
never moves in QAOA.

**In the distributed model the state does matter.** The interaction graph is
the right object because its edges are what is paid for, and how strongly two
regions are correlated decides what a cut between them costs.

These do not conflict; they are answers to the same question put to different
execution models, and they come out opposite. **An objective written to produce
one answer would be averaging over a disagreement.** TO-02 must therefore be
written per declared execution model, and any finding carried from one to
another is a new claim and not a corollary.

## 3 What TO-02 must not assume

- **That more information helps.** The research note states this at the outset
  and it is the point of the whole programme, not a caveat on it.
- **That a finding transfers between architectures.** §2 above is the reason.
- **That the circuit is known in advance.** Where it is, the question is
  largely settled by the gate structure. The branching and drifting workloads
  exist precisely because that case is not general, and TO-02's conditions have
  to say which case they are about.
- **That relevance can be established without a cost account.** §1 above.

## 4 What is ripe for registration and what is not

**Ripe.** The conditions under which a gate-based cut and an information-based
cut disagree at all. One half of that is already measured: in QAOA the
gate-based cut does not move. The registrable question is the complement —
which structural property of a workload makes it move, and whether that
property can be read off a circuit before it runs. This needs no cost account,
because it asks about disagreement and not yet about price.

**Not ripe.** Anything that compares the value of information against its cost.
That comparison needs named terms with units and evidence statuses, and the
TO-01 resource ledger was opened on 16 December 2026 with several of its
entries still unpriced and one currency named but not priced at all. A
protocol declaring such a comparison today would be declaring against an
account that does not yet exist.

## 5 Why this is a scope note and not a protocol

§9 of the research note places the formulation of TO-02 and TO-03 after the
execution of TO-05 and alongside the building of TO-01. §4 makes both of them
dependent on TO-01's account. TO-01 is open and incomplete by design, and says
so.

A registered protocol is deposited **before** the measurement it governs and is
worth what a third party can check about its date. Writing one now would mean
declaring a grid and a resolution rule for a comparison whose currencies are
not yet all named — which is the scaffolding error this programme has recorded
four times in three weeks, committed deliberately rather than by oversight.

**What is fixed here is the boundary of the objective. What follows, once the
account carries its terms, is the protocol.**
