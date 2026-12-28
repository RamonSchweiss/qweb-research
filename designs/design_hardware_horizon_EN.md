# Does the viability horizon survive on hardware?

**Design note, registered 28 December 2026, before any run.**
Ramon Schweiss, QWeb © Research.

**No TO number is claimed here.** The TO series is the joint roadmap with
Venkateswaran Ramamurthy, and a consolidated report from him is expected
imminently which may itself allocate the next numbers. This study is offered
for that roadmap; the number, if one is given, is his to assign and will be
recorded in a dated addendum. The registration does not wait for it, because
the registration's only value is that it precedes the run.

---

## 1 The objective, in the TO/EO form

**The theoretical objective.** Every number QWeb has published about the viability
horizon of a circuit partition was produced by noiseless state-vector
simulation. Is the horizon, and in particular the *ordering of topology
families* by horizon length, a property of the computation — or a property of
the noiseless model it was measured in?

This is a theoretical objective because it can be stated, and its possible
answers enumerated, without any measurement. It cannot be *settled* that way,
which is what the EO is for.

**The experimental objective.** Measure the horizon on IQM Resonance hardware
(Garnet, 20 superconducting transmon qubits) at a size where the published
results already exist, and compare the ordering against the simulated one.

## 2 Definitions, fixed here

- **Horizon H.** The number of circuit layers for which the partition that is
  best at the starting layer stays within tolerance TOL = 0.05 of the best
  partition available at that layer. Same definition as
  `calculations/partition_topology.py`, function `h_start`. No new measure is
  introduced for this study.
- **Cut cost.** Sum over qubit pairs of the pairwise mutual information
  crossing the cut, as in `cut_costs`.
- **Ordering.** The rank order of graph families by mean H, at fixed qubit
  count and fixed edge count.

## 3 Why this is not already answered

Checked 28 December 2026. The published horizon figures rest on exact state
vectors. `partition_topology.py` computes I(a:b) from the reduced density
matrices of the simulated pure state; nothing in the series has ever been run
on a device. The question is therefore open by construction, not by oversight.

## 4 The measurement problem, named before it bites

On hardware the state is mixed. The single-qubit entropies S(a) rise under
decoherence whether or not the circuit has created any correlation, so
I(a:b) = S(a) + S(b) − S(ab) moves for reasons that have nothing to do with
the information structure the measure was built to track. **A naive comparison
of hardware I(a:b) against simulated I(a:b) would therefore compare two
different quantities and call the difference a result.**

Two consequences, both binding:

1. The study compares **orderings and horizons**, not absolute mutual
   information values.
2. The instrument must be calibrated before the device is blamed for anything.
   See §5.

Pairwise reduced states are obtained by **classical shadows** from randomised
single-qubit measurements, which yield all two-qubit marginals from one
randomised measurement set, with a shot count growing logarithmically in the
number of observables. Full pairwise tomography is not used and not needed.

## 5 Controls — three arms, and the middle one is the point

| Arm | State | Estimator | What it isolates |
|---|---|---|---|
| **C1** | noiseless simulation | exact reduced states | the published baseline |
| **C2** | noiseless simulation | classical shadows, same shot budget as C3 | the estimator and shot noise |
| **C3** | Garnet hardware | classical shadows | the device |

C1 → C2 is the instrument. C2 → C3 is the device. **Without C2 the two cannot
be told apart**, and any disagreement between C1 and C3 could be read either
way. C2 is not optional and it runs first.

## 6 Resolution limit, declared in advance

Shadow estimates of I(a:b) carry statistical error, which propagates into cut
costs and can reorder two partitions whose true costs differ by less than that
error. Before the run:

- The shot budget per depth is fixed (§8), and from it the standard error of a
  cut cost is estimated on C2.
- Let δ be twice that standard error. **A difference in cut cost below δ is
  recorded as *unresolved*, not as *equal*.**
- Likewise for the family ordering: if the mean horizons of two families differ
  by less than the resolution of H, which is one layer, the ordering between
  those two families is *unresolved* and not *preserved*.

