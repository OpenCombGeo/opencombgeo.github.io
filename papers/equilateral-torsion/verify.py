#!/usr/bin/env python3
"""Replay finite shell and coordinate checks using integer arithmetic only."""
from itertools import combinations, product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def diff(x, y, p):
    return tuple((a - b) % p for a, b in zip(x, y))


def norm(x):
    return dot(x, x)


def d4_check():
    vectors = list(product(range(5), repeat=4))
    singular = {x for x in vectors if any(x) and norm(x) % 5 == 0}
    shell = {tuple(a % 5 for a in x) for x in product(range(-3, 4), repeat=4)
             if sum(x) % 2 == 0 and norm(x) == 10}
    assert len(singular) == 144 and shell == singular
    clique = [(a, 2 * a % 5, b, 2 * b % 5) for a, b in product(range(5), repeat=2)]
    assert len(set(clique)) == 25
    assert all(diff(x, y, 5) in singular for x, y in combinations(clique, 2))
    assert all(norm((a, b, b, 0)) % 5 != 0
               for a, b in product(range(5), repeat=2) if a or b)
    planes = set()
    for x, y in combinations(sorted(singular), 2):
        if dot(x, y) % 5:
            continue
        plane = frozenset(tuple((a * u + b * v) % 5 for u, v in zip(x, y))
                          for a, b in product(range(5), repeat=2))
        if len(plane) == 25:
            planes.add(plane)
    expected = set()
    for i, j, k, ell in [(0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)]:
        for sign1, sign2 in product([2, 3], repeat=2):
            plane = set()
            for a, b in product(range(5), repeat=2):
                v = [0] * 4
                v[i], v[j], v[k], v[ell] = a, sign1 * a % 5, b, sign2 * b % 5
                plane.add(tuple(v))
            expected.add(frozenset(plane))
    assert planes == expected and len(planes) == 12
    print("D4: 144 shell classes; 25-clique and 25-coloring; 12 singular planes")


def short_scaled_e8(limit):
    """Enumerate 2v with v in E8 and squared norm at most limit/4."""
    def recurse(values, entries, remaining):
        if len(entries) == 8:
            if sum(entries) % 4 == 0:
                yield entries, limit - remaining
            return
        for a in values:
            if a * a <= remaining:
                yield from recurse(values, entries + (a,), remaining - a * a)
    for parity in [0, 1]:
        yield from recurse([a for a in range(-6, 7) if a % 2 == parity], (), limit)


def e8_check():
    minima = {}
    vectors = {}
    for scaled, length in short_scaled_e8(32):
        residue = tuple(2 * a % 3 for a in scaled)
        minima[residue] = min(length, minima.get(residue, length))
        vectors.setdefault(length, set()).add(scaled)
    assert len(minima) == 3**8
    singular = {v for v in minima if any(v) and norm(v) % 3 == 0}
    assert len(singular) == 2240
    assert {v for v, length in minima.items() if length == 24} == singular
    cap = [tuple(int(i not in ix) for i in range(11)) for ix in combinations(range(11), 2)]
    assert len(cap) == 55 and all(norm(v) % 3 == 0 for v in cap)
    assert all(dot(x, y) % 3 != 0 for x, y in combinations(cap, 2))
    roots = vectors[8]
    root_differences = {tuple(a - b for a, b in zip(x, y)) for x in roots for y in roots}
    assert len(roots) == 240
    assert set.union(*(vectors[k] for k in (8, 16, 24))) <= root_differences
    print("E8: 6561 torsion classes; 2240 singular differences; 55-point cap")
    print("E8: all nonzero vectors of squared norm <= 6 are root differences")



def square_e8_check():
    """Verify the index-256 similarity in standard E8 coordinates."""
    matrix = (
        (1,-1,-1,0,-1,0,0,0), (1,1,0,1,0,1,0,0),
        (1,0,1,-1,0,0,1,0), (0,-1,1,1,0,0,0,1),
        (1,0,0,0,1,-1,-1,0), (0,-1,0,0,1,1,0,-1),
        (0,0,-1,0,1,0,1,1), (0,0,0,-1,0,1,-1,1),
    )
    columns = tuple(zip(*matrix))
    assert all(dot(x, y) == (4 if i == j else 0)
               for i, x in enumerate(columns) for j, y in enumerate(columns))
    roots = set()
    for i, j in combinations(range(8), 2):
        for a, b in product((-2, 2), repeat=2):
            z = [0] * 8
            z[i], z[j] = a, b
            roots.add(tuple(z))
    roots.update(z for z in product((-1, 1), repeat=8) if sum(z) % 4 == 0)
    assert len(roots) == 240
    doubled = {tuple(2 * a for a in z) for z in roots}
    for z in roots:
        image = tuple(dot(row, z) for row in matrix)
        assert all((a - image[0]) % 2 == 0 for a in image) and sum(image) % 4 == 0
        assert image not in doubled
    print("E8 square: verified index-256 similarity on all 240 roots")
    functional = (98,104,113,219,298,59,4,1)
    images = {dot(functional, z) % 421 for z in roots}
    assert len(images) == 240 and 0 not in images
    print("E8 cyclic quotient: verified 240 distinct nonzero root images modulo 421")

