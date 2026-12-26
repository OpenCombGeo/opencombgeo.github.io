#!/usr/bin/env python3
"""Check an eight-coloring of the infinite Lee-distance-4 graph on Z^3."""
from itertools import product

P = tuple(product(range(2), repeat=3))
S = tuple(p for p in P if sum(p) in (1, 2))
D = tuple((-2 * e, 3 * b, 3 * c) for e, b, c in P)

def plus(x, y):
    return tuple(a + b for a, b in zip(x, y))

def f(x):
    return (5 * x[0] + 4 * x[1] + 2 * x[2]) % 6

def state(x):
    p = tuple(a % 2 for a in x)
    return p, f(tuple((a - b) // 2 for a, b in zip(x, p)))

def maxnorm_a3(x):
    return max(*(abs(a) for a in x), abs(sum(x)))

def shell(r):
    return tuple(
        x for x in product(range(-r, r + 1), repeat=3) if maxnorm_a3(x) == r
    )

def to_a3_first_three(x):
    a, b, c = x
    assert (a + b + c) % 2 == 0
    return (a + b + c) // 2, (a - b - c) // 2, (-a + b - c) // 2

def to_even_lee(x):
    a, b, c = x
    return a + b, a + c, -b - c

assert len(shell(1)) == 18
assert all(f(x) != 0 for x in shell(1))
assert len(S) == 6 and len(D) == 8
palette = {}
for color, d in enumerate(D):
    for p in S:
        q = state(plus(d, p))
        assert q not in palette
        palette[q] = color
assert set(palette) == set(product(P, range(6)))
lee_steps = tuple(
    x for x in product(range(-4, 5), repeat=3) if sum(map(abs, x)) == 4
)
assert len(lee_steps) == 66
a3_steps = shell(2)
assert len(a3_steps) == 66
assert set(map(to_a3_first_three, lee_steps)) == set(a3_steps)
assert set(map(to_even_lee, a3_steps)) == set(lee_steps)

directed = 0
edges = set()
for p, t in sorted(palette):
    representative = (p[0] - 2 * t, p[1], p[2])
    source = state(representative)
    assert source == (p, t)
    for step in a3_steps:
        target = state(plus(representative, step))
        assert palette[source] != palette[target]
        edges.add(tuple(sorted((source, target))))
        directed += 1
assert directed == 3168 and len(edges) == 696
for p in P:
    print("".join(map(str, p)), "".join(str(palette[p, t]) for t in range(6)))
print("All", directed, "state/step pairs proper; quotient has", len(edges), "edges.")
