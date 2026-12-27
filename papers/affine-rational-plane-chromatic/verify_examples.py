"""Exact checks for the illustrative finite cycles; not a proof verifier."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt


def squared_distance(q, a, b):
    # Stored coordinates are the coefficients of (x, sqrt(q) y).
    return (a[0] - b[0]) ** 2 + q * (a[1] - b[1]) ** 2


def check_cycle(q, steps):
    assert all(a*a + q*b*b == 1 for a, b in steps)
    point = (F(0), F(0))
    points = [point]
    for a, b in steps:
        point = (point[0] + a, point[1] + b)
        points.append(point)
    assert points[-1] == points[0]
    points.pop()
    n = len(points)
    assert n % 2 == 1 and len(set(points)) == n
    for i, j in combinations(range(n), 2):
        edge = squared_distance(q, points[i], points[j]) == 1
        assert edge == (j == i + 1 or (i == 0 and j == n - 1))
    return n


def prime_factors(q):
    factors = []
    n = q
    for p in range(2, isqrt(q) + 1):
        if n % p == 0:
            factors.append(p)
            n //= p
            assert n % p != 0, "q must be squarefree"
    if n > 1:
        factors.append(n)
    return factors


def check_reflected(q, pairs):
    assert len(pairs) == 5
    assert sum(a for a, b in pairs) == F(-1, 2)
    steps = [(a, sign*b) for a, b in pairs for sign in [1, -1]] + [(F(1), F(0))]
    n = check_cycle(q, steps)
    P = max(prime_factors(q))
    B = min(max(d, q//d) for d in range(1, isqrt(q) + 1) if q % d == 0)
    assert n == P == 11 and B > P
    print(f"q={q}: induced cycle length {n}, P={P}, B={B}; both coloring parameters = {F(2*P, P-1)}")


def main():
    q = 15
    a = b = F(1, 4)
    n = check_cycle(q, [(a,b), (a,-b), (a,b), (a,-b), (F(-1),F(0))])
    assert n == 5
    print("q=15: induced five-cycle (Figure 1)")
    check_reflected(231, [(F(-1039,1040),F(3,1040))]*2
                    + [(F(-25,52),F(3,52)),(F(509,520),F(7,520)),(F(1),F(0))])
    check_reflected(1155, [(F(-293,323),F(4,323))]*2
                    + [(F(-17,38),F(1,38))]
                    + [(F(569,646),F(9,646))]*2)


if __name__ == "__main__":
    main()
