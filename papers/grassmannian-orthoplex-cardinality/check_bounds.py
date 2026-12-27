"""Reproduce the arithmetic consequences of the manuscript (standard Python)."""
from fractions import Fraction


def accepts(n, k, m):
    """The published tight fusion-frame existence test, Casazza et al., Table 2."""
    assert 1 <= k <= n // 2 and m >= 1
    while True:
        q, r = divmod(n, k)
        if r == 0:
            return m >= q
        if m != q + 2:
            return m > q + 2
        n_new, k_new = m * k - n, (m - 1) * k - n
        assert 0 < k_new < k and n_new > 2 * k_new
        n, k = n_new, k_new


def support(n, k):
    q, r = divmod(n, k)
    return q if r == 0 else q + 2 + (not accepts(n, k, q + 2))


def bounds(n, k, beta=1):
    d = n + beta * n * (n - 1) // 2 - 1
    s = support(n, k)
    return Fraction(k * (n - k), n), d, s, d + d // (s - 1), d * n // (n - k)


if __name__ == "__main__":
    for n, k, expected in ((5, 2, (18, 23)), (7, 3, (36, 47)), (11, 4, (81, 102))):
        a, d, s, new, old = bounds(n, k)
        assert (new, old) == expected
        print(f"n={n}, k={k}: a={a}, D={d}, s={s}, new={new}, quadratic={old}")
    count = 0
    for q in range(2, 20):
        for k in range(2, 101):
            for r in range(1, k):
                n = q * k + r
                s = support(n, k)
                assert s in (q + 2, q + 3)
                if q == 2:
                    assert (s == 4) == (2 * k % r == 0)
                if r * (q + 1) > q * k:
                    assert s == q + 3
                count += 1
    print(f"Checked {count} integer parameter triples.")
