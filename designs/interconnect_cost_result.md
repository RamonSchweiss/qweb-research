# Interconnect cost models, run 2: the result

**Date:** 28 November 2026.
**Governed by:** `designs/design_interconnect_cost_EN.md` version 1 with addenda
1, 2 and 3. Addendum 3 was written after the void run 1 and discloses in its
section 1 what run 1 would have shown; this run was made under it and reuses
nothing from run 1.
**Artefacts:** `calculations/interconnect_cost.py`,
`interconnect_cost_store.json` (396 records), `interconnect_cost_output.txt`.

**One sentence.** On models shaped like real networks, the exact optimality of
the lowest-charge rule survives tiering completely and fails as soon as a gate
charges two global qubits at once — by a median of one communicating gate,
resolved at every register size — while the one declared model built to break
it could not, for a reason that turns out to be arithmetic in its own declared
grid.

---

## 1 The grid held

All four verification gates passed before the run. M1 reproduced the published
closed form on 378 cells with zero deviations; corrected M2 reproduced its own;
a separately written gate-by-gate evaluation, which enumerates the intra-node
slot assignments instead of using the closed form, agreed with M3 and M4 on
every sampled subset; the three control families came out flat; the tie set
agreed with the full enumeration. **The relabelling gate never fired**, at any
size, value of g, family or model.

Of 396 cells per model, 108 are degenerate under M1, M2 and M3 — the QFT, the
QAOA layer and the CNOT ladder, all three flat by construction and all three
kept as controls. Under M4 the CNOT ladder stops being degenerate in seven of
nine cells and becomes **indifferent** instead: its charge vector is flat, so
the rule selects nothing there. Those seven are the only indifferent cells in
the study, a share of 0.02 against the one-in-five bar, which therefore does not
fire anywhere. **288 cells per model are measured.**

The rule's selection *T* is a single subset in 429 of 3,168 cells and has a
median size of 15, the largest being 11,440. That is the quantity rule D was
wrecked by and rule D′ reports instead of excluding.

## 2 H1: separability survives tiering, exactly

Read on the pessimistic loss, so a cell counts as optimal only if **every** tied
member of *T* attains the optimum.

| w_inter | n = 16 | n = 20 | n = 24 |
|---|---|---|---|
| 4 | 96 of 96, worst loss 0 | 96 of 96, worst loss 0 | 96 of 96, worst loss 0 |
| 10 | 96 of 96, worst loss 0 | 96 of 96, worst loss 0 | 96 of 96, worst loss 0 |
| 25 | 96 of 96, worst loss 0 | 96 of 96, worst loss 0 | 96 of 96, worst loss 0 |

**H1 holds on all 864 cells, with no loss anywhere.** Addendum 1 section 3
derived that it would: once a two-dimensional exchange is charged one weighted
hop per dimension, every charge falls on a single qubit and M3 is separable, so
the rule attains the optimum by the same argument that made it exact on the
hypercube. The measurement is therefore a check on the implementation rather
than news, and that was said before the run rather than after it.

**What it means for the question.** A bandwidth hierarchy — the thing a reader
would most expect to ruin a degree rule — does not ruin it. Four accelerators on
a fast link inside a node and a slow network between nodes, at ratios of 4, 10
and 25, leave the rule exactly optimal. What changes is only which of the chosen
qubits should sit on the fast links, and that is answered by putting the largest
charges there.

## 3 H2: a gate that charges two global qubits at once breaks it

Read on the optimistic loss, so a cell counts as broken only if **even the best**
tied member of *T* loses.

| n | measured cells | cells where the rule loses | median loss | mean | 95 % interval | verdict |
|---|---|---|---|---|---|---|
| 16 | 30 | 10 | 1.50 | 1.60 | [+1.20, +2.00] | **resolved** |
| 20 | 30 | 16 | 1.00 | 1.56 | [+1.19, +2.00] | **resolved** |
| 24 | 30 | 8 | 1.00 | 1.12 | [+1.00, +1.38] | **resolved** |

**H2 is resolved at every register size.** The loss is small and it is real: one
to one and a half communicating gates, with the interval clear of zero at all
three sizes and the granularity step of one unit met at all three.

The mechanism was named before the measurement. Under M2 the cost is the charge
sum minus the number of exchange gates with both qubits in the chosen set, so a
set of global qubits that are adjacent to one another is cheaper than the same
charges scattered apart. The rule does not know that, because it reads charges
and not adjacency. What it gives away is exactly the overlap the hypercube's
detour used to repay.

**This is the study's finding.** The published proof is not fragile in the
direction one would guess — it does not break on bandwidth hierarchies — and it
is not robust in the direction one would hope: it breaks on the first model that
stops charging twice for a two-hop exchange, which is what any network with
roughly uniform bisection bandwidth does.

