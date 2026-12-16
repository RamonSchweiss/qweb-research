# Design note: when information should trigger a reorganisation

**Date:** 16 December 2026.
**Status:** registered before the evaluation it governs. Version 1.
**Objective:** TO-06, under §1 of the research protocol of 8 December 2026 —
*derive and prospectively evaluate an architecture-specific decision rule for
when information should trigger action.*

**The decision problem, in its narrowest useful form.** A scheduler holds a
partition. At each window boundary it must choose between two actions: **hold**
the current partition, or **reorganise** — re-solve and migrate to the new one.
Nothing else is decided here.

**The distinction this note may not blur.** Information decides **when** to
reorganise. Structural or gate information decides **where** the new partition
lies. TO-06 is the first of those only: the partitioner that produces a new
partition is the same for every strategy below, and a strategy that changed it
would be answering the other question. §7 makes that an invalidating condition.

---

## 1 Operating conditions, and why they are what they are

**The architecture is the distributed, gate-based model.** Qubits live on
separate machines, a remote gate is paid for in entanglement, and migration is
paid in ebits at one per qubit moved.

**The circuit's later structure is not known to any strategy.** This is not a
convenience. Where the circuit *is* known in advance, the gate structure
decides the cut, following the information cut costs more remote gates rather
than fewer, and there is no decision left to make — which is the TO-02 scope
note's first finding. A registration that evaluated a reorganisation trigger on
a fully known circuit would be evaluating it where it cannot matter.

The operating conditions are therefore workloads whose later gates are not
knowable at compile time: a branching circuit, or one whose structure drifts
with no announcing bit. Both already have an apparatus in the repository.

**One window length, declared in advance** and identical across strategies.

## 2 The candidate strategies

Four, closed, and no fifth is added after any result is seen.

**S0 — hold always.** Never reorganise. **This is the declared comparison
strategy**, the no-action arm §6 of the research note requires. It pays no
migration and no acquisition, and whatever a stale partition costs in remote
gates.

**S1 — reorganise always.** At every window boundary. The opposite bound: it
pays migration every window and holds the freshest partition any strategy can
hold.

**S2 — the information rule.** Reorganise when the planning horizon says the
current partition has expired. **This is the rule under test.**

**S3 — the period-matched structural control.** Reorganise on a fixed period,
with the period chosen so that S3 performs **the same number of
reorganisations as S2 on average**, and chosen on the derivation set alone.

### 2.1 Why S3 exists, and why the registration is weak without it

S2 beating S0 would establish only that reorganising sometimes beats never
reorganising. That is a statement about frequency and not about information.
S3 holds the frequency fixed and removes the information: same number of
reorganisations, timing decided by a period rather than by a measurement.

**If S2 does not beat S3, information is not deciding when — only how often
is.** This is the same device as the matched-window control of the
routed-partition orbit study, where an arm allowed moves the hardware could not
make was replaced by one restricted to the real move set.

## 3 What each strategy knows, and what knowing costs

§4 of the research note binds this: the cost of an information strategy is not
limited to the intervention it recommends, but includes obtaining,
distributing, refreshing and communicating what the decision rests on.

| Strategy | Information held | Acquisition cost charged |
|---|---|---|
| S0 | none | none |
| S1 | none | none |
| S2 | the horizon, recomputed each window | **charged in full**, per window, whether or not the window ends in a reorganisation |
| S3 | the period, fixed before evaluation | charged once, on the derivation set, and not again |

**S2 is charged for every horizon it computes, including the ones that tell it
to hold.** A rule that is cheap only because its measurements are not counted
is the failure mode §4 was written against.

## 4 The ledger terms, included and excluded

Included, each reported in its own unit and **never summed**:

- **Migration**, in ebits, at one ebit per qubit moved, granularity 2.
- **Remote gate invocations**, counted per layer over the whole circuit. This
  is where the quality of a held partition shows up.
- **Horizon acquisition**, in the declared unit of §3.

Excluded, with reasons:

- **Ebits as a separate line** — not independent of remote gate invocations in
  this architecture, where a remote gate is paid for in entanglement. Counting
  both would count one crossing twice.
