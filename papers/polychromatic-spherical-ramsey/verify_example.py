#!/usr/bin/env python3
"""Verify the nine-point example using exact arithmetic. Standard library only."""
from collections import Counter
from math import isqrt

P = 1_000_003

def rows():
    assert all(P % p for p in range(2, isqrt(P) + 1))
    out = []
    for j in range(12, 21):
        # At u=1, c_j=2j/(j^2+1), sqrt(1-c_j^2)=(j^2-1)/(j^2+1).
        s = 2*j * pow(j*j-1, -1, P) % P
        z = pow(1+s*s, -1, P)
        x, y = (1-s*s)*z % P, 2*s*z % P
        out.append((x, y, (x*x-y*y) % P, 2*x*y % P, s, s*s % P))
    return out

def partitions(n, cap):
    """Restricted-growth words enumerate set partitions once, in root order."""
    def visit(a, used):
        if len(a) == n:
            yield tuple(a)
        else:
            for j in range(min(used+1, cap)):
                yield from visit(a+[j], max(used,j+1))
    yield from visit([0], 1)

def rank(matrix):
    a = [list(r) for r in matrix]
    i = 0
    for j in range(6):
        k = next((k for k in range(i,len(a)) if a[k][j] % P), None)
        if k is None:
            continue
        a[i], a[k] = a[k], a[i]
        inv = pow(a[i][j], -1, P)
        a[i] = [v*inv % P for v in a[i]]
        for k in range(i+1, len(a)):
            q = a[k][j] % P
            if q:
                a[k] = [(x-q*y) % P for x,y in zip(a[k],a[i])]
        i += 1
        if i == 6:
            break
    return i

def main():
    H = rows()
    counts = Counter()
    for word in partitions(len(H), 3):
        roots, matrix = {}, []
        for i,j in enumerate(word):
            if j in roots:
                matrix.append([(a-b) % P for a,b in zip(H[i],H[roots[j]])])
            else:
                roots[j] = i
        assert rank(matrix) == 6, word
        counts[len(roots)] += 1
    assert counts == {1:1, 2:255, 3:3025}
    print(f"Prime {P}: {sum(counts.values())} partitions, all ranks 6.")
    print("By number of blocks:", ", ".join(f"{i}: {counts[i]}" for i in sorted(counts)))

if __name__ == "__main__":
    main()
