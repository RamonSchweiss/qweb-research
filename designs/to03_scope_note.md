# TO-03 — scope note

**Objective, as registered in §1 of the research protocol of 8 December 2026:**
*Test corresponding operating conditions and limits without assuming one cost
proxy captures the whole system.*

**Date:** 16 December 2026.
**What this is:** a scope note, on the same footing as the TO-02 note of the
same day. **It declares no grid, no hypothesis and no measurement.**

---

## 1 The clause after "without" is the objective

TO-03 is easy to misread as TO-02 repeated at larger scale, with the proxy
warning attached as a caution. It is the other way round. The conditions and
limits are the subject matter; **the refusal to let one proxy stand for the
system is what makes it a separate objective** with its own evidential
responsibility.

This programme already runs on a proxy, and the proxy already disagrees with
the costs it is taken to stand for.

## 2 The proxy, and the disagreement already on record

**The proxy.** The planning horizon — how long a partition stays good — is
measured on the mutual information across a cut. Its unit is concurrent gate
rounds, and it spans about 8 to about 110 of them across circuits with the same
qubit count and the same edge count: a factor of seventeen.

**The first disagreement, on a cost paid at execution.** Remote gate
invocations. Where the circuit is known in advance the gate-based cut does not
move at all in QAOA, and following the information cut costs more remote gates
rather than fewer.

**The second, on a cost paid at simulation.** Schmidt dimension. The first cut
lasts far longer than the information horizon says it should, and keeping it
costs a few per cent.

Both of the costs that are actually paid say the partition stays good longer
than the proxy says. **Until it is established which cost the horizon bounds,
the horizon is a measurement of the proxy and not a limit on anything else.**

## 3 What ignoring that has already cost

Five published distance figures — 70 m, a few hundred metres, 1 km, 1.8 km,
2 km — were withdrawn in §06 of *What an Architecture Pays For*. The horizon
they were derived from stands; it is measured in gate rounds and the
measurement was never in question. The distances were that measurement carried
through a conversion into seconds and then metres, and when the conversion
failed, every figure resting on it failed with it.

This is the concrete form of the objective's own warning, and it is recorded in
the TO-01 resource ledger as the reason conversions are entries of their own
rather than parts of a definition. **TO-03 exists so that the next such
conversion is tested before it is published, not withdrawn after.**

## 4 What the first task is, and it is not a measurement

The first thing TO-03 needs is a **declaration**: which costs the horizon is to
be tested against, named before the test.

Four are on record with measurements behind them — remote gate invocations,
Schmidt dimension, ebits, and migration, the last of which has carried a figure
only since 16 December 2026. **None of them has been declared as the referent
of the horizon.** Without that declaration any agreement found is a coincidence
nobody registered and any disagreement is unattributable.

Note what the declaration may not be: a single one. TO-01 refuses a scalar and
refuses a comparison across execution models, and TO-03 inherits both refusals.
The horizon is to be tested against a **vector** of costs and reported as a
vector, and the result may well be that it bounds one of them and not the
others — which would be a finding and not a failure.

## 5 What TO-03 must not assume

- **That a single scalar exists.** TO-01 refuses one for want of a defensible
  architecture-specific basis, and TO-03 may not reintroduce one by using the
  horizon as though it were that scalar.
- **That agreement with one cost is agreement with the system.** This is the
  objective's registered wording and the reason it exists.
- **That disagreement makes the proxy wrong.** A proxy that does not bound
  remote gates may still bound something, and establishing what it bounds is a
  result. The error to avoid is the opposite one: treating it as bounding
  whatever is convenient.
- **That a conversion inherits the standing of the quantity it converts.** §3
  is the worked example.

## 6 What is ripe for registration

A comparison of the horizon against **at least two** declared costs, on the
same circuits, with both costs named in advance, the circuits drawn from a
declared grid, and the outcome reported per cost rather than pooled.

Two existing measurements already supply arms for such a comparison, and a
third circuit family outside QAOA exists to keep the comparison from being a
statement about one family. What is missing is only the advance declaration of
which costs count and what outcome would count as the horizon bounding one of
them — and that, unlike the comparison, can be written before TO-01 is
complete, because it names costs rather than pricing them.

**That declaration is the next deposit TO-03 needs, and it is a protocol.**
This note is not one.
