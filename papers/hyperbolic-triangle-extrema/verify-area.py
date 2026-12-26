#!/usr/bin/env python3
"""Check the small-area angle and vertex lists with exact integers."""
from itertools import combinations, product
from math import gcd


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def cross(u, v):
    a, b, c = u
    d, e, f = v
    return (b * f - c * e, c * d - a * f, a * e - b * d)


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v))


rows = [
    (i, j, k)
    for i, j, k in product(range(23), range(9), range(7))
    if (i or j or k) and i % 2 == j % 2 == k % 2
    and 44*i + 117*j + 164*k <= 1008
]
assert len(rows) == 82
table = {}
for u, v, w in combinations(rows, 3):
    d = dot(u, cross(v, w))
    if not d:
        continue
    if d < 0:
        v, w, d = w, v, -d
    n = tuple(2*t for t in cross(sub(v, u), sub(w, u)))
    a, b, c = n
    e = d-a-b-c
    if not (0 < 42*e <= d and 0 < a <= b <= c):
        continue
    if 9*(a+e) < d or 2*c > d+e:
        continue
    g = gcd(d, a, b, c)
    table[(a//g, b//g, c//g, d//g)] = [
        row for row in rows if dot(row, n) == 2*d
    ]

assert table == {
    (6, 14, 21, 42): [(0, 0, 4), (0, 6, 0), (14, 0, 0)],
    (9, 21, 32, 63): [(0, 6, 0), (1, 1, 3), (14, 0, 0)],
    (6, 15, 23, 45): [(0, 6, 0), (1, 1, 3), (10, 2, 0)],
    (9, 12, 23, 45): [(1, 1, 3), (2, 6, 0), (10, 0, 0)],
}
for angles, vertices in sorted(table.items()):
    print(angles, vertices)
