# TO-01 — resource ledger

**Objective.** Make the architecture-dependent costs of acquiring, refreshing
and communicating information visible as a **vector of named terms**, each with
an operational definition, a unit, an evidence status and a provenance
reference — so that no later claim can rest on a cost that was never counted or
on a conversion that was never declared.

**Date:** 16 December 2026. **Version 3, and incomplete by design.** Version 1
of the same day carried the planning horizon as a distance, see §6.2; version 2
expected §02 of the keystone article to price all five currencies, see §4.3.
**Governed by:** the research protocol of 8 December 2026, section 4.
**Status of this document:** a register that is opened, not closed. Section 6
lists what is not yet in it.

---

## 1 What this register is not

**It is not a scalar.** There is no total, no weighted sum and no headline
number, and one is not withheld pending work — it is refused. Any weighting
onto a single target quantity needs a defensible, architecture-specific basis,
and no such basis has been established for any pair of terms here.

**It is not a comparison between architectures.** The three execution models
below pay in different currencies. A line that reads 8 under one and 3 under
another is not a comparison of 8 with 3.

**Two things that look alike and are not.** A term that is *measured as zero*
is a quantity that exists in the architecture and came out zero. A term that is
*excluded as not applicable* does not exist in that architecture at all. The
amplitude-distributed model has no ebits — not zero ebits. Recording that as a
zero would create a column in which the three models could be lined up, and the
comparison would then be made by whoever read the table next. Every term below
carries one status and not the other, and the reason is written out.

---

## 2 The declared fields

Each entry carries all eight, from section 4 of the protocol:

1. execution architecture and workload
2. resource or cost term, with operational definition and unit
3. acquisition or measurement mechanism
4. evidence status
5. measurement or estimation basis, with its uncertainty
6. reason for exclusion or non-evaluability, where either applies
7. whether the term is comparable **within** the declared architecture
8. evidence or provenance reference

**Evidence status takes one of four values:** `Measured` · `Estimated` ·
`Excluded` · `Not Evaluable`. They are not degrees of confidence. `Excluded`
means the term was deliberately left out and the reason is in field 6;
`Not Evaluable` means it could not be assessed under the registered rule.

**A fifth value is needed and is used below under protest:** `Exact identity`.
Three terms in Architecture B take their value from a protocol identity —
teleportation, superdense coding, the magic square — and not from any
measurement. Recording them as `Measured` would put a theorem and a run in the
same column, which is the error the four values exist to prevent; recording
them as `Estimated` would be worse. They are marked `Exact identity` here, with
this paragraph attached, pending agreement. This is the second gap of the same
shape found this week; the first is in §5.2 of the TO-05 evidence note.

**Conversions are entries, never definitions.** Where one term is expressed in
another — a qubit movement priced in ebits, a remote gate priced in classical
bits — the conversion is its own numbered entry, with its own basis, its own
status and its own provenance. It is never folded into the operational
definition of a term, because inside a definition it becomes indistinguishable
from a measurement and the vector collapses without anyone deciding to collapse
it.

---

## 3 Architecture A — one processor

The degenerate case. There is no node boundary, so there is nothing to pay
across one. It is entered here rather than omitted, so that the empty baseline
is explicit rather than absent.

| Term | Status | Reason |
|---|---|---|
| ebits | `Excluded` | No node boundary exists. Not applicable, not zero. |
| classical bits for coordination | `Excluded` | Same reason. |
| transmitted qubits | `Excluded` | Same reason. |
| remote gates | `Excluded` | Same reason. |
| migration / reorganisation | `Excluded` | No partition exists to migrate between. |
| latency across a boundary | `Excluded` | Same reason. |

**Comparability within the architecture:** not applicable; the vector is empty.
**Provenance:** the published keystone article, §02 and §11–12, where this model
is drawn as the degenerate column.

---

## 4 Architecture B — distributed execution, gate-based

A circuit executed across modules. The state has a say in the partition, and
the currencies are ebits and classical bits.

