"""Reproduce the exact orbit dimensions and coefficient comparisons.

Run with Python 3, without any packages. These are arithmetic checks,
not a substitute for the analytic proof of the coloring.
"""
from fractions import Fraction


def blocks(s, e):
    """Return (minimum exponent, orbit length, block size) in sorted order."""
    q = s ** e
    seen = set()
    out = []
    for x in range(1, q):
        if x in seen:
            continue
        orbit = []
        y = x
        while y not in seen:
            orbit.append(y)
            seen.add(y)
            y = (s * y - 1) % (q - 1) + 1
        assert y == x
        ell = len(orbit)
        d = min(orbit)
        assert e % ell == 0
        g = (q - 1) // (s ** ell - 1)
        assert d % g == 0
        out.append((d, ell, d // g))
    assert len(seen) == q - 1
    return out


if __name__ == '__main__':
    expected = [(2, 3, 5), (3, 2, 11), (2, 4, 13),
                (3, 3, 61), (2, 5, 43), (2, 6, 115)]
    print('q   s   M   coefficient   prior 2/q')
    for s, e, m in expected:
        triples = blocks(s, e)
        q = s ** e
        assert sum(a for _, _, a in triples) == m
        new = Fraction(s - 1, m)
        prior = Fraction(2, q)
        assert new < prior
        print(q, s, m, new, prior)
    assert blocks(2, 3) == [(1, 3, 1), (3, 3, 3), (7, 1, 1)]
    assert [a for _, _, a in blocks(3, 3)] == [1, 2, 4, 5, 7, 8, 1, 14, 17, 2]
    assert sum(a for _, _, a in blocks(2, 2)) == 2
    for s in (2, 3, 4, 5, 7, 8, 9):
        assert sum(a for _, _, a in blocks(s, 2)) == s * (s - 1) * (s * s + 2) // 6
    print('All checks passed.')
