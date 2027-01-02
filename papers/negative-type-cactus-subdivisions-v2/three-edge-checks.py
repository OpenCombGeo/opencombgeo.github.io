#!/usr/bin/env python3
"""Integer checks for the profile strings, nine-cycle and complete graphs.
Run with ordinary Python 3 (assertions enabled); no external dependencies.
"""
from collections import deque
from itertools import permutations, product


def profiles():
    abrupt, smooth = (-1, 1, 1, 1), (-1, -1, 0, 1)
    transitions = {}
    for u, v, h in product(range(-1, 2), repeat=3):
        if abs(h + v - u) > 1:
            continue
        seq = tuple(min(1, 2 + min(3*u+s, 3*(h+v)+3-s)
                             - min(s, 3*h+3-s)) for s in range(4))
        if (u == -1) == (v == -1):
            assert seq == ((-1 if u == -1 else 1),)*4
        elif u == -1:
            transitions[v, h] = seq
        else:
            assert seq[::-1] in (abrupt, smooth)
    assert transitions == {(0,-1): abrupt, (1,-1): abrupt, (0,0): smooth}
    for k, expected in [(1,[56,62,62,14]), (2,[32,38,38,44])]:
        row = []
        for outgoing, incoming in product((abrupt, smooth), repeat=2):
            g = (-1,)*(3*(k-1)) + outgoing[:3] + (1,)*(3*(2-k)) + incoming[::-1][:3]
            assert len(g) == 9
            t = [g[i] + g[(i+4)%9] for i in range(9)]
            row.append(9*sum(x*x for x in t) - sum(t)**2)
        assert row == expected
        print("negative originals:", k, "row:", row)


def tripled(n):
    graph = {i: set() for i in range(n)}
    for i, j in permutations(range(n), 2):
        graph[i].add((i,j))
        graph[i,j] = {i,(j,i)}
    dist = {}
    for start in graph:
        q = deque([start])
        dist[start,start] = 0
        while q:
            x = q.popleft()
            for y in graph[x]:
                if (start,y) not in dist:
                    dist[start,y] = dist[start,x]+1
                    q.append(y)
    assert len(dist) == n**4
    return graph, dist


def complete_graphs():
    vertices, dist = tripled(5)
    s = (1,-1,0,0,0)
    weights = {x:s[x[1]] if isinstance(x,tuple) else -2*s[x] for x in vertices}
    assert sum(weights.values()) == 0
    energy = [0]*3
    for (x,y), d in dist.items():
        energy[isinstance(x,tuple)+isinstance(y,tuple)] += weights[x]*weights[y]*d
    assert energy == [-24,40,-14]
    print("S3(K5) ordered sums:", energy)
    graph, dist = tripled(4)
    cuts = [{v for v in graph if dist[i,v] <= 2 and v not in graph[j]}
            for i,j in permutations(range(4),2)]
    for (x,y), d in dist.items():
        assert sum((x in a) != (y in a) for a in cuts) == 2*d
    print("S3(K4) cuts:", len(cuts), "ordered distances:", len(dist))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the exact checks.")
    profiles()
    complete_graphs()
