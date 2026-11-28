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
