"""Does the lowest-charge rule survive a cost model shaped like a real network?

Registered run for designs/design_interconnect_cost_EN.md of 28 November 2026
with its addenda 1, 2 and 3 of the same day. Nothing here decides anything
those files left open; the models, the grid, the rule, the gates and the
verdict machinery are all fixed there.

This is run 2. Run 1 is void by the ambiguity bar of section 5 and is reported
in designs/interconnect_cost_run1_void.md, with its store and printout kept
under names carrying run1_void. Rule D of the note excluded a cell whenever the
rule's chosen SET was not unique, which for a separable model is every cell
with a tie in the charge sequence, and in all 2,655 exclusions the tied
candidates had equal cost, so the rule's COST was determined throughout.
Addendum 3 replaces it with rule D', which reports a bracket instead of
excluding, and which was written after run 1 and in knowledge of its figures -
disclosed in its section 1.

    python3 interconnect_cost.py --gates     the verification gates
    python3 interconnect_cost.py --run       the registered run
    python3 interconnect_cost.py --report    verdicts from the store
    python3 interconnect_cost.py            gates, then run, then report

What is being tested. addendum 2 of design_hypercube_global_qubits_EN.md proved
that on a hypercube with declared hop costs the cost of a global set is
separable, so the lowest-degree rule is exactly optimal and there is nothing to
search. That proof is about one network. These four models are shaped like
networks that exist, and the question is whether the structure of the result
survives the step.

Cost models, in units of 2^(n-2) amplitude-hops. ch(v) is the M1 charge of
qubit v: twice its rotation count, plus its CNOT-target count, plus the number
of exchange gates touching it. P(S) is the number of exchange gates with both
qubits in S. q(a,b) counts charging gates acting on exactly the pair {a,b}.

    M1  reference, the hypercube hop model
        cost(S) = sum of ch(v) over v in S                             separable

    M2  uniform bandwidth: volume charged, distance not, so a two-global
        exchange pays once rather than twice (addendum 1 section 2)
        cost(S) = sum of ch(v) - P(S)                               NOT separable

    M3  two tiers, k = 2 intra-node slots, one weighted hop per dimension, the
        slot assignment taken as the scheduler's minimum (addendum 1 section 3)
        cost(S) = W * sum ch(v) - (W-1) * (sum of the k largest ch in S)
                                                                      separable

    M4  M3 with a fusion credit for a charging gate whose both qubits sit in
        intra-node slots (addendum 1 section 4)
        cost(S) = W * sum ch(v)
                  - max over pairs {a,b} in S of
                    [ (W-1)*(ch(a)+ch(b)) + lambda*q(a,b) ]        NOT separable

Ground truth is exhaustive enumeration of every subset, never a heuristic.
The relabelling gate is section 5 of the note, read as addendum 3 reads it: the
rule's selection is T, so that is what must not move. The degeneracy rule is
addendum 1 section 5 and the indifference rule addendum 3 section 3. Verdicts
follow design_resolution_limit_EN.md with a granularity of one unit and a floor
of five units, and `not evaluable` is kept strictly apart from `unresolved`.

Run from the calculations/ directory of the repository.

Ramon Schweiss, QWeb (c) Research, 28 November 2026.
"""
import itertools
import json
import math
import os
import sys
import time

import numpy as np

import partition_topology as pt

# ---------------------------------------------------------------- registered
SIZES = (16, 20, 24)                  # section 7 of the note
GS = (4, 8, 12)                       # 16, 256 and 4096 nodes
SEEDS = tuple(range(10))              # where a family is random
K_INTRA = 2                           # intra-node slots, section 2
W_INTER = (4, 10, 25)                 # declared grid, not fitted
LAMBDAS = (0.25, 0.5)                 # declared, not fitted
DENSITY = 1.5                         # published, for the CNOT family
PUB_SEEDS = (0, 1, 2)                 # published seed set, addendum 2
PUB_TOPO = ("random", "ring", "path", "regular", "scale-free", "community",
            "grid")
HEA_DEPTH = 3
RANDOM_DEPTH = 8
QAOA_DEGREE = 3
G_UNIT = 1.0                          # granularity: one communicating gate
U_MIN = 5                             # resolution rule floor
BOOT = 2000
PERMS = 20                            # relabelling gate
PERM_SEED = 20261128                  # declared
AMBIG_MAX = 0.20                      # one cell in five
N_RANDOM = 20                         # draws of the random arm, H4
BLOCK = 10_000_000                    # section 7: block above this, never sample

STORE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "interconnect_cost_store.json")


# ------------------------------------------------------------------ circuits
# A gate is (kind, qubits) with kind in {"diag", "rot", "cnot", "xy"}.
# "diag" is any gate diagonal in the computational basis and costs nothing
# wherever it sits; "rot" is a non-diagonal single-qubit gate.

