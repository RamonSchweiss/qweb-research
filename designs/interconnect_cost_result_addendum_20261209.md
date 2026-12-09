---

## Addendum, 9 December 2026: declaration bases

Appended, not merged. Nothing above this line is altered.

This addendum names three counting bases that `interconnect_cost_output.txt`
carries and the note above did not state. It was written while reading the
note against that printout. **No figure changes, no verdict changes, and no
hypothesis status changes.** Section 1 of the note mixes three different bases
within one paragraph; that is what is corrected here, not any measurement.

### 1 What the 3,168 counts

Section 1 reports that the rule's selection *T* is a single subset in 429 of
3,168 cells, directly after stating that there are 396 cells per model. Four
models give 1,584, not 3,168, and the note does not say how the two relate.

The basis is **288 measured cells across eleven model–parameter combinations**:

| | combination |
|---|---|
| 1 | M1 |
| 2 | M2 |
| 3–5 | M3 at w_inter = 4, 10, 25 |
| 6–11 | M4 at the six (w_inter, λ) pairs: w_inter ∈ {4, 10, 25} × λ ∈ {0.25, 0.5} |

288 × 11 = 3,168. The printout lists all eleven rows, each with
`measured 288`.

The same basis governs the 864 cells of H1 in section 2: 288 measured cells at
each of the three w_inter values of M3.

### 2 Which seven, and which forty-two

Section 1 states that seven cells become indifferent under M4 and calls them
"the only indifferent cells in the study". The printout reports
`42 hea-cnot` on its indifference line. Both are right, on different bases:

- **Seven** is the count of **distinct cells** of the 396-instance grid that
  are indifferent under M4 — the CNOT ladder in seven of its nine cells.
- **Forty-two** is the count of **cell–model pairs**: those same seven cells
  under each of the six M4 combinations, 6 × 7 = 42.

Degeneracy follows the same split: 108 degenerate cells per combination under
M1, M2 and M3; 101 degenerate and 7 indifferent under each M4 combination.
Measured stays at 288 throughout.

The phrase "in the study" in section 1 should be read as "of the instance
grid". It is not the basis used two lines later for the 3,168.

### 3 The condition on the median and the largest

Section 1 gives the size of *T* as "a median size of 15, the largest being
11,440". The printout states these under a condition the note omits:

> The size of T, the rule's selection, **where it is not everything**: median
> 15, largest 11440, unique in 429 of 3168 cells

The median of 15 and the largest of 11,440 are therefore taken over the cells
in which *T* is not the whole set. The count 429 of 3,168 is over all 3,168.

### Status of the record

- Research verdict: unchanged for H1, H2, H3 and H4.
- Experiment/process status: **valid**, unchanged. Nothing in the run is
  re-executed or re-read.
- Hypothesis status: unchanged.
- Claim provenance: **registered**, with this clarification appended.

This is not a correction under the provenance rule; no earlier statement is
withdrawn. It adds declarations that the printout already carried and the note
left implicit.