| Term | Operational definition and unit | Status | Figure | Basis and provenance |
|---|---|---|---|---|
| **Migration / reorganisation** | The cost of migrating or reorganising an arrangement once it has been chosen: qubits changing side between two balanced bipartitions, minimised over the label symmetry, priced at one ebit per qubit moved. Unit: ebits. Granularity 2. | `Measured` | Median **3 to 5 ebits per re-solve** over n = 12 to 20; never below one swap; on all 188 graphs that carry the quantity | **Term provenance: joint.** §02 names it as V. Ramamurthy's addition to the ledger. The measurement is the TO-05 evidence note, 16 Dec 2026, on `design_migration_cost_EN.md` with addenda 1 and 2 and `migration_cost.py`. Unit of analysis: the graph. |
| **Ebits, diffusion operator** | Ebits consumed per amplification iteration to apply the diffusion operator across a module boundary. Unit: ebits per iteration. | `Measured`, **corrected** | **One controlled-Z**, not eight gates — a correction of the article's ledger by a factor of eight | `diffusion_controlled_block.py`, which supersedes the eight-gate reading derived in `diffusion_cut_arithmetic.py`. Both stand in the record; the correction is the later measurement. Figure taken from the repository index and to be confirmed against the committed printout before this entry is closed. |
| **Remote gates, compiled** | Remote gates a cut-oblivious compiler actually realises, against the logical minimum. Unit: ratio. | `Measured`, claim **withdrawn** | About a factor of two above the logical minimum, flat across sizes | `routed_diffusion_cut.py`. The registered objective was withdrawn against its own threshold; the figure is retained as a measurement, the claim is not. |
| **Remote gates, information cut** | Additional remote gates incurred by following the information cut rather than the gate-based cut, where the circuit is known in advance. Unit: remote gates. | `Measured` | **Direction established and published: following the information cut costs more remote gates, not fewer.** The state contributes nothing the circuit did not already say; a gate-based cut never moves in QAOA | Published in §11–12 of the keystone article, on "What the Computation Knows About Its Own Organisation"; measured in `gate_vs_state_partition.py`. Figure not yet extracted into this register. |
| **Classical bits** | The irreducible residue of a measurement. Alice's measurement has four possible outcomes and Bob's state is the intended one up to one of four corrections, which he cannot identify without being told: **exactly log₂ 4 = 2 bits.** Unit: bits. **Direction matters** — see §4.1. | `Exact identity`, not measured | **2 bits** consumed per teleported qubit; **2 bits produced** per (1 ebit + 1 qubit) under superdense coding | §02 of the keystone article, on "How Entanglement Lowers the Price of Agreement". §02 states expressly that this is **not overhead and not an engineering margin.** |
| **Transmitted qubits** | Qubits whose state crosses the boundary. Unit: qubits. **Direction matters** — see §4.1. | `Exact identity`, not measured | **1 qubit delivered** per (1 ebit + 2 classical bits); **1 qubit consumed** per superdense transmission | As above. §02: "The same resource, spent the other way round." |
| **Remote gate invocations** | Gate applications that cross a module boundary, paid for in entanglement. Unit: invocations. | **Named, not priced** | — | §02 names it as one of the five currencies; §12 lists it among what the distributed model pays. Neither gives it a figure, and §11–12 state only a direction. See §4.3. |
| **Agreement without communication** | Coordination achieved from shared entanglement with nothing sent. Unit: ebits, against zero bits. | `Exact identity`, not measured | **1 ebit → agreement, nothing sent** | §02, on "The Mermin-Peres Magic Square Game". **Not a counterexample to the ledger:** the price is zero because no information travels, so there is nothing to correct. The correlation was arranged in advance, and causality is not abolished. |
| **Information acquisition and refresh** | The planning horizon: how long a partition stays good, measured on the mutual information across a cut. Unit: **concurrent gate rounds.** | `Measured` **on a proxy** | **About 8 to about 110 gate rounds — a factor of seventeen** — across circuits with the same qubit and edge count | §06 of the keystone article; `partition_topology.py`, which corrects `partition_information.py` and `partition_robustness.py`. **Comparability: not established** — see §5.1. |
| **Horizon expressed as a distance** | Any conversion of the horizon above into a permissible separation. Unit: metres. | `Excluded` — **withdrawn** | Five published figures withdrawn: 70 m, a few hundred metres, 1 km, 1.8 km, 2 km | §06 of the keystone article, where all five are struck. **The horizon survived; the conversion did not.** See §4.2. |
| **Entanglement horizon, cost actually paid** | Schmidt dimension across the cut for distributed simulation, and the cost of keeping the first cut. Unit: per cent of the cheapest alternative. | `Measured` | The first cut lasts far longer than the information horizon says, and keeping it costs a few per cent | `entanglement_horizon.py`. Figure taken from the repository index and to be confirmed against the printout. |
| **Coherence budget** | Round trip against coherence time. Unit: kilometres. | `Measured` | The 30 km bound | `coherence_limit.py`. |
| **The oracle** | Any problem-defining black box invoked by the workload. | `Excluded` | **Assumed and not counted, as everywhere in this programme.** Stated so that a later claim cannot quietly draw on it. | Declared in both evidence notes. |

