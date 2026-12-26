"""Exact verifier for nine-coloring: 126 rational unit rays, scaled by two."""
from itertools import combinations, product
from collections import Counter

axes = [tuple(2 * (j == i) for j in range(6)) for i in range(6)]
supports = list(combinations(range(6), 4))
signs = list(product((-1, 1), repeat=3))
vertices = axes + [tuple((1, *s)[I.index(j)] if j in I else 0
                         for j in range(6))
                   for I in supports for s in signs]
colors = [6,4,5,1,2,3,1,6,5,4,4,5,8,7,8,9,4,5,5,4,7,6,9,3,8,3,9,6,8,6,1,4,7,2,2,7,4,1,8,9,8,9,3,6,3,6,3,6,3,6,8,9,8,9,1,5,7,2,2,7,5,1,8,9,8,9,3,6,3,6,3,6,3,6,8,9,8,9,8,1,2,1,7,2,9,6,4,7,2,5,5,7,2,4,5,5,4,4,8,3,1,3,4,4,5,5,3,2,3,7,2,2,4,4,7,7,1,1,2,2,5,5,7,7,1,1]
assert len(vertices) == len(set(vertices)) == len(colors) == 126
assert set(colors) == set(range(1, 10))
assert all(sum(a*a for a in v) == 4 for v in vertices)
edges = 0
for i, j in combinations(range(len(vertices)), 2):
    if sum(a*b for a,b in zip(vertices[i], vertices[j])) == 0:
        edges += 1
        assert colors[i] != colors[j], (i,j)
print("Axes:", *colors[:6])
for k,I in enumerate(supports):
    e = tuple(j+1 for j in range(6) if j not in I)
    print(e, *colors[6+8*k:14+8*k])
print("Checked", len(vertices), "rational projective unit rays,", edges, "orthogonal pairs")
print("Color class sizes:", dict(sorted(Counter(colors).items())))
