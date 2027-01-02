"""Finite case of the planar profile theorem; only exact integer operations."""
from itertools import product
from functools import lru_cache


def partitions(b, start=2):
    if b == 0:
        yield ()
    for v in range(start, b + 1):
        for rest in partitions(b - v, v):
            yield (v,) + rest


def G(h, d):
    if h == 0 or d < 2:
        return d*d // 4
    return (d+3)**2 // 4 - (1, 3, 2, 2, 2, 3)[d % 6] - 1 - d


E = [0, 0]
for k in range(2, 33):
    E.append(max(E[k-j] + a*max(0, j-a) + (j+2-a)*max(0, a-2)
                 for j in range(2, k+1) for a in range(1, j+2)))


@lru_cache(None)
def clusters(T, H, A, two):
    # At most T nonsingleton tracks. Allow unused tracks.
    if T < 2:
        return 0
    return max(clusters(T-i, H, A, two) +
               max(G(H, min(i, A)), int(i >= 2) if two else min(i, i*i//4))
               for i in range(1, T+1))


def survivors(h, D, k, r):
    b = 2*D-k
    p = max(0, 2*r-k)
    Q = G(h, D)+1-r
    if 16*(Q-D-2*r+p) > max(0, b*b-(8-4*h)*b):
        return
    for m in partitions(b):
        n = len(m)
        if n < 2:
            continue
        pairs = [(i, j) for i in range(n) for j in range(i)]
        for lines in product(*(range(1, x*x//4+1) for x in m)):
            if sum(lines[i]*lines[j] for i,j in pairs) < Q+r+p:
                continue
            if sum(min(lines[i]*(m[j]//2), lines[j]*(m[i]//2))
                   for i,j in pairs) < Q:
                continue
            u = sum(max(0, 2*x-y) for x,y in zip(lines,m))
            z = max(int(u>0), u-E[k-p])
            if z > p+3*(k-p):
                continue
            T = D+2*r-max(z, p+(z+1)//2, 2*int(p>0))
            if T < 0:
                continue
            H = 0 if n == 2 else h
            A = sum(sorted(min(x,y//2) for x,y in zip(lines,m))[-2-H:])
            if Q > clusters(T, H, A, n == 2):
                continue
            if 16*Q > max((T-t)*(8 if n == 2 else 16)
                           + min(2*t,b)**2 + 8*H*t for t in range(T+1)):
                continue
            yield h, D, k, r, m, lines


if __name__ == '__main__':
    count = 0
    for h in range(2):
        for D in range(2, 19):
            for k in range(1, 2*D-3):
                for r in range(1, k+1):
                    count += 1
                    for row in survivors(h, D, k, r):
                        raise RuntimeError(row)
    if count != 6256:
        raise RuntimeError(count)
    print(count, "parameter quadruples; no survivors")