## 4 H3: the model built to break it could not, and the reason is its own grid

**H3 fails at every size and for every one of the six (w_inter, λ) pairs: zero
cells of 66 show a loss.** Section 4 of version 1 required that a failure to
break be reportable as a result rather than as a failed hypothesis, so it is
reported, together with why.

M4's cost is `w_inter · Σ ch(v)` minus the best over pairs of
`(w_inter − 1)·(ch(a) + ch(b)) + λ·q(a,b)`. For the credit to pull the choice
away from the minimum-charge set it must outweigh the charge penalty, so it must
clear

    lambda * (difference in charging-gate counts) > (w_inter - 1) * (difference
    in charge sum)

Charges are integers, so the smallest non-zero gap in a charge sum is one unit.
Measured on the grid: the smallest gap between competing pairs' charge sums is
1.0; the smallest w_inter is 4; the largest λ is 0.5. **The credit must therefore
differ by more than (4 − 1)/0.5 = 6 charging gates.** The largest number of
charging gates on any single pair in any declared circuit is **6**, in the
adder — so the largest conceivable credit difference exactly reaches the
threshold and cannot cross it.

A direct probe confirms it rather than leaving it as algebra: across 985,248
pair choices, over every size, every g, every instance and all six (w_inter, λ)
pairs, **λ never once moved the choice to a pair with a different charge sum.**

**So H3's failure is a fact about the declared λ grid, not about fusion.** λ and
w_inter were declared in version 1 before its algebra was carried out, and that
grid cannot produce the effect it was registered to test. It is not changed
here; a study of fusion needs λ·q_max > w_inter − 1 declared in advance, and
that is a different note.

This is the fourth mis-specified registered item in a fortnight, and the third
in this study alone — after M2's inverted physics and rule D's wrong question.
All three were caught by the machinery rather than by inspection, and all three
had the same cause: a quantity declared before the arithmetic that governs it
was done.

## 5 H4: the rule's advantage over an arbitrary choice grows with g

Mean excess of a random choice over the optimum, in units:

| model | g = 4 | g = 8 | g = 12 |
|---|---|---|---|
| M1 | 5.96 | 9.18 | 9.32 |
| M2 | 5.89 | 9.15 | 9.17 |
| M3, w_inter = 10 | 22.81 | 54.26 | 66.49 |
| M4, w_inter = 10, λ = 0.5 | 22.92 | 54.39 | 66.64 |

**H4 holds under every model.** It is registered as a statement about the spread
between a good and an arbitrary choice and about no model, so nothing further is
drawn from it. The practical reading is narrow but worth having: at 4096 nodes
on a tiered network, an arbitrary choice of global qubits costs some 66 units
more than the best one, which is where the rule's value lies even in the models
where it is not exactly optimal.

## 6 What this cannot show

Every figure above is a figure about a model. There is no contention here, no
overlap of communication with computation, no byte-level state encoding, one
topology family per model and no routing. What has been settled is whether the
*structure* of the published result survives the step away from the hypercube:
separability, and with it exactness, survives tiering and does not survive the
loss of the two-hop charge.

**Whether the rule saves wall-clock time on 4096 nodes is not settled and is not
claimed.** The published 50-qubit run cut an adder from 1996 to 1193 seconds by
swapping two registers and left the systematic choice open; this note says what
a charge rule is worth in four cost models and says nothing about what it is
worth on JUPITER.

And the limit on the positive half: H1 holding and H3 failing does not mean the
rule works on real machines. It means that of the models examined here, only one
broke it — and that the one built to break it was built out of parameters that
could not.

---

# Addendum of 11 December 2026: the sampling unit behind the H2 interval

**Status:** appended, not merged. Nothing above is edited. No figure in
sections 1 to 6 is withdrawn. The verdicts are unchanged, and section 5
of this addendum says so with the recomputation that establishes it.

**Why it exists.** A research protocol of 8 December 2026 adds a check to
be made before a run: that the declared sampling unit corresponds to the
population the result generalises to, and that dependence and clustering
are handled explicitly. That check postdates this run, which was made on
28 November, and is therefore not a condition this run was under. It was
applied here anyway, because the answer was not obvious from the note.

## 1 What section 3's intervals are

Section 3 reports, for each register size, a 95 per cent interval beside
a median and a mean. The note does not say what is resampled. Recovered
and reproduced from the committed store: it is a percentile bootstrap of
the **mean** of the optimistic loss, taken over the **cells where the
rule loses**, with the **cell** as the resampling unit.

Recomputing it that way returns [+1.20, +2.02], [+1.19, +2.02] and
[+1.00, +1.38] against the printed [+1.20, +2.00], [+1.19, +2.00] and
[+1.00, +1.38] — agreement to bootstrap noise at all three sizes. The
method behind the printed figures is therefore established and not
assumed.