def toffoli(a, b, c):
    """The standard six-CNOT decomposition, so that no gate leaves the model."""
    return [("rot", (c,)), ("cnot", (b, c)), ("diag", (c,)), ("cnot", (a, c)),
            ("diag", (c,)), ("cnot", (b, c)), ("diag", (c,)), ("cnot", (a, c)),
            ("diag", (b,)), ("diag", (c,)), ("rot", (c,)), ("cnot", (a, b)),
            ("diag", (b,)), ("cnot", (a, b)), ("diag", (a,))]


def c_qft(n):
    """Textbook QFT without the final bit reversal: Hadamards and phases.

    The final swap network is left out, and that is declared rather than
    convenient: a SWAP between two global qubits is a relabelling of node
    addresses and costs nothing, so including it would charge for a move no
    implementation has to make.
    """
    g = []
    for j in range(n):
        g.append(("rot", (j,)))
        for k in range(j + 1, n):
            g.append(("diag", (j, k)))
    return g


def c_adder(n):
    """Cuccaro ripple-carry adder on two m-bit operands, n = 2m + 2.

    The circuit of the published 50-qubit case study, where swapping the two
    registers cut the runtime from 1996 to 1193 seconds.
    """
    m = (n - 2) // 2
    a = list(range(m))
    b = list(range(m, 2 * m))
    cin, cout = 2 * m, 2 * m + 1
    g, c = [], cin
    for i in range(m):                                  # MAJ chain
        g += [("cnot", (a[i], b[i])), ("cnot", (a[i], c))]
        g += toffoli(c, b[i], a[i])
        c = a[i]
    g.append(("cnot", (a[m - 1], cout)))
    for i in range(m - 1, -1, -1):                      # UMA chain
        c = a[i - 1] if i else cin
        g += toffoli(c, b[i], a[i])
        g += [("cnot", (a[i], c)), ("cnot", (c, b[i]))]
    return g