- **Latency and classical bits** — no measurement exists for them in the TO-01
  ledger, and an estimate introduced here would be an estimate introduced to
  win a comparison.
- **The oracle** — assumed and not counted, as everywhere in this programme.

### 4.1 How strategies are compared without a scalar

The TO-01 resource ledger refuses a total, for want of a defensible
architecture-specific basis for any weighting. **This note does not
reintroduce one.**

**A strategy beats another only by dominance:** no worse on every included
term, and better on at least one, each term judged under the resolution rule of
§5. **Where neither strategy dominates, the result is a declared trade-off and
not a winner**, and is reported as the vector it is.

It is therefore a registered possibility that **no strategy dominates and the
rule does not decide.** That is an outcome of this evaluation, not a failure of
it, and §8 names it as one.

## 5 Resolution, units and uncertainty

From `design_resolution_limit_EN.md`.

- **The declared unit is the circuit instance** — one generated circuit with
  one seed — declared here, before execution. Spread is computed over these
  units and over nothing else.
- **T1, granularity**, per term: migration g = 2 ebits, because qubits change
  sides in pairs; remote gate invocations g = 1; horizon acquisition g = 1
  window.
- **T2, sampling:** a 95 per cent two-sided percentile bootstrap, B = 2000,
  over the declared units, excluding zero.
- Both must pass for a difference on a term to count as resolved. A difference
  failing either is **unresolved** and is not evidence of equivalence.
- **Not evaluable** below u_min = 5 units, kept strictly apart from
  *unresolved*.
- Every figure is reported **per workload family**, with a pooled figure only
  beside them.

## 6 Derivation and evaluation, kept apart

**The rule is derived on a derivation set and evaluated on held-out cases.**

- The threshold S2 uses — what counts as the horizon saying a partition has
  expired — and the period S3 uses are both fixed on the **derivation set
  only**, and are written into the addendum of §9 before any evaluation case is
  run.
- **Evaluation cases are independently generated**: disjoint seeds, and at
  least one workload family that does not appear in the derivation set.
- Neither threshold nor period is touched again. **Adjusting either after an
  evaluation result is seen voids the run**, not merely the figure.

## 7 Invalidating conditions

- **A strategy that changes the partitioner.** The partition produced at a
  reorganisation is the declared partitioner's output, identically for S1, S2
  and S3. A strategy that also chose *where* would conflate the two questions
  §6 of the research note keeps apart. The run is void.
- **Threshold or period adjusted after an evaluation result is seen**, or
  derivation and evaluation seeds overlapping. Void.
- **A strategy's acquisition cost left uncharged**, including S2's horizon
  computations in windows that end in a hold. Void.
- **Any sum, weighting or single score across the included terms.** §4.1.
- **A heuristic optimum used as ground truth** where an exact one is feasible.
- **Pooling across workload families** in a figure not printed beside its
  per-family figures.

## 8 Explicit failure criteria

Named now, so that the rule can fail in a stated way rather than be reported as
partially successful.

1. **S2 fails against no action** if it does not dominate S0 on the evaluation
   cases.
2. **S2 fails as an information rule** if it does not dominate the
   period-matched S3 — *even if it dominates S0.* §2.1.
3. **S2 is not evaluable** if fewer than five units survive at a size, or if
   the horizon cannot be computed within the declared window on more than one
   circuit in five.
4. **The registration is void** under any condition of §7.
5. **No strategy dominates any other.** Reported as the result it is: on these
   terms, in this architecture, the question of when to reorganise is not
   decided by any of the four strategies, and the rule is not rescued by
   choosing a weighting afterwards.

## 9 Result-independent stopping condition

To be fixed in a dated addendum **before execution**: workload families,
register sizes, seeds per family and size, window length, circuit depth, and
the disjoint derivation and evaluation seed sets. No family, size, seed, window
or depth is added afterwards to settle a borderline case.

## 10 What this cannot show

One architecture. The declared workload families and no others. No routing. The
planning horizon as it is currently defined, and no other definition of one.

**It cannot show that information should or should not trigger reorganisation
in general.** It can show, for one architecture and one horizon, whether a rule
built on that horizon beats doing nothing, and whether it beats reorganising
just as often without looking. Those are two different questions, and this note
exists so that the second one cannot be skipped.