## 2 What was never declared

`design_interconnect_cost_EN.md` section 3 declares a unit: "one
communicating gate". That is the **granularity** unit, the g of the
granularity test. It is not a sampling unit, and no sampling unit is
declared anywhere in version 1 or in addenda 1, 2 and 3.

What the study does in practice is visible in the floor checks, which
count cells: "three cells per size — below the five-unit floor"
(addendum 1, section 9), "63 cells per size against a floor of five"
(addendum 2, section 1), "ten seeds and three values of g give thirty
cells per size" (addendum 2, section 3). The unit in use is the cell.

`design_migration_cost_EN.md`, written the previous day and citing the
same resolution limit, declares its unit in as many words: "The unit is
the graph." This note does not. That is the omission, and it is of the
kind addendum 2 of the migration note describes — in the scaffolding,
not in the measurement.

## 3 Why the distinction bites here

The thirty cells per register size in the exchange group are **ten
circuits read at three values of g**, as addendum 2 section 3 states
when it counts them. Three readings of one circuit are not three draws
from the population of circuits. A bootstrap over cells assumes they
are.

The failing cells come from seven, ten and six distinct circuits at
n = 16, 20 and 24 respectively.

## 4 The re-read, with the unit raised to the circuit

Declared for this recomputation, and implemented in
`calculations/h2_cluster_bootstrap.py`, which reads the committed store
and re-enumerates nothing:

- **unit** — the circuit instance: one random circuit of depth 8 per
  seed, ten per register size;
- **resample** — ten units drawn with replacement; the drawn units'
  cells are pooled; the failing cells of that pool give one mean;
- **estimand** — unchanged: the mean of the optimistic loss over the
  failing cells, which is what section 3 reports;
- **B** — 2000, as the resolution limit declares; **seed** — 0,
  declared here;
- **interval** — the 2.5 and 97.5 percentiles of the 2000 means;
- a resample holding no failing cell has no mean; such resamples are
  counted and reported, never skipped silently.

| n | units | cells | failing cells | mean | 95 % clustered | 95 % as printed | empty resamples |
|---|---|---|---|---|---|---|---|
| 16 | 10 | 30 | 10 | 1.60 | [+1.25, +2.20] | [+1.20, +2.00] | 0 |
| 20 | 10 | 30 | 16 | 1.56 | [+1.24, +1.88] | [+1.19, +2.00] | 0 |
| 24 | 10 | 30 | 8 | 1.12 | [+1.00, +1.50] | [+1.00, +1.38] | 0 |

Over ten further seeds the bounds move by at most 0.07: lower +1.20 to
+1.26, upper +1.43 to +2.22 across the three sizes.

## 5 What it changes in the result: nothing

- The point estimates do not move at all. The counts of failing cells,
  the medians and the means are properties of the store, not of the
  resampling.
- All three clustered intervals exclude zero, so T2 passes at every
  size, as before.
- T1 is untouched: the losses are unchanged and the granularity is one
  communicating gate.
- The unit count is ten per size, above the floor of five. Counted more
  conservatively still — only the circuits that contribute a failing
  cell — it is seven, ten and six, also above the floor.

**H2 remains resolved at every register size.** The interval is slightly
wider at n = 16 and n = 24 and slightly narrower at n = 20; raising the
unit changes the composition of a resample and not only its effective
size, so it does not widen everywhere.

## 6 The floor checks are unaffected

Read in circuit instances rather than cells, every conclusion the note
drew from the five-unit floor stands:

- the adder, three cells per size, is one instance per size — below the
  floor, which is why addendum 1 section 9 recorded H3 as not evaluable
  on it and addendum 2 widened the instance set;
- the published oriented-CNOT family, 63 cells per size, is 21
  instances — above the floor;
- the random circuit, thirty cells per size, is ten instances — above
  the floor.

No floor decision taken in this study would have gone the other way.

## 7 What this addendum does not touch

H1, H3 and H4 report counts, worst losses and means, and no interval.
Section 3 holds the only intervals in the study.

## 8 Status

- **Research verdict:** unchanged.
- **Experiment/process status:** valid.
- **Hypothesis status:** unchanged — H1 supported, H2 supported, H3 not
  supported, H4 supported, each within the limits already stated.
- **Claim provenance:** registered.

**This is not a correction under the provenance rule.** No figure is
replaced and no verdict moves. It supplies a declaration the note did
not make, together with the recomputation that shows what the omission
cost, which is nothing here and need not have been.

**Artefacts:** `calculations/h2_cluster_bootstrap.py` and
`calculations/h2_cluster_bootstrap_output.txt`, committed with this
addendum, so that no figure above exists only as a literal.