def c_qaoa(n, seed):
    """One QAOA layer on a near-3-regular graph: diagonal couplings, one mixer."""
    E = pt.make_graph("regular", n, QAOA_DEGREE * n // 2, seed)
    if E is None:
        return None
    return ([("diag", (u, v)) for u, v in E]
            + [("rot", (q,)) for q in range(n)])


def c_hea(n, entangler):
    """Hardware-efficient ansatz: rotations, then a ring ladder, three times."""
    g = []
    for _ in range(HEA_DEPTH):
        g += [("rot", (q,)) for q in range(n)]
        g += [(entangler, (i, (i + 1) % n)) for i in range(n)]
    return g


def c_random(n, seed):
    """Depth-8 random circuit: a random pairing per layer, a random gate per pair."""
    rng = np.random.default_rng(20261128_000 + seed)
    kinds = ("cnot", "xy", "diag")
    g = []
    for _ in range(RANDOM_DEPTH):
        g += [("rot", (q,)) for q in range(n)]
        p = rng.permutation(n)
        for i in range(0, n - 1, 2):
            g.append((kinds[int(rng.integers(3))], (int(p[i]), int(p[i + 1]))))
    return g


def c_cnot_published(n, topo, seed):
    """The published oriented-CNOT family, addendum 2: one CNOT per edge."""
    E = pt.make_graph(topo, n, int(round(DENSITY * n)), seed)
    if E is None:
        return None
    return ([("cnot", (min(u, v), max(u, v))) for u, v in E]
            + [("rot", (q,)) for q in range(n)])


def c_xy_published(n, topo, seed):
    """The published XX+YY family. Used only by the verification gate."""
    E = pt.make_graph(topo, n, int(round(DENSITY * n)), seed)
    if E is None:
        return None
    return ([("xy", (u, v)) for u, v in E]
            + [("rot", (q,)) for q in range(n)])


def instances(n):
    """Every declared instance at register size n. addendum 2 section 5."""
    out = [("qft", "separable", "qft", -1, c_qft(n)),
           ("adder", "separable", "adder", -1, c_adder(n)),
           ("hea-cnot", "separable", "hea-cnot", -1, c_hea(n, "cnot"))]
    for sd in SEEDS:
        gs = c_qaoa(n, sd)
        if gs is not None:
            out.append(("qaoa", "separable", f"qaoa/s{sd}", sd, gs))
    for topo in PUB_TOPO:
        for sd in PUB_SEEDS:
            gs = c_cnot_published(n, topo, sd)
            if gs is not None:
                out.append(("cnot-pub", "separable", f"cnot-pub/{topo}/s{sd}",
                            sd, gs))
    for sd in SEEDS:
        out.append(("random", "exchange", f"random/s{sd}", sd, c_random(n, sd)))
    return out


# ------------------------------------------------------------------- charges
def charges(gates, n):
    """ch(v), the exchange pairs and the charging pairs of one circuit."""
    a = np.zeros(n)                       # 2 * rotations + CNOT targets
    xt = np.zeros(n)                      # exchange gates touching v
    C = np.zeros((n, n))                  # exchange gates per pair
    Q = np.zeros((n, n))                  # charging gates per pair
    for kind, qs in gates:
        if kind == "diag":
            continue
        if kind == "rot":
            a[qs[0]] += 2
        elif kind == "cnot":
            c, t = qs
            a[t] += 1
            Q[c, t] += 1
            Q[t, c] += 1                  # charges whenever the target is global
        elif kind == "xy":
            u, v = qs
            xt[u] += 1
            xt[v] += 1
            C[u, v] += 1
            C[v, u] += 1
            Q[u, v] += 1
            Q[v, u] += 1
        else:
            raise ValueError(kind)
    return a + xt, C, Q


def permuted(gates, p):
    """Relabel the qubits of a circuit: qubit v becomes qubit p[v]."""
    return [(k, tuple(int(p[q]) for q in qs)) for k, qs in gates]


# ------------------------------------------------------------------- subsets
_MASK_CACHE = {}


def masks_of(n, g):
    """Every subset of size g as a bit mask. Cached, since instances share them."""
    key = (n, g)
    if key not in _MASK_CACHE:
        total = math.comb(n, g)
        if total > BLOCK:
            raise RuntimeError(f"C({n},{g}) = {total} exceeds the block size; "
                               "section 7 requires blocks, never sampling")
        m = np.fromiter(
            (sum(1 << v for v in S) for S in itertools.combinations(range(n), g)),
            dtype=np.int64, count=total)
        _MASK_CACHE.clear()               # one (n, g) at a time, for memory
        _MASK_CACHE[key] = m
    return _MASK_CACHE[key]


def bits_of(masks, v):
    return (masks >> v) & 1


def mask_to_set(m, n):
    return tuple(v for v in range(n) if (m >> v) & 1)


# --------------------------------------------------------------- the models
def ch_sum(masks, ch, n):
    out = np.zeros(len(masks), dtype=np.float32)
    for v in range(n):
        if ch[v]:
            out += np.float32(ch[v]) * bits_of(masks, v)
    return out


def p_term(masks, C, n):
    """P(S): exchange gates with both qubits in S."""
    out = np.zeros(len(masks), dtype=np.float32)
    for u in range(n):
        for v in range(u + 1, n):
            if C[u, v]:
                out += np.float32(C[u, v]) * (bits_of(masks, u)
                                              & bits_of(masks, v))
    return out


def best_pair(masks, pairs, values):
    """max of values over the pairs contained in S, for every S.

    Walks the pairs in descending value and drops the subsets already
    resolved, so the work is proportional to how soon a contained pair is
    found rather than to the number of pairs. Exact, not an approximation.
    """
    order = np.argsort(-values, kind="stable")
    out = np.empty(len(masks), dtype=np.float32)
    idx = np.arange(len(masks))
    cur = masks
    for i in order:
        a, b = pairs[i]
        hit = (((cur >> a) & 1) & ((cur >> b) & 1)).astype(bool)
        if hit.any():
            out[idx[hit]] = values[i]
            keep = ~hit
            idx, cur = idx[keep], cur[keep]
            if len(idx) == 0:
                return out
    raise RuntimeError("a subset contained no pair; g must be at least 2")


ALL_PAIRS = {}


def pairs_of(n):
    if n not in ALL_PAIRS:
        ALL_PAIRS[n] = np.array(list(itertools.combinations(range(n), 2)))
    return ALL_PAIRS[n]


def model_costs(masks, ch, C, Q, n):
    """Every declared model on every subset. Returns {name: cost array}.

    float32 throughout, and that is exact rather than close: every quantity
    here is an integer multiple of the smallest declared lambda, 0.25, and
    stays far below 2^24, so float32 represents all of them without rounding.
    The comparisons below are therefore comparisons of exact values.
    """
    pr = pairs_of(n)
    CH = ch_sum(masks, ch, n)
    PEX = p_term(masks, C, n)
    top = best_pair(masks, pr, ch[pr[:, 0]] + ch[pr[:, 1]])
    out = {"M1": CH, "M2": CH - PEX}
    for W in W_INTER:
        out[f"M3_W{W}"] = W * CH - (W - 1) * top
        for lam in LAMBDAS:
            val = (W - 1) * (ch[pr[:, 0]] + ch[pr[:, 1]]) + lam * Q[pr[:, 0],
                                                                   pr[:, 1]]
            out[f"M4_W{W}_l{lam}"] = W * CH - best_pair(masks, pr, val)
    return out


def cost_direct(gates, S, n, model, W=None, lam=None):
    """The same cost, written gate by gate instead of in closed form.

    Used only by the verification gates. For M3 and M4 it enumerates the
    assignments of the intra-node slots rather than using the closed form, so
    that the closed form of addendum 1 sections 3 and 4 is checked and not
    assumed.
    """
    Ss = set(S)
    if model in ("M1", "M2"):
        c = 0.0
        for kind, qs in gates:
            if kind == "diag":
                continue
            if kind == "rot":
                c += 2 if qs[0] in Ss else 0
            elif kind == "cnot":
                c += 1 if qs[1] in Ss else 0
            elif kind == "xy":
                k = (qs[0] in Ss) + (qs[1] in Ss)
                if k == 1:
                    c += 1
                elif k == 2:
                    c += 2 if model == "M1" else 1
        return c
    best = None
    for A in itertools.combinations(sorted(Ss), K_INTRA):
        As = set(A)

        def w(q):
            return 1.0 if q in As else float(W)

        c = 0.0
        for kind, qs in gates:
            if kind == "diag":
                continue
            if kind == "rot":
                if qs[0] in Ss:
                    c += 2 * w(qs[0])
            elif kind == "cnot":
                if qs[1] in Ss:
                    c += w(qs[1])
                    if model == "M4" and qs[0] in As and qs[1] in As:
                        c -= lam
            elif kind == "xy":
                u, v = qs
                if u in Ss and v in Ss:
                    c += w(u) + w(v)
                    if model == "M4" and u in As and v in As:
                        c -= lam
                elif u in Ss:
                    c += w(u)
                elif v in Ss:
                    c += w(v)
        best = c if best is None or c < best else best
    return best


# ---------------------------------------------------------------- rule D'
def tie_set(ch, n, g):
    """T: every subset of size g attaining the minimum charge sum, as masks."""
    order = np.sort(ch)
    thr = order[g - 1]
    below = [v for v in range(n) if ch[v] < thr]
    tied = [v for v in range(n) if ch[v] == thr]
    k = g - len(below)
    base = sum(1 << v for v in below)
    return np.fromiter((base + sum(1 << v for v in pick)
                        for pick in itertools.combinations(tied, k)),
                       dtype=np.int64, count=math.comb(len(tied), k))


def indifferent(ch):
    """A flat charge vector: T is the whole subset space and the rule selects
    nothing. addendum 3 section 3 sets such a cell apart rather than measuring
    it, because optimality of a rule that makes no selection is empty."""
    return len(set(np.asarray(ch).tolist())) == 1


def rule_losses(ch, C, Q, n, g, model, opt):
    """Rule D' of addendum 3: the rule selects T and nothing finer.

    It is not given a look at the cost function to break its own ties, so what
    a scheduler following it pays is a bracket and not a number:

        optimistic loss  = min over T of cost - optimum
        pessimistic loss = max over T of cost - optimum

    An exactness claim is read on the pessimistic loss, a failure claim on the
    optimistic one - in both cases the reading that is harder on the claim.
    No cell is excluded for a tie, which is why this function has no ambiguity
    branch and rule D's had one.
    """
    T = tie_set(ch, n, g)
    cost = model_costs(T, ch, C, Q, n)[model]
    return float(cost.min()) - opt, float(cost.max()) - opt, len(T)


def relabellings(gates, n, rng):
    """The twenty relabelled copies of one circuit, charges and all.

    Built once per circuit and reused for every g and every model, because the
    relabelling does not depend on either. The charges are rebuilt from the
    relabelled gate list rather than permuted afterwards, so that a
    label-dependent step inside charges() would show up in the gate.
    """
    out = []
    for _ in range(PERMS):
        p = rng.permutation(n)
        chp, Cp, Qp = charges(permuted(gates, p), n)
        inv = np.empty(n, dtype=int)
        inv[p] = np.arange(n)
        out.append((inv, chp, Cp, Qp))
    return out


def relabel_gate(rel, n, g, base_T):
    """Section 5, as rule D' reads it: the selected set T must not move.

    Under rule D' the rule's selection is T itself, so that is what the gate
    checks. It depends on the charge vector alone, not on the model, so it runs
    once per circuit and value of g rather than once per model. 'moved' voids
    the run.
    """
    for inv, chp, _Cp, _Qp in rel:
        back = {sum(1 << int(inv[v]) for v in mask_to_set(int(m), n))
                for m in tie_set(chp, n, g)}
        if back != base_T:
            return "moved"
    return "ok"


# ------------------------------------------------------------- verification
def gate_closed_form():
    """The published closed form, and corrected M2, on the published instances."""
    bad_m1 = bad_m2 = cells = 0
    for n in (12, 16, 20):
        m = int(round(DENSITY * n))
        for topo in PUB_TOPO:
            for sd in (0, 1, 2):
                E = pt.make_graph(topo, n, m, sd)
                if E is None:
                    continue
                deg = np.zeros(n)
                ind = np.zeros(n)
                for u, v in E:
                    deg[u] += 1
                    deg[v] += 1
                    ind[max(u, v)] += 1
                for build, weight in ((c_xy_published, deg),
                                      (c_cnot_published, ind)):
                    gs = build(n, topo, sd)
                    ch, C, Q = charges(gs, n)
                    for g in (2, 3, 4):
                        cells += 1
                        ms = masks_of(n, g)
                        cst = model_costs(ms, ch, C, Q, n)
                        want = np.zeros(len(ms))
                        for v in range(n):
                            want += weight[v] * bits_of(ms, v)
                        want += 2 * g
                        bad_m1 += int((np.abs(cst["M1"] - want) > 1e-9).sum())
                        w2 = want - p_term(ms, C, n)
                        bad_m2 += int((np.abs(cst["M2"] - w2) > 1e-9).sum())
    print(f"    cells checked                             {cells}")
    print(f"    subsets where M1 left the closed form     {bad_m1}")
    print(f"    subsets where M2 left its closed form     {bad_m2}")
    return bad_m1 + bad_m2


def gate_direct_agreement():
    """The closed forms against a gate-by-gate evaluation, on a declared sample."""
    rng = np.random.default_rng(PERM_SEED + 7)
    bad = 0
    n, g = 16, 4
    ms = masks_of(n, g)
    for name, _grp, label, _sd, gs in instances(n):
        ch, C, Q = charges(gs, n)
        cst = model_costs(ms, ch, C, Q, n)
        pick = rng.choice(len(ms), size=12, replace=False)
        for i in pick:
            S = mask_to_set(int(ms[i]), n)
            for model, kw in (("M1", {}), ("M2", {}),
                              ("M3", dict(W=W_INTER[1])),
                              ("M4", dict(W=W_INTER[1], lam=LAMBDAS[0]))):
                key = {"M1": "M1", "M2": "M2",
                       "M3": f"M3_W{W_INTER[1]}",
                       "M4": f"M4_W{W_INTER[1]}_l{LAMBDAS[0]}"}[model]
                want = cost_direct(gs, S, n, model, **kw)
                if abs(float(cst[key][i]) - want) > 1e-9:
                    bad += 1
                    print(f"      {label} {model} S={S}: closed form "
                          f"{float(cst[key][i])} vs gate by gate {want}")
    print(f"    disagreeing (instance, subset, model) triples   {bad}")
    return bad


def gate_controls_flat():
    """QFT, the QAOA layer and the CNOT ladder must be flat under M1, M2, M3."""
    bad = 0
    for n in SIZES:
        for name, _grp, label, _sd, gs in instances(n):
            if name not in ("qft", "qaoa", "hea-cnot"):
                continue
            ch, C, Q = charges(gs, n)
            for g in GS:
                cst = model_costs(masks_of(n, g), ch, C, Q, n)
                for key, c in cst.items():
                    if key.startswith("M4"):
                        continue
                    if c.max() - c.min() > 1e-9:
                        bad += 1
                        print(f"      {label} n={n} g={g} {key} is not flat: "
                              f"{c.min()} .. {c.max()}")
    print(f"    control cells that were not flat          {bad}")
    return bad


def gate_tie_set():
    """tie_set must be exactly the minimum-charge subsets of the full array."""
    bad = 0
    n = 16
    for g in GS:
        ms = masks_of(n, g)
        for _name, _grp, label, _sd, gs in instances(n):
            ch, _C, _Q = charges(gs, n)
            CH = ch_sum(ms, ch, n)
            want = set(ms[CH <= CH.min() + 1e-12].tolist())
            got = set(tie_set(ch, n, g).tolist())
            if want != got:
                bad += 1
                print(f"      {label} n={n} g={g}: |T| {len(got)} vs {len(want)}")
    print(f"    cells where T disagreed with enumeration  {bad}")
    return bad


def gates():
    print("Gate 1 - the published closed form, and corrected M2")
    b1 = gate_closed_form()
    print("\nGate 2 - closed forms against a gate-by-gate evaluation")
    b2 = gate_direct_agreement()
    print("\nGate 3 - the three control families are flat")
    b3 = gate_controls_flat()
    print("\nGate 4 - the tie set T against the full enumeration")
    b4 = gate_tie_set()
    ok = not (b1 or b2 or b3 or b4)
    print("\n  " + ("all gates pass" if ok
                    else "A GATE FAILED - the run is void"))
    return 0 if ok else 1


# -------------------------------------------------------------------- the run
def run():
    rng_perm = np.random.default_rng(PERM_SEED)
    recs, t0 = [], time.time()
    for n in SIZES:
        inst = instances(n)
        prepared = []
        for name, grp, label, sd, gs in inst:
            ch, C, Q = charges(gs, n)
            prepared.append((name, grp, label, sd, gs, ch, C, Q,
                             relabellings(gs, n, rng_perm)))
        for g in GS:
            ms = masks_of(n, g)
            for name, grp, label, sd, gs, ch, C, Q, rel in prepared:
                cst = model_costs(ms, ch, C, Q, n)
                rng = np.random.default_rng((n, g, sd + 2, len(label)))
                draws = np.array([sum(1 << int(v) for v in
                                      rng.choice(n, size=g, replace=False))
                                  for _ in range(N_RANDOM)], dtype=np.int64)
                rcst = model_costs(draws, ch, C, Q, n)
                rec = dict(family=name, group=grp, label=label, n=n, g=g,
                           seed=sd, models={})
                indiff = indifferent(ch)
                if not indiff:
                    base_T = {int(m) for m in tie_set(ch, n, g)}
                    if relabel_gate(rel, n, g, base_T) == "moved":
                        print("  INVALIDATING CONDITION: a relabelling moved "
                              f"the rule's selection at {label} n={n} g={g}.")
                        print("  This run is void. Nothing is written.")
                        return 2
                for key, c in cst.items():
                    opt = float(c.min())
                    if c.max() - opt <= 1e-9:
                        rec["models"][key] = dict(degenerate=True, opt=opt)
                        continue
                    entry = dict(degenerate=False, opt=opt,
                                 rand=float(rcst[key].mean()),
                                 spread=float(c.max() - opt))
                    if indiff:
                        entry.update(indifferent=True,
                                     tsize=math.comb(n, g))
                    else:
                        lo, hi, tsz = rule_losses(ch, C, Q, n, g, key, opt)
                        entry.update(indifferent=False, tsize=int(tsz),
                                     loss_opt=lo, loss_pess=hi)
                    rec["models"][key] = entry
                recs.append(rec)
            print(f"  n={n:>2} g={g:>2} done, {len(inst)} instances, "
                  f"{time.time() - t0:7.1f}s elapsed")
    with open(STORE, "w", encoding="utf-8") as fh:
        json.dump(recs, fh, indent=1, sort_keys=True)
    print(f"\n  {len(recs)} records written to {os.path.basename(STORE)}")
    return 0


# ----------------------------------------------------------------- the report
def verdict(d, lo, hi, units):
    if units < U_MIN:
        return "not evaluable", f"fewer than {U_MIN} units"
    t1 = abs(d) >= G_UNIT
    t2 = (lo > 0) == (hi > 0)
    if t1 and t2:
        return "resolved", ""
    if not t1:
        return "unresolved", "below one granularity step"
    return "unresolved", "interval covers zero"


def boot(vals, rng):
    v = np.asarray(vals, float)
    if len(v) == 0:
        return 0.0, 0.0, 0.0
    draws = rng.integers(0, len(v), size=(BOOT, len(v)))
    means = v[draws].mean(1)
    return (float(v.mean()), float(np.percentile(means, 2.5)),
            float(np.percentile(means, 97.5)))


def cells(recs, key, group=None, n=None, family=None):
    out = []
    for r in recs:
        if group and r["group"] != group:
            continue
        if n and r["n"] != n:
            continue
        if family and r["family"] != family:
            continue
        e = r["models"].get(key)
        if e and not e["degenerate"] and not e.get("indifferent"):
            out.append((r, e))
    return out


def indiff_share(recs, key, n=None):
    """The indifferent share over the non-degenerate cells. Section 5's bar,
    which under rule D' is the only thing that can trigger it."""
    ind = tot = 0
    for r in recs:
        if n and r["n"] != n:
            continue
        e = r["models"].get(key)
        if not e or e["degenerate"]:
            continue
        tot += 1
        if e.get("indifferent"):
            ind += 1
    return (ind / tot if tot else 0.0), ind, tot


def over_bar(recs, key, n=None):
    return indiff_share(recs, key, n)[0] > AMBIG_MAX


def report():
    with open(STORE, encoding="utf-8") as fh:
        recs = json.load(fh)
    rng = np.random.default_rng(PERM_SEED + 1)
    print(__doc__)

    keys = ["M1", "M2"] + [f"M3_W{W}" for W in W_INTER] \
        + [f"M4_W{W}_l{l}" for W in W_INTER for l in LAMBDAS]

    print("1 - The grid, and what fell out of it")
    print("-" * 78)
    print(f"  {'model':16s} {'cells':>6s} {'degenerate':>11s} "
          f"{'indifferent':>12s} {'measured':>9s} {'ind share':>10s}")
    for key in keys:
        tot = deg = ind = 0
        for r in recs:
            e = r["models"].get(key)
            if not e:
                continue
            tot += 1
            if e["degenerate"]:
                deg += 1
            elif e.get("indifferent"):
                ind += 1
        meas = tot - deg - ind
        share = ind / (tot - deg) if tot - deg else 0.0
        flag = "  OVER THE BAR" if share > AMBIG_MAX else ""
        print(f"  {key:16s} {tot:>6d} {deg:>11d} {ind:>12d} {meas:>9d} "
              f"{share:>10.2f}{flag}")

    print("\n  Where the rule selects nothing, by family (indifferent cells):")
    per = {}
    for r in recs:
        for e in r["models"].values():
            if e.get("indifferent"):
                per[r["family"]] = per.get(r["family"], 0) + 1
    if not per:
        print("    nowhere; every non-degenerate cell had a charge vector that "
              "selects.")
    for k, v in sorted(per.items(), key=lambda kv: -kv[1]):
        print(f"    {v:>5}  {k}")

    print("\n  The size of T, the rule's selection, where it is not everything:")
    ts = [e["tsize"] for r in recs for e in r["models"].values()
          if not e["degenerate"] and not e.get("indifferent")]
    if ts:
        print(f"    median {int(np.median(ts))}, largest {max(ts)}, "
              f"unique in {sum(1 for t in ts if t == 1)} of {len(ts)} cells")

    print("\n  The bar of section 5, per model and per size "
          f"(one cell in five, {AMBIG_MAX:.2f}):")
    print(f"    {'model':16s} " + " ".join(f"{'n=' + str(n):>12s}"
                                           for n in SIZES))
    for key in keys:
        row = []
        for n in SIZES:
            sh, ind, tot = indiff_share(recs, key, n)
            row.append(f"{ind:>4d}/{tot:<3d} {'!!' if sh > AMBIG_MAX else '  '}")
        print(f"    {key:16s} " + " ".join(f"{c:>12s}" for c in row))
    print("    '!!' marks a size the registered bar reports NOT EVALUABLE.")

    print("\n  Which families were degenerate, by model group:")
    for fam in ("qft", "qaoa", "hea-cnot", "adder", "cnot-pub", "random"):
        line = []
        for key in ("M1", "M2", f"M3_W{W_INTER[0]}",
                    f"M4_W{W_INTER[0]}_l{LAMBDAS[0]}"):
            cs = [r["models"][key] for r in recs
                  if r["family"] == fam and key in r["models"]]
            if not cs:
                continue
            d = sum(1 for e in cs if e["degenerate"])
            line.append(f"{key} {d}/{len(cs)}")
        print(f"    {fam:10s} " + "   ".join(line))

    print("\n\n2 - H1: is the rule exactly optimal under M3?")
    print("-" * 78)
    print("  Read on the PESSIMISTIC loss (addendum 3): a cell counts as")
    print("  optimal only if every tied member of T attains the optimum.")
    print(f"  {'model':16s} {'n':>4s} {'cells':>6s} {'rule optimal':>13s} "
          f"{'misses':>7s} {'worst loss':>11s}  H1")
    h1 = []
    for W in W_INTER:
        key = f"M3_W{W}"
        for n in SIZES:
            if over_bar(recs, key, n):
                print(f"  {key:16s} {n:>4d} {'-':>6s} {'-':>13s} {'-':>7s} "
                      f"{'-':>11s}  not evaluable (section 5 bar)")
                h1.append("not evaluable")
                continue
            cs = cells(recs, key, n=n)
            if len(cs) < U_MIN:
                print(f"  {key:16s} {n:>4d} {len(cs):>6d} {'-':>13s} {'-':>7s} "
                      f"{'-':>11s}  not evaluable (under {U_MIN} cells)")
                h1.append("not evaluable")
                continue
            miss = [e for _r, e in cs if e["loss_pess"] > 1e-9]
            worst = max((e["loss_pess"] for _r, e in cs), default=0.0)
            h1.append("holds" if not miss else "FAILS")
            print(f"  {key:16s} {n:>4d} {len(cs):>6d} "
                  f"{len(cs) - len(miss):>13d} {len(miss):>7d} "
                  f"{worst:>11.2f}  {h1[-1]}")
    if "FAILS" in h1:
        print("\n  H1: REFUTED")
    elif "holds" in h1:
        print("\n  H1: holds wherever it is evaluable")
    else:
        print("\n  H1: not evaluable anywhere")

    print("\n\n3 - H2: does M2 break the rule in the exchange group?")
    print("-" * 78)
    print("  Read on the OPTIMISTIC loss (addendum 3): a cell counts as broken")
    print("  only if even the best tied member of T loses.")
    print(f"  {'n':>4} {'cells':>6} {'misses':>7} {'median loss':>12} "
          f"{'mean':>7} {'95% interval':>20} {'verdict':>14}")
    for n in SIZES:
        if over_bar(recs, "M2", n):
            print(f"  {n:>4} {'-':>6} {'-':>7} {'-':>12} {'-':>7} "
                  f"{'-':>20} {'not evaluable':>14}  section 5 bar")
            continue
        cs = cells(recs, "M2", group="exchange", n=n)
        miss = [e["loss_opt"] for _r, e in cs if e["loss_opt"] > 1e-9]
        if len(cs) < U_MIN:
            print(f"  {n:>4} {len(cs):>6} {'-':>7} {'-':>12} {'-':>7} "
                  f"{'-':>20} {'not evaluable':>14}")
            continue
        if not miss:
            print(f"  {n:>4} {len(cs):>6} {0:>7} {'-':>12} {'-':>7} "
                  f"{'-':>20} {'H2 FAILS here':>14}")
            continue
        d, lo, hi = boot(miss, rng)
        v, w = verdict(float(np.median(miss)), lo, hi, len(miss))
        print(f"  {n:>4} {len(cs):>6} {len(miss):>7} "
              f"{np.median(miss):>12.2f} {d:>7.2f} "
              f"  [{lo:>+7.2f}, {hi:>+7.2f}] {v:>14}  {w}")

    print("\n\n4 - H3: does M4 break the rule in the separable group?")
    print("-" * 78)
    print("  Read on the OPTIMISTIC loss, as H2 is.")
    print(f"  {'model':20s} {'n':>4} {'cells':>6} {'misses':>7} "
          f"{'median loss':>12} {'verdict':>14}")
    for W in W_INTER:
        for lam in LAMBDAS:
            key = f"M4_W{W}_l{lam}"
            for n in SIZES:
                if over_bar(recs, key, n):
                    print(f"  {key:20s} {n:>4} {'-':>6} {'-':>7} {'-':>12} "
                          f"{'not evaluable':>14}  section 5 bar")
                    continue
                cs = cells(recs, key, group="separable", n=n)
                miss = [e["loss_opt"] for _r, e in cs if e["loss_opt"] > 1e-9]
                if len(cs) < U_MIN:
                    print(f"  {key:20s} {n:>4} {len(cs):>6} {'-':>7} "
                          f"{'-':>12} {'not evaluable':>14}")
                    continue
                if not miss:
                    print(f"  {key:20s} {n:>4} {len(cs):>6} {0:>7} "
                          f"{'-':>12} {'H3 FAILS here':>14}")
                    continue
                d, lo, hi = boot(miss, rng)
                v, _w = verdict(float(np.median(miss)), lo, hi, len(miss))
                print(f"  {key:20s} {n:>4} {len(cs):>6} {len(miss):>7} "
                      f"{np.median(miss):>12.2f} {v:>14}")

    print("\n\n5 - H4: does the rule's advantage over a random choice grow with g?")
    print("-" * 78)
    print(f"  {'model':16s} " + " ".join(f"{'g=' + str(g):>12s}" for g in GS)
          + "   H4")
    for key in ("M1", "M2", f"M3_W{W_INTER[1]}",
                f"M4_W{W_INTER[1]}_l{LAMBDAS[1]}"):
        vals = []
        for g in GS:
            cs = [e for r, e in cells(recs, key) if r["g"] == g]
            ok = len(cs) >= U_MIN and not any(over_bar(recs, key, n)
                                              for n in SIZES)
            vals.append(float(np.mean([e["rand"] - e["opt"] for e in cs]))
                        if ok else float("nan"))
        if any(np.isnan(vals)):
            print(f"  {key:16s} " + " ".join(f"{'-':>12s}" for _ in vals)
                  + "   not evaluable")
            continue
        grows = all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
        print(f"  {key:16s} " + " ".join(f"{v:>12.2f}" for v in vals)
              + f"   {'holds' if grows else 'FAILS'}")

    print("\n\n6 - What this run does not show")
    print("-" * 78)
    print("  Every figure above is a figure about a model, not about a machine.")
    print("  There is no contention here, no overlap of communication with")
    print("  computation, no byte-level state encoding, one topology family per")
    print("  model and no routing. What can be settled here is whether the")
    print("  structure of the published result - separability, and with it the")
    print("  exact optimality of a charge rule - survives the step away from the")
    print("  hypercube. Whether the rule saves wall-clock time on 4096 nodes")
    print("  cannot be settled here and is not claimed.")
    print("  If H1 holds and a breaker fails, the reading is not that the rule")
    print("  works on real machines. It is that no model examined here broke it.")
    return 0


def main():
    if "--gates" in sys.argv:
        return gates()
    if "--run" in sys.argv:
        return run()
    if "--report" in sys.argv:
        return report()
    print("Registered run: interconnect cost models, 28 November 2026")
    print("-" * 78)
    rc = gates()
    if rc:
        return rc
    print()
    rc = run()
    if rc:
        return rc
    print()
    return report()


if __name__ == "__main__":
    sys.exit(main())
