#!/usr/bin/env python3
"""Replay the exact attainment calculation; the lower proof is analytic."""
from fractions import Fraction as F
from itertools import combinations

normals = [
    (F(1), F(1, 4), F(0)), (F(1), F(-1, 4), F(0)),
    (F(0), F(0), F(1)),
    (F(0), F(4, 5), F(3, 5)), (F(0), F(4, 5), F(-3, 5)),
]
normals += [tuple(-x for x in n) for n in normals]

def intersection(planes):
    m = [list(row) + [F(1)] for row in planes]
    for j in range(3):
        i = next((i for i in range(j, 3) if m[i][j]), None)
        if i is None:
            return None
        m[i], m[j] = m[j], m[i]
        lead = m[j][j]
        m[j] = [v / lead for v in m[j]]
        for k in range(3):
            if k != j:
                f = m[k][j]
                m[k] = [v - f * u for v, u in zip(m[k], m[j])]
    return tuple(row[-1] for row in m)

vertices = set()
for planes in combinations(normals, 3):
    v = intersection(planes)
    if v and all(sum(a*b for a, b in zip(n, v)) <= 1 for n in normals):
        vertices.add(v)

# The rational computation uses U = sqrt(15) X / 4.
representatives = {
    (F(11, 16), F(5, 4), F(0)),
    (F(7, 8), F(1, 2), F(1)),
    (F(1), F(0), F(1)),
}
assert len(vertices) == 16
assert {tuple(abs(a) for a in v) for v in vertices} == representatives
assert all(F(16, 15)*u*u + y*y + z*z == F(31, 15) for u, y, z in vertices)

# The generic-perturbation window and the key exact endpoint.
assert F(16, 15) < F(31, 30)**2
assert F(61, 1861) < F(1, 7)
assert F(30, 31)**2 > F(14, 15)  # 14/15 > cos(pi/12)^2, from sqrt(3) < 26/15
assert F(61, 31**2) < F(13, 50)**2
h = F(1, 4)
assert h + F(1) == F(5, 4) and h + F(1, 4) == F(1, 2)
assert (1-F(3, 5))/F(4, 5) == F(1, 2)
print('Exact attainment: 16 vertices, all of squared norm 31/15.')
