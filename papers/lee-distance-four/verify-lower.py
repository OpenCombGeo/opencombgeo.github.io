#!/usr/bin/env python3
"""Check two weighted independent-set bounds for the even Lee ball of radius 4."""
from collections import Counter
from itertools import product

V = tuple(
    x for x in product(range(-4, 5), repeat=3)
    if sum(abs(t) for t in x) <= 4 and sum(x) % 2 == 0
)
TYPES = (
    (0, 0, 0), (0, 0, 2), (0, 0, 4), (0, 1, 1),
    (0, 1, 3), (0, 2, 2), (1, 1, 2),
)
TYPE_COUNTS = (1, 6, 6, 12, 24, 12, 24)
WEIGHTS = (78, 20, 3, 28, 12, 18, 21)
SMALL_WEIGHTS = (6, 0, 0, 2, 1, 2, 1)
N = len(V)
assert N == 85
type_of = [TYPES.index(tuple(sorted(map(abs, x)))) for x in V]
counts = Counter(type_of)
assert tuple(counts[i] for i in range(len(TYPES))) == TYPE_COUNTS
w1 = [WEIGHTS[t] for t in type_of]
w2 = [SMALL_WEIGHTS[t] for t in type_of]
assert (sum(w1), sum(w2)) == (1560, 102)

# Compatibility edges represent distinct points whose Lee distance is not 4.
adj = [0] * N
distance_four_edges = 0
for i, p in enumerate(V):
    for j in range(i):
        if sum(abs(a - b) for a, b in zip(p, V[j])) == 4:
            distance_four_edges += 1
        else:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
assert distance_four_edges == 1095

def inds(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b

best1 = best2 = nodes = maximal = 0
arg1 = arg2 = 0

def visit(P, X, picked, score1, score2):
    # picked is a clique in the compatibility graph. P and X partition its
    # unpicked common neighbors into unprocessed and processed vertices.
    global best1, best2, nodes, maximal, arg1, arg2
    nodes += 1
    if not P:
        if not X:
            maximal += 1
            if score1 > best1:
                best1, arg1 = score1, picked
            if score2 > best2:
                best2, arg2 = score2, picked
        return
    pivot = max(inds(P | X), key=lambda v: (P & adj[v]).bit_count())
    candidates = P & ~adj[pivot]
    for v in inds(candidates):
        bit = 1 << v
        visit(P & adj[v], X & adj[v], picked | bit, score1 + w1[v], score2 + w2[v])
        P ^= bit
        X |= bit

visit((1 << N) - 1, 0, 0, 0, 0)
assert nodes == 199744 and maximal == 71604
assert best1 == 210 and best2 == 14
for score, mask, weights in ((best1, arg1, w1), (best2, arg2, w2)):
    witness = tuple(inds(mask))
    assert sum(weights[i] for i in witness) == score
    assert all(adj[i] & (1 << j) for i in witness for j in witness if i != j)
    print("Maximum", score, "at", tuple(V[i] for i in witness))
print("N =", N, "edges =", distance_four_edges, "search nodes =", nodes,
      "maximal independent sets =", maximal)
print("Fractional lower bound: 1560/210 = 52/7 > 7.")
