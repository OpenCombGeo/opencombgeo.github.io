#!/usr/bin/env python3
"""Exact finite palette-rigidity certificate; Python standard library only."""
if not __debug__:
    raise RuntimeError('run without -O')
import json
from fractions import Fraction as F
from itertools import combinations, permutations
from pathlib import Path
from collections import defaultdict

PAIR = (7,11,13,14,19,21,22,25,26,28)
ALL = 63
EXCEPTION = {(3,160,320),(7,176,832),(7,304,704),(35,76,656),
             (35,76,784),(35,268,592),(35,76,912),(35,268,720),(35,148,840)}

def bits(m):
    return [i for i in range(10) if m>>i&1]

def mset(seq):
    return sum(1<<j for j in seq)

def representatives():
    """Disjoint, nonempty families of at least two complement-pairs each."""
    pm = {p:i for i,p in enumerate(PAIR)}
    actions=[]
    for perm in permutations(range(6)):
        a=[]
        for p in PAIR:
            t=sum(1<<perm[j] for j in range(6) if p>>j&1)
            a.append(pm[min(t,t^ALL)])
        actions.append(tuple(a))
    actions=sorted(set(actions))
    assert len(actions)==720
    table=[[mset(a[j] for j in bits(s)) for s in range(1024)] for a in actions]
    seen=set();reps=[]
    for sa in (2,3):
        for sb in range(sa,(10-sa)//2+1):
            for sc in range(sb,11-sa-sb):
                for A in combinations(range(10),sa):
                    rem=[j for j in range(10) if j not in A]
                    for B in combinations(rem,sb):
                        rem2=[j for j in rem if j not in B]
                        for C in combinations(rem2,sc):
                            tr=tuple(sorted(map(mset,(A,B,C))))
                            if tr in seen:continue
                            reps.append(tr)
                            seen.update(tuple(sorted(a[s] for s in tr)) for a in table)
    assert len(reps)==160 and len(seen)==63805
    return sorted(reps)

def problem(tr):
    fam=[bits(m) for m in tr]
    bins=[tuple(x for j in a for x in (PAIR[j],PAIR[j]^ALL)) for a in fam]
    coverage=[[mset(j for j,p in enumerate(b) if p&~U==0) for U in range(64)] for b in bins]
    rows=defaultdict(set)
    def row(k,h):
        return tuple(((h>>(2*j))&1)+((h>>(2*j+1))&1) for j in range(len(fam[k])))
    for U in range(64):
        for V in range(64):
            W=ALL^(U&V)
            t=(coverage[0][U],coverage[1][V],coverage[2][W])
            if all(t):
                r=tuple(v for k,h in enumerate(t) for v in row(k,h))
                rows[r].add(t)
    keys=sorted(rows);E=[];n=sum(map(len,fam));s=0
    for a in fam:
        E.append(tuple(int(s<=j<s+len(a)) for j in range(n)))
        s+=len(a)
    return keys,E,bins,[rows[r] for r in keys]

def sparse_terms(t,n):
    out={}
    for i,raw in t:
        assert type(i) is int and 0<=i<n and i not in out
        v=F(raw);assert v and str(v)==raw
        out[i]=v
    return out

def dual_ok(A,b,E,c,certificate,lower):
    """For x>=0, Ax<=b, Ex=1, certify c*x >= lower."""
    y=sparse_terms(certificate[0],len(A))
    z=sparse_terms(certificate[1],len(E))
    assert all(v<0 for v in y.values())
    assert len(A)==len(b)
    for j,cj in enumerate(c):
        assert sum(y[i]*A[i][j] for i in y)+sum(z[i]*E[i][j] for i in z)<=cj
    assert sum(v*b[i] for i,v in y.items())+sum(z.values())>=lower

def exclude_matrices(rows,E):
    n=len(E[0])
    A=[tuple(r)+(0,) for r in rows]+[tuple(-int(i==j) for j in range(n))+(1,)for i in range(n)]
    b=[2]*len(rows)+[0]*n
    eq=[tuple(e)+(0,) for e in E]
    c=[0]*n+[-1]
    return A,b,eq,c

def rigidity(bins,rects):
    """Each equality rectangle imposes a common circle character.
    Identity, complement, and antipodal translations preserve that character.
    Verify one connected component and separation of every partition atom.
    """
    full=[(1<<len(b))-1 for b in bins];parent={}
    def find(a):
        if a not in parent:parent[a]=a
        if parent[a]!=a:parent[a]=find(parent[a])
        return parent[a]
    def join(a,b):parent[find(a)]=find(b)
    for t in rects:
        nodes=[(i,m)for i,m in enumerate(t)]
        assert all(0<m<full[i] for i,m in nodes)
        join(nodes[0],nodes[1]);join(nodes[0],nodes[2])
    for i,m in list(parent):
        o=mset(j^1 for j in range(len(bins[i])) if m>>j&1)
        for t in (o,m^full[i],o^full[i]):
            assert 0<t<full[i]
            join((i,m),(i,t))
    assert len({find(a) for a in parent})==1
    for i,b in enumerate(bins):
        fam=sorted(m for k,m in parent if k==i);assert fam
        assert len({tuple(m>>j&1 for m in fam) for j in range(len(b))})==len(b)
    return tuple(sum(i==j for i,_ in parent) for j in range(3))

def run():
    data=json.loads(Path(__file__).with_name('palette_certificates.json').read_text())
    reps=representatives()
    assert data['format']=='hexagonal-palette-rational-dual-v1'
    assert set(map(lambda e:tuple(e['support']),data['cases']))==set(reps)
    assert len(data['cases'])==len(reps)
    n0=n1=nc=0
    for e in data['cases']:
        tr=tuple(e['support']);rows,E,bins,rect=problem(tr);assert rows
        if tr not in EXCEPTION:
            assert set(e)=={'support','exclude'}
            A,b,eq,c=exclude_matrices(rows,E)
            dual_ok(A,b,eq,c,e['exclude'],0);n0+=1
        else:
            assert set(e)=={'support','saturate'}
            sat=set();rects=[]
            for j,d in e['saturate']:
                assert type(j) is int and 0<=j<len(rows) and j not in sat
                sat.add(j);dual_ok(rows,[2]*len(rows),E,rows[j],d,2)
                rects.extend(rect[j]);nc+=1
            shape=rigidity(bins,set(rects));n1+=1
            print('rigidity:',tr,'equalities',len(sat),'sets by factor',shape)
    assert n0==151 and n1==9
    print('PASS:',len(reps),'orbits;',n0,'dual exclusions;',n1,'rigid cases;',nc,'exact saturation certificates.')
if __name__=='__main__':run()

