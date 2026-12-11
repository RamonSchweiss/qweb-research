"""H2 re-read with the sampling unit clustered on the circuit.

Reads the committed store of run 2 and recomputes the H2 interval of
`designs/interconnect_cost_result.md` section 3 with the resampling unit
raised from the cell to the circuit instance. Nothing is re-enumerated:
every loss used here is the one already in the store.

Declared, so that the figure is reproducible rather than a literal:

  quantity  the optimistic loss under M2 on the exchange group, which is
            the quantity H2 is read on by addendum 3 of the design note
  estimand  the mean of that loss over the cells where the rule loses,
            which is how section 3 reports it
  unit      the circuit instance - one random circuit of depth 8 per
            seed, ten per register size. The thirty cells per size are
            these ten circuits read at g = 4, 8 and 12.
  resample  ten units drawn with replacement; the drawn units' cells are
            pooled; the failing cells of that pool give one mean
  B         2000, as `design_resolution_limit_EN.md` declares
  seed      0, declared here
  interval  the 2.5 and 97.5 percentiles of the 2000 means

A resample containing no failing cell has no mean. Such resamples are
counted and reported, never silently skipped.

Usage: python3 h2_cluster_bootstrap.py [path to interconnect_cost_store.json]
"""

import json
import random
import sys

B = 2000
SEED = 0
MODEL = "M2"
SIZES = (16, 20, 24)


def percentile(values, p):
    values = sorted(values)
    k = (len(values) - 1) * p
    lo = int(k)
    hi = min(lo + 1, len(values) - 1)
    return values[lo] + (values[hi] - values[lo]) * (k - lo)


def cells_by_unit(store, n):
    out = {}
    for rec in store:
        if rec["group"] == "exchange" and rec["n"] == n:
            out.setdefault(rec["seed"], []).append(rec["models"][MODEL]["loss_opt"])
    return out


def run(store, n, seed=SEED, b=B):
    rng = random.Random(seed)
    by_unit = cells_by_unit(store, n)
    units = sorted(by_unit)
    means = []
    empty = 0
    for _ in range(b):
        pool = []
        for _ in units:
            pool += [x for x in by_unit[rng.choice(units)] if x > 0]
        if not pool:
            empty += 1
            continue
        means.append(sum(pool) / len(pool))
    failing = [x for cells in by_unit.values() for x in cells if x > 0]
    return {
        "units": len(units),
        "cells": sum(len(c) for c in by_unit.values()),
        "failing": len(failing),
        "mean": sum(failing) / len(failing),
        "lo": percentile(means, 0.025),
        "hi": percentile(means, 0.975),
        "empty": empty,
    }


def main(path):
    store = json.load(open(path))
    print("H2 re-read, sampling unit = circuit instance")
    print("model %s, exchange group, optimistic loss, B = %d, seed = %d" % (MODEL, B, SEED))
    print()
    print("   n  units  cells  failing   mean   95% interval      empty resamples")
    for n in SIZES:
        r = run(store, n)
        print("  %2d  %5d  %5d  %7d  %5.2f   [%+.2f, %+.2f]    %d"
              % (n, r["units"], r["cells"], r["failing"], r["mean"],
                 r["lo"], r["hi"], r["empty"]))
    print()
    print("Stability over seeds 1 to 10, the declared run being seed 0:")
    for n in SIZES:
        rs = [run(store, n, seed=s) for s in range(1, 11)]
        print("  n = %2d   lower %+.2f to %+.2f   upper %+.2f to %+.2f"
              % (n, min(r["lo"] for r in rs), max(r["lo"] for r in rs),
                 min(r["hi"] for r in rs), max(r["hi"] for r in rs)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "interconnect_cost_store.json")
