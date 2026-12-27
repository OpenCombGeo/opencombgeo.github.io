#!/usr/bin/env python3
"""Exhaust the two finite induced boxes in the local coloring lemma.

There are no input data or numerical tolerances. An edge is an unordered
multiset of three vertex indices: repeated indices must NOT be discarded.
Colors are named in first-use order at the first successful visit.
"""
from itertools import product

def canon(xs):
    d = {}
    return ''.join(str(d.setdefault(x, len(d))) for x in xs)

def audit(nx):
    X = list(product(range(-1, nx), range(-1, 2), range(-1, 2)))
    idx = {x:i for i,x in enumerate(X)}
    E = set()
    for i, (p,q,w) in enumerate(X):
        for j, (u,v,z) in enumerate(X):
            if w != z: continue
            k = idx.get((u,q,w+u-p-v+q+1))
            if k is not None: E.add(tuple(sorted((i,j,k))))
    inc = [[e for e in E if i in e] for i in range(len(X))]
    val = [-1]*len(X)
    stars=set(); cubes=set(); pairs=set(); palettes=set(); leaves=0
    def st(i):
        return [val[idx[x]] for x in [(i,0,0),(i+1,0,0),(i,1,0),(i,0,1),(i-1,0,0),(i,-1,0),(i,0,-1)]]
    def tern(s): return len(set(s[1:4])) == 1
    def rec(remaining,used):
        nonlocal leaves
        if not remaining:
            leaves+=1; palettes.add(used); s=st(0); stars.add(canon(s))
            if not tern(s): cubes.add(canon([val[idx[x]] for x in product((0,1), repeat=3)]))
            if nx==3: pairs.add((tern(s),tern(st(1))))
            return
        best=None
        for i in remaining:
            choices=[]
            for v in range(used+1):
                val[i]=v
                ok=True
                for a,b,c in inc[i]:
                    aa,bb,cc=val[a],val[b],val[c]
                    if min(aa,bb,cc)>=0 and (aa==bb)+(bb==cc)+(aa==cc)!=1: ok=False; break
                if ok: choices.append(v)
            val[i]=-1
            if not choices: return
            key=(len(choices),-len(inc[i]),i)
            if best is None or key<best[0]: best=key,i,choices
        _,i,choices=best
        for v in choices:
            val[i]=v; rec(remaining-{i},max(used,v+1))
        val[i]=-1
    rec(set(range(len(X))),0)
    expected = (27,126,17) if nx == 2 else (36,202,19)
    if (len(X),len(E),leaves) != expected: raise ValueError("unexpected census")
    if palettes != {3,4}: raise ValueError(f'unexpected palette sizes: {palettes}')
    if stars != set("0111222 0112112 0112113 0121121 0121131 0122122 0122322".split()):
        raise ValueError("unexpected star")
    if cubes != set("01102332 01123023 01123203 01201332 01202331 01231032 01231302 01232031 01232301".split()):
        raise ValueError("unexpected cube")
    # Independent reading of the geometric/combinatorial conclusions from the signatures.
    for s in stars:
        if len(set(s[1:4])) == 1:
            if len(set(s[4:])) != 1 or len({s[0],s[1],s[4]}) != 3: raise ValueError(s)
        else:
            good = any(s[(j+1)%3+1] == s[(j+2)%3+1] == s[(j+1)%3+4] == s[(j+2)%3+4]
                       and s[(j+1)%3+1] != s[0]
                       and s[j+1] not in {s[0],s[(j+1)%3+1]}
                       and s[j+4] not in {s[0],s[(j+1)%3+1]} for j in range(3))
            if not good: raise ValueError(s)
    for s in cubes:
        for v in "0123":
            loc=[i for i in range(8) if s[i]==v]
            if len(loc)!=2 or bin(loc[0]^loc[1]).count("1")!=2: raise ValueError(s)
    if nx==3 and pairs != {(False,False),(True,True)}: raise ValueError("mixed adjacent type")
    print(f"{len(X)} vertices; {len(E)} triples; {leaves} colorings; {len(stars)} stars; {len(cubes)} type-2 cubes: PASS")
audit(2); audit(3)
