#!/usr/bin/env python3
"""Rational angle enumeration and trig separation for lifted hyperbolic diameters."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial
from functools import lru_cache


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def cross(u, v):
    a, b, c = u
    d, e, f = v
    return (b*f - c*e, c*d - a*f, a*e - b*d)


def sub(u, v):
    return tuple(a-b for a, b in zip(u, v))


def add(u, v):
    return u[0]+v[0], u[1]+v[1]


def mul(u, v):
    vals = [a*b for a in u for b in v]
    return min(vals), max(vals)


def div(u, v):
    assert v[0] > 0
    return mul(u, (1/v[1], 1/v[0]))


def arctan_interval(x, n=14):
    total = sum((-1)**i * x**(2*i+1) / (2*i+1) for i in range(n))
    nxt = total + (-1)**n * x**(2*n+1) / (2*n+1)
    return min(total, nxt), max(total, nxt)


def pi_interval():
    p, q = arctan_interval(Q(1, 5)), arctan_interval(Q(1, 239))
    return (16*p[0]-4*q[1], 16*p[1]-4*q[0])


PI = pi_interval()


@lru_cache(None)
def trig(t, sine):
    """Enclose sin(pi*t) or cos(pi*t) around rational x = lower(pi)*t."""
    assert t >= 0
    lo, hi = t*PI[0], t*PI[1]
    coef = (0, 1, 0, -1) if sine else (1, 0, -1, 0)
    val = sum(coef[i % 4]*lo**i / factorial(i) for i in range(19))
    err = hi-lo + lo**19/factorial(19)
    return val-err, val+err


def cos(t):
    return trig(t, False)


def sin(t):
    return trig(t, True)


COX = Q(1, 7), Q(1, 3), Q(1, 2)
ISO = Q(2, 7), Q(1, 3), Q(1, 3)
M = div(mul(cos(COX[0]), cos(COX[1])),
        mul(sin(COX[0]), sin(COX[1])))
assert M[1] / (1 + M[1]) < cos(Q(949, 3000))[0]


def ch_diam(t):
    a, b, c = sorted(t)
    return div(add(cos(c), mul(cos(a), cos(b))), mul(sin(a), sin(b)))


stars = [
    (i, j, k)
    for i, j, k in product(range(34), range(10), range(7))
    if (i or j or k) and i % 2 == j % 2 == k % 2
    and 2164*i+7623*j+11388*k <= 72000
]
assert len(stars) == 127
points = {}
for u, v, w in combinations(stars, 3):
    d = dot(u, cross(v, w))
    if not d:
        continue
    if d < 0:
        v, w, d = w, v, -d
    n = tuple(2*t for t in cross(sub(v, u), sub(w, u)))
    a, b, c = n
    e = d-a-b-c
    if not (0 < 1000*e <= 51*d and 0 < a <= b <= c):
        continue
    if 9*(a+e) < d or 2*c > d+e:
        continue
    t = tuple(Q(ti, d) for ti in n)
    points[t] = [row for row in stars if dot(row, n) == 2*d]
assert len(points) == 95 and COX in points
below = {}
for t, types in points.items():
    if t == COX:  # equality by the triangle cosine law
        continue
    lo, hi = ch_diam(t)
    if hi < M[0]:
        below[t] = types
    else:
        assert lo > M[1], t
assert below == {
    (Q(9, 63), Q(21, 63), Q(32, 63)): [(0, 6, 0), (1, 1, 3), (14, 0, 0)],
    (Q(6, 45), Q(15, 45), Q(23, 45)): [(0, 6, 0), (1, 1, 3), (10, 2, 0)],
    (Q(9, 45), Q(12, 45), Q(23, 45)): [(1, 1, 3), (2, 6, 0), (10, 0, 0)],
    (Q(7, 27), Q(9, 27), Q(10, 27)): [(0, 6, 0), (2, 0, 4), (5, 1, 1)],
}


rays = [(i, j) for i, j in product(range(8), repeat=2) if 0 < i+j <= 7]
iso_points = set()
for p, q in combinations(rays, 2):
    d = p[0]*q[1] - p[1]*q[0]
    if not d:
        continue
    if d < 0:
        p, q, d = q, p, -d
    a, z = 2*(q[1]-p[1]), 2*(p[0]-q[0])
    e = d-a-z
    if 0 < 1000*e <= 51*d and a > 0 and z > 0 and a*3 <= 2*d and z*3 <= 2*d:
        iso_points.add((Q(a, d), Q(z, 2*d), Q(z, 2*d)))
assert iso_points == {ISO, (Q(2, 3), Q(1, 7), Q(1, 7))}
assert all(t == ISO or ch_diam(t)[0] > M[1] for t in iso_points)
print("Scalene equality:", COX, "strictly below:", sorted(below))
print("Isosceles equality:", ISO, "(all trig comparisons are rational)")