This is the same distinction the ledger needs for H2 and H3 of TO-05:
*measured and below granularity* is not *equivalent*, and neither is
*could not decide*.

## 7 Registered hypotheses, with their null results named now

**H1 — the instrument. Gating.** On C2 the horizon agrees with C1 within one
layer for every graph tested.
*Null named in advance:* it does not. Then the shadow estimator at this shot
budget cannot resolve the horizon, **H2 and H3 are not evaluable**, and the
result of this study is a statement about the method, reported as such. The
study stops at §9 in that case.

**H2 — the ordering.** On C3 the rank order of families by mean horizon is the
same as on C1.
*Null named in advance:* the ordering changes. Then the published ordering is a
property of the noiseless model at this size, and the articles that rest on it
need a scope statement. **This outcome is a result and will be published with
the same prominence as its opposite.**

**H3 — the direction.** The horizon on C3 is shorter than on C2 for every
family.
*Null named in advance:* it is not shorter, or the difference is below the
resolution of §6, in which case the disposition is *unresolved*.

No hypothesis is registered about the *magnitude* of the shortening. The study
is not powered for it and will not report one.

## 8 Fixed before the run

- **Sizes:** n = 10 and n = 12. Both are within the published range and well
  inside Garnet's 20 qubits.
- **Edge count:** m = 2n, as in the simulation series.
- **Families:** `random` and `community` — the two extremes of the simulated
  ordering. Adding families later is a new registration, not an extension.
- **Graphs:** 5 per family per size, seeds fixed here and recorded in the run
  report.
- **Circuit:** QAOA only, γ = 0.5, β = 0.4, as in `partition_topology.py`.
  Trotter is out of scope for this study.
- **Depths:** layers 1 to 16. The published horizons for these families lie
  inside that range; 48 layers are neither affordable nor needed.
- **Shots:** not fixed in this version, because the credit budget of the
  account has not been read off yet. **The shot count per depth is fixed in a
  dated addendum to this note, before the first C2 job is submitted**, and is
  identical for C2 and C3. It is not revised afterwards. What *is* fixed here
  and does not move is the rule that derives the resolution limit from it
  (§6): δ is twice the standard error of a cut cost as estimated on C2. The
  threshold therefore comes from a rule declared before the data and a number
  declared before the run, and not from the data.
- **Analysis script:** written and committed **before** the first hardware job
  is submitted. It reads shot records and emits H per graph and the ordering.

## 9 Result-independent stopping condition

The campaign ends when the registered grid of §8 has been executed once, or
when the credit budget declared in the run report header is exhausted,
whichever comes first. **No arm is extended, repeated or re-seeded because its
result was unwelcome.** If the budget runs out mid-grid, the partial grid is
reported as partial, with the cells that were not run named.

## 10 What would invalidate the measurement

- Calibration of the device changes between the C2 and C3 arms in a way the
  provider reports. Then the arms are not comparable and the run is void.
- The shadow estimator is applied with a different shot budget in C2 and C3.
- Any graph is silently dropped. Dropped graphs are named with their reason.
- The analysis script is modified after the first hardware job. Any change
  after that point voids the run and is recorded as such.

## 11 What this does not measure

- **Nothing about inter-node links.** Garnet is a single monolithic chip. This
  study says nothing about the cost of a hop between processors, which remains
  the open question of the interconnect strand.
- **Nothing about larger n.** It tests the published range, not beyond it.
- One vendor, one topology, one circuit family, one tolerance, one gate-time
  model. Whatever it finds is a statement about those.
- It does not establish that the horizon is useful as a scheduling input. It
  establishes whether the quantity survives contact with a device.

## 12 Deliverable

This note, registered before any run. Afterwards a run report in the same
folder, with the raw shot records deposited, the analysis script as committed
before the run, and the dispositions of H1 to H3 in the four values
**separated / bounded / unresolved / not evaluable**.
