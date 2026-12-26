"""Replay the exact integer crossing certificates and modular palettes."""
from itertools import product

PER = (0, 1, 3, 2)

def sites(a, X, Y):
    x0, y0 = a
    return {(x, y) for x in range(x0, x0 + X + 1)
            for y in range(y0, y0 + Y + 1) if y % 4 == PER[x % 4]}

def obl(m, n):
    if m == n == 1:
        z = (4, 4)
        src = ((1, 5), (2, 7), (3, 6), (5, 1), (7, 2), (6, 3))
    elif m >= 2:
        z = (2, 3)
        src = ((3, 2), (0, 4), (1, 5), (6, 3), (5, 5))
    else:
        z = (3, 2)
        src = ((2, 3), (4, 0), (5, 1), (3, 6), (5, 5))
    X, Y = 4*m, 4*n
    Q = tuple(sites(a, X, Y) for a in src)
    K = 4*m*n + m + n + 1
    assert {len(q) for q in Q} == {K}
    def adjacent(p, q):
        return p != q and abs(p[0]-q[0]) <= X and abs(p[1]-q[1]) <= Y
    def rec(selected, remaining):
        if not remaining:
            return True
        options = [tuple(x for x in q if all(not adjacent(x, y) for y in selected))
                   for q in remaining]
        for x in min(options, key=len):
            if rec(selected+(x,), tuple(q for q in remaining if x not in q)):
                return True
        return False
    assert not rec((z,), tuple(q for q in Q if z not in q)), (m, n)

def palette(m, n):
    ell = 2*m+1
    D = ell*n+m
    N = 2*ell*n+m+1
    gamma = (0, D+1, D+m+2, m+1)
    tested = 0
    for j in range(4):
        for k in range(j+1):
            for x, y in product(range(-m, m+1), range(-n, n+1)):
                if j == k and x == y == 0:
                    continue
                if abs(4*x+j-k) <= 4*m and abs(4*y+PER[j]-PER[k]) <= 4*n:
                    assert (x+ell*y+gamma[j]-gamma[k]) % N != 0, (m,n,j,k,x,y)
                    tested += 1
    return tested

total = 0
for m, n in product(range(1,13), repeat=2):
    obl(m,n)
    total += palette(m,n)
print(f"144 exact clique-transversal cases and {total:,} admissible signed differences pass.")