def cube_e8_check():
    """Check a concrete mod-seven coloring and the two octavian seeds."""
    roots = set()
    for i, j in combinations(range(8), 2):
        for a, b in product((-2, 2), repeat=2):
            u = [0] * 8
            u[i], u[j] = a, b
            roots.add(tuple(u))
    roots.update(u for u in product((-1, 1), repeat=8) if sum(u) % 4 == 0)
    assert len(roots) == 240
    rows = (
        (1, 1, 5, 6, 3, 4, 6, 3),
        (1, 2, 1, 1, 0, 0, 0, 0),
        (4, 2, 6, 0, 1, 3, 2, 0),
        (4, 2, 6, 0, 0, 5, 3, 1),
    )
    assert all(dot(a, b) % 7 == 0 for a in rows for b in rows)
    # Independence: no nontrivial row combination vanishes modulo seven.
    assert sum(
        all(sum(c * w[j] for c, w in zip(coeffs, rows)) % 7 == 0
            for j in range(8))
        for coeffs in product(range(7), repeat=4)
    ) == 1
    count = 0
    for u, v in product(roots, repeat=2):
        if dot(u, v) == 4:
            count += 1
            difference = tuple(2 * a + b for a, b in zip(u, v))
            assert any(dot(difference, w) % 7 for w in rows)
    assert count == 13440
    for x, length, pairing in (
        ((2, 2, 2, 1, 1, 0, 0, 0), 14, 4),
        ((3, 2, 1, 1, 1, 0, 0, 0), 16, 5),
    ):
        assert sum(x) % 2 == 0
        assert dot(x, x) == length
        assert max(dot(x, u) for u in roots) == 2 * pairing
    print("E8 cube: checked 13440 ordered norm-14 pairs and both geometric seeds")


def d4_power_check():
    """Replay the first eight clique and coset witnesses in doubled coordinates."""
    from itertools import combinations as pairs, product as grid
    from fractions import Fraction
    units = {
        tuple(s * 2 if j == i else 0 for j in range(4))
        for i in range(4) for s in (-1, 1)
    } | set(grid((-1, 1), repeat=4))
    assert len(units) == 24

    def word(v):
        return sum(sorted(map(abs, v))[-2:])

    def mul(a, b):
        x, y, z, t = a
        u, v, w, h = b
        return (
            x*u-y*v-z*w-t*h, x*v+y*u+z*h-t*w,
            x*w-y*h+z*u+t*v, x*h+y*w-z*v+t*u,
        )

    def belongs(v, w, m):
        vector = mul((w[0], -w[1], -w[2], -w[3]), v)
        if any(z % m for z in vector):
            return False
        return len({(z // m) % 2 for z in vector}) == 1

    zero = (0,) * 4
    balls = [{zero}]
    for k in range(1, 9):
        ball = {tuple(a+b for a, b in zip(x, y)) for x in balls[-1] for y in units} | balls[-1]
        assert max(map(word, ball)) == 2*k
        balls.append(ball)
        radius = k//2
        w = (radius+1, radius+(k%2), 0, 0)
        m = ((k+1)**2+1)//2
        assert sum(z*z for z in w) == m
        assert all(not belongs(v, w, m) for v in ball - {zero})
        if k % 2 == 0:
            clique = balls[radius]
        else:
            c = tuple(Fraction(z, 100) for z in (1,2,4,8))
            clique = {x for x in balls[k] if word(tuple(a-b for a, b in zip(x,c))) < k+1}
        assert len(clique) == m*m
        assert all(word(tuple(a-b for a,b in zip(u,v))) <= 2*k for u,v in pairs(clique,2))
    print("D4 powers: exact clique size and quotient coloring checked for k=1,...,8")


def e8_paley_check():
    """Verify the Paley multiplier and sample periods, using doubled coordinates."""
    def chi(a):
        return 0 if a % 7 == 0 else (1 if a % 7 in (1, 2, 4) else -1)

    j = ((0,) + (1,) * 7,) + tuple(
        (-1,) + tuple(chi(b-a) for b in range(7)) for a in range(7)
    )
    assert all(j[a][b] == -j[b][a] for a, b in product(range(8), repeat=2))
    assert all(dot(j[a], j[b]) == (7 if a == b else 0)
               for a, b in product(range(8), repeat=2))
    twice_t = tuple(tuple(z + int(a == b) for b, z in enumerate(row))
                    for a, row in enumerate(j))
    roots = set()
    for a, b in combinations(range(8), 2):
        for x, y in product((-2, 2), repeat=2):
            v = [0]*8
            v[a], v[b] = x, y
            roots.add(tuple(v))
    roots.update(v for v in product((-1, 1), repeat=8) if sum(v) % 4 == 0)
    assert len(roots) == 240
    for r in roots:
        raw = tuple(dot(row, r) for row in twice_t)
        assert all(z % 2 == 0 for z in raw)
        c = tuple(z // 2 for z in raw)
        assert len({z % 2 for z in c}) == 1 and sum(c) % 4 == 0
        assert dot(c, c) == 16 and max(dot(c, u) for u in roots) == 8
        for k in range(1, 13):
            b = tuple((k//2)*y+x if k % 2 == 0 else ((k+1)//2)*y-x
                      for x, y in zip(r,c))
            assert dot(b, b) == 4*(k*k+k+2)
            assert dot(b, c) == 4*(2*k+1)
    print("E8 period classification: Paley multiplier and all 240 root images verified")


if __name__ == "__main__":
    d4_check()
    e8_check()
    square_e8_check()
    cube_e8_check()
    d4_power_check()
    e8_paley_check()
