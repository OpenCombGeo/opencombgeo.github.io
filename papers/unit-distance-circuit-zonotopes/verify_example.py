#!/usr/bin/env python3
"""Exhaustively check finite independent sets, chains and their binary footprints."""
from itertools import combinations, product
from fractions import Fraction


def mixed(a, b):
    ds = [x-y for x, y in zip(a, b)]
    return min(ds) == -1 and max(ds) == 1


def close(a, b):
    return max(abs(x-y) for x, y in zip(a, b)) <= 1

def leq(a, b):
    return all(x <= y for x, y in zip(a, b))


def check(m, L):
    box = list(product(range(L), repeat=m))
    corners = list(product(range(2), repeat=m))
    bad = [sum(1 << j for j, b in enumerate(box) if mixed(a, b))
           for a in box]
    total, alpha = 0, 0
    def visit(rem, chosen):
        nonlocal total, alpha
        if not rem:
            S = [box[i] for i in chosen]
            total += 1
            alpha = max(alpha, len(S))
            footprint = {tuple(x+y for x, y in zip(a, c)) for a in S for c in corners}
            fresh = set(S)
            c, inc = 0, 0
            while fresh:
                stack = [fresh.pop()]
                comp = []
                while stack:
                    x = stack.pop()
                    comp.append(x)
                    near = {y for y in fresh if close(x, y)}
                    fresh -= near
                    stack.extend(near)
                c += 1
                comp.sort(key=sum)
                for a, b in zip(comp, comp[1:]):
                    assert leq(a, b) and close(a, b)
                    h = sum(x != y for x, y in zip(a, b))
                    inc += 2**(m-1) - 2**(m-h)
            assert len(footprint) == 2**(m-1)*(len(S)+c) + inc
            return
        bit = rem & -rem
        i = bit.bit_length()-1
        visit(rem ^ bit, chosen)
        visit((rem ^ bit) & ~bad[i], chosen + [i])
    visit((1 << len(box))-1, [])
    print(f"m={m}, L={L}: {total} independent sets; maximum size {alpha}.")
    return total, alpha


if __name__ == "__main__":
    for m, L in [(2, 3), (3, 2), (4, 2)]:
        check(m, L)
    # First L for which the displayed fractional estimate forces eight colors.
    assert 8*Fraction(29, 30)**4 <= 7 < 8*Fraction(30, 31)**4
    print("Dimension 3: box side 30 forces eight colors (810000 labels).")
