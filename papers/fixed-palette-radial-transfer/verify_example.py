#!/usr/bin/env python3
"""Verify the finite height certificate for a three-color unit progression."""
from collections import Counter
from itertools import permutations, product

def main():
    edges = {tuple(sorted({i, j, k})) for i, j, k in product(range(12), repeat=3)
             if i + k - 2*j == 6}
    sizes = Counter(map(len, edges))
    expected_pairs = {(i, i+d) for d in (3, 6) for i in range(12-d)}
    assert {e for e in edges if len(e)==2} == expected_pairs
    assert sizes == {2:15, 3:21}
    # Each row modulo 3 consists of a labeled triangle followed by its
    # first color (consecutive triples are cliques). Rename row 0 canonically.
    perms = list(permutations(range(3)))
    hist = Counter()
    for a,b in product(perms, repeat=2):
        rows = [(0,1,2), a, b]
        color = [rows[i%3][(i//3)%3] for i in range(12)]
        assert all(color[i]!=color[j] for i,j in expected_pairs)
        count = sum(len({color[i] for i in e})==1 for e in edges)
        hist[count] += 1
    assert hist == {1:3, 2:20, 3:11, 4:2}
    print("12 heights; 15 pair edges and 21 triple edges.")
    print("36 normalized pair-free colorings; monochrome triples -> colorings:")
    print(", ".join(f"{i} -> {hist[i]}" for i in sorted(hist)))

if __name__ == "__main__":
    main()
