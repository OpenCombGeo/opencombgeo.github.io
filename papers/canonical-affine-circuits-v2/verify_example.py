#!/usr/bin/env python3
"""Exact finite illustrations; argument for all colorings is in paper.tex."""
from fractions import Fraction
from itertools import combinations
from math import comb

def rank(a):
    rows=[list(map(Fraction,r)) for r in a];i=0
    for j in range(len(rows[0])):
        pivot=next((k for k in range(i,len(rows)) if rows[k][j]),None)
        if pivot is None:continue
        rows[i],rows[pivot]=rows[pivot],rows[i]
        p=rows[i][j];rows[i]=[x/p for x in rows[i]]
        for k,r in enumerate(rows):
            if k!=i:
                f=r[j];rows[k]=[x-f*y for x,y in zip(r,rows[i])]
        i+=1
        if i==len(rows):break
    return i

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def defect(points,lam):
    assert sum(lam)==0
    assert all(dot(lam,col)==0 for col in zip(*points))
    return sum(c*dot(p,p) for c,p in zip(lam,points))
def check_circuit(points,lam,b):
    assert all(lam) and defect(points,lam)==b
    rows=[(1,)+tuple(x) for x in points];n=len(rows)
    assert rank(rows)==n-1
    assert all(rank(rows[:i]+rows[i+1:])==n-1 for i in range(n))

def main():
    for d in range(1,8):
        pts=[(0,)*d]+[tuple(int(i==j) for j in range(d)) for i in range(d)]+[(2,)*d]
        check_circuit(pts,[2*d-1]+[-2]*d+[1],2*d)
    p=[(0,0,0),(1,0,0),(2,1,0),(1,1,0)]
    check_circuit(p,[1,-1,1,-1],2)
    assert defect(p+[(0,0,1)],[1,-1,1,-1,0])==2
    assert rank([(1,)+v for v in p+[(0,0,1)]])==4
    for u in [(0,0,0),(2,3,-7),(Fraction(1,3),Fraction(-3,4),Fraction(7,8))]:
        assert defect([tuple(a+b for a,b in zip(u,v)) for v in p],[1,-1,1,-1])==2
    print("7 full-support circuits; one oblique base and its five-site pyramid: passed")
    N=12
    for n in (4,6):
        count=0;least=N*2
        for cuts in combinations(range(1,N), n-1):
            endpoints=(0,)+cuts+(N,)
            # Twice each arc center, in units of 1/N, taken modulo 2N.
            centers=[a+b for a,b in zip(endpoints,endpoints[1:])]
            h=sum(centers)
            missed={(2*sum(centers[i] for i in I)-h+N)%(2*N)
                    for I in combinations(range(n), n//2)}
            assert len(missed)>=2 # no common single omitted circle point
            least=min(least,len(missed));count+=1
        assert count==comb(N-1,n-1)
        print(f"{n} positive arcs, {N} grid units: {count} partitions, at least {least} distinct omitted endpoints")
if __name__=="__main__":main()