### 4.1 Why three of these entries carry a direction

The three balances of §02 are **exact identities, not analogies**, and the same
term appears on both sides of them. Teleportation *spends* two classical bits
to deliver one qubit; superdense coding *produces* two classical bits and
spends one. §02 puts it in one sentence: *the same resource, spent the other
way round.*

A register line reading "classical bits: 2" is therefore incomplete to the
point of being wrong, because it does not say whether the two bits were paid or
earned. Every entry above that comes from an identity names its direction, and
no two of them are added. **The identities constrain the vector; they do not
populate a column of it.**

### 4.3 The five currencies, and which of them §02 prices

§02 names the currencies this programme means by the word *price*: ebits,
classical bits, transmitted qubits, remote gate invocations, and the cost of
migrating or reorganising an arrangement once chosen.

It **prices three of them**, exactly, through the balances. It prices neither
remote gate invocations nor migration — the first has no figure anywhere in
§02, and the second is named there as the addition that §09 goes on to matter
for, and has carried a number only since TO-05. A register that reported five
priced lines because §02 lists five currencies would have invented two of them.

**The count, checked rather than assumed.** §1 of `design_migration_cost_EN.md`
of 27 November 2026 describes the ledger as having five lines of which four
carry numbers. The article carries three: §12 lists remote gates among what the
distributed model pays without a figure, §11 gives only a direction, and a
search of the article for the two strings under which a fourth figure could
plausibly appear returns the diffusion operator described as a multi-controlled-Z
and nothing priced. The correction in `diffusion_controlled_block.py`, "by a
factor of eight", belongs to the ledger of *What the Operator Hides From the
Partitioner* and not to this one. **Three is the number, and nothing in TO-05
depends on which it was** — the sentence is in that note's motivation, not in
its measure, hypotheses or verdict rule.

### 4.2 The withdrawn distances, and why they are in the register

The five distance figures are entered as `Excluded` rather than deleted,
because a register that silently drops a withdrawn number teaches a later
reader nothing, and someone will eventually find one of them in an older text
and reinstate it.

They are also the clearest demonstration of §2's conversion rule, arrived at
before that rule was written down. The horizon is measured in gate rounds. The
distances were that measurement multiplied through a conversion — rounds to
seconds to metres — and when the conversion failed, everything resting on it
failed with it while the measurement itself stood. **Had the conversion been an
entry of its own from the start, the withdrawal would have struck one line
instead of five.**

---

## 5 Architecture C — amplitude-distributed execution

One state vector spread over 2^g nodes, the node address being the global bit
pattern. **This model has no ebits.** It pays in amplitudes crossing a node
boundary, and the circuit's degree sequence decides before the state exists.

| Term | Operational definition and unit | Status | Figure | Basis and provenance |
|---|---|---|---|---|
| **Amplitude crossings** | Cost of a chosen set *S* of global qubits, as charges summed over its members. Unit: amplitude hops, in units of 2^(n−2). | `Measured` | The lowest-charge rule is exactly optimal on **all 864 declared cells** at inter-node cost ratios 4, 10 and 25, worst loss 0, read pessimistically | TO-04 evidence note, 9 Dec 2026; `design_interconnect_cost_EN.md` with three addenda; `interconnect_cost.py`. |
| **Price of an arbitrary choice** | Mean excess of a random choice of global qubits over the optimum. Unit: as above. | `Measured` | At g = 4 / 8 / 12 — M1 5.96 / 9.18 / 9.32; M2 5.89 / 9.15 / 9.17; M3 at w_inter = 10 22.81 / 54.26 / 66.49; M4 22.92 / 54.39 / 66.64 | TO-04 evidence note §3, strand H4. Registered as a statement about the spread between a good and an arbitrary choice **and about no model**. |
| **Adjacency penalty** | Loss incurred by a charge-only rule under a model that charges volume and not distance. Unit: communicating gates. | `Measured` | Median loss 1.50, 1.00, 1.00 at n = 16, 20, 24; intervals [+1.20, +2.00], [+1.19, +2.00], [+1.00, +1.38]; **resolved at every size** | TO-04 evidence note §3, strand H2, with the clustered re-reading of 11 Dec 2026. |
| **Ebits** | — | `Excluded` | **Not applicable.** This architecture has no entanglement currency; see §1. | Keystone article §11–12. |
| **Classical bits** | — | `Excluded` | Not applicable in the same sense. | As above. |
| **Crossover against a compressed representation** | Where flat exchange stops being cheaper than bond dimension. Unit: entanglement entropy. | `Measured` | Crossover at **S ≈ 1.4** | `hypercube_vs_mps.py`. Figure taken from the repository index and to be confirmed against the printout. |
| **Wall-clock time** | Time saved on a real machine by a systematic choice of global qubits. Unit: seconds. | `Not Evaluable` | **Not settled and not claimed.** The published 50-qubit run cut an adder from 1996 to 1193 seconds by relabelling two registers and left the systematic choice open. Nothing in TO-04 measures a machine. | TO-04 evidence note §4. |
| **The oracle** | As in Architecture B. | `Excluded` | Assumed and not counted. | As above. |

### 5.1 One comparability note that applies across the register

The planning-horizon entry in Architecture B is measured on the mutual
information across a cut, **which is a proxy.** On the costs that are actually
paid — remote gates when a circuit is executed, Schmidt dimension when it is
simulated — the partition chosen at the start stays good far longer, or never
needs to change at all.

Until it is established which cost the horizon bounds, that entry is
**comparable with nothing**, including with itself across workloads, and the
distances in it are a measurement of the proxy and not a limit on a network.
The protocol's own distinction belongs here: information decides **when** to
reorganise; structural or gate information decides **where**. The horizon
entry speaks to the first and must not be read against a term that speaks to
the second.

---

## 6 What is not yet in this register

Named now, so that the gaps are visible rather than inferred from silence.

1. **Remote gate invocations** has no figure, and §02 does not supply one — it
   names the currency and prices three of the five, which are not the same
   thing. The two measured entries in Architecture B give a ratio against the
   logical minimum and a direction; neither is a price per invocation. Whether
   the ledger needs one, or whether this currency is only ever counted against
   a baseline, is an open question and not a missing number.
2. **Several figures above are taken from the repository index** rather than
   from the committed printouts: the diffusion correction, the entanglement
   horizon, and the MPS crossover. Each is marked. A figure read from an index
   is a report that the index says so, not a reading of the measurement, and
   each entry stays open until its printout is checked. **One entry has already
   failed that test:** version 1 of this register carried the horizon as a
   permissible separation in metres, taken from the index, where §06 of the
   keystone article has had every such conversion withdrawn. The entry now
   reads in gate rounds and the distances are recorded as withdrawn.
3. **No entry carries an uncertainty** except where an interval was published
   with it. Field 5 asks for one. For the measured-by-enumeration entries there
   is nothing to state; for the rest there is, and it is missing.
4. **Latency** has no entry at all in Architecture B beyond the coherence
   bound, and acquisition cost is folded into the horizon entry rather than
   standing on its own.
5. **No conversion entry exists yet,** because no conversion has been declared.
   The one conversion already in use — one ebit per qubit moved — is declared
   inside TO-05's own currency and is an invalidating condition there rather
   than a free parameter, so it does not need an entry here. Any second one
   will.

**Nothing in this register is summed, and nothing in it is compared across
architectures.** Both remain true of version 2.
