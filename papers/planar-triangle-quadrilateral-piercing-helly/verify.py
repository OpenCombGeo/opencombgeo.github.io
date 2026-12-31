#!/usr/bin/env python3
"""Exact rational sanity checks. The manuscript proves all n and all real shapes."""
from fractions import Fraction as F
from itertools import product

def hit(a,s):
    return all(x<=y for x,y in zip(a,s))

def triangle(n, exhaustive=False):
    H=F(2,3); l=F(1,6); u=F(1,2); S=1+H
    anchors=[(1+l,H-l,0),(0,1+l,H-l),(H-l,0,1+l),
             (u,S-u,0),(0,u,S-u),(S-u,0,u),(S/3,)*3]
    delta=(u-l)/n
    ts=[u-(F(j)+F(1,2))*delta for j in range(n)]
    aa=[t+F(3,4)*delta for t in ts]
    bb=[t-F(3,4)*delta for t in ts]
    cs=[]
    for j,(a,b) in enumerate(zip(aa,bb)):
        s=(1+a-b,H-a,b); k=j%3
        cs.append(s[k:]+s[:k])
    allsets=anchors+cs
    assert len(set(allsets))==n+7
    pts=lambda x,y,z: [(x,H-x,0),(0,y,H-y),(H-z,0,z)]
    for j,t in enumerate(ts):
        P=pts(t,t,t)
        assert not any(hit(p,cs[j]) for p in P)
        assert all(any(hit(p,s) for p in P) for k,s in enumerate(allsets) if k!=7+j)
    assert aa[0]>u and bb[-1]<l
    assert all(aa[i+1]>bb[i] for i in range(n-1))
    if exhaustive:
        bounds=sorted({l,u}|{v for v in aa+bb if l<=v<=u})
        vals=bounds+[(a+b)/2 for a,b in zip(bounds,bounds[1:])]
        for x,y,z in product(vals, repeat=3):
            assert not all(any(hit(p,s) for p in pts(x,y,z)) for s in cs)

def quad(lam,eta,n,exhaustive=False):
    ak=(lam-eta)/(lam+1); bk=(1+eta)/(lam+1)
    t=min(bk/4,ak/(2*lam),F(1,4)/(1+lam/2),eta/(2*lam))
    s=lam*t/2; c=s+t; z0=lam*t-s
    def q(z): return ((z-lam*c)/(lam+1),-(c+z)/(lam+1))
    def normals(p):
        x,y=p; return (x,y,-x-y,x-lam*y)
    def thresholds(shift):
        u,v=shift; return (u,v,-1-u-v,-eta+u-lam*v)
    def keep(p,shift): return hit(thresholds(shift),normals(p))
    def L(a,d):
        v=-(c+d)/(lam+1); return (a-1-v,v)
    def R(b,d):
        u=(d-lam*c)/(lam+1); return (u,(u-eta-b)/lam)
    e=F(1,16)
    while True:
        qlo=q(z0-e)
        anchors=[(-e,F(0)),(-1+e,F(0)),(qlo[0]-ak,qlo[1]-bk),
                 (-1-s/2,-(c+z0+e)/(lam+1))]
        M=(-e,F(0),c,z0-e)
        Ls=[L(a,d) for a,d in product((-2*e,2*e),(z0-e,z0+e))]
        Rs=[R(a,d) for a,d in product((-2*e,2*e),(z0-e,z0+e))]
        P=[(x,F(0)) for x in (-e,e)]
        Q=[q(z) for z in (z0-e,z0+e)]
        # Affine inequality extrema occur at rectangle vertices.
        def slack(pts, shifts, skip):
            return all(all(a>=b for k,(a,b) in enumerate(zip(normals(p),thresholds(tr))) if k!=skip)
                       for p,tr in product(pts,shifts))
        if (e<s/2 and qlo[1]<0 and all(hit(thresholds(tr),M) for tr in anchors+Ls+Rs)
            and all(keep(p,tr) for p,tr in product(P,anchors[:2]))
            and all(keep(p,tr) for p,tr in product(Q,anchors[2:]))
            and slack(P,Ls,2) and slack(Q,Ls,1) and slack(P,Rs,3) and slack(Q,Rs,0)):
            break
        e/=2
    delta=2*e/n
    xs=[-e+(F(i)+F(1,2))*delta for i in range(n)]
    aa=[x-F(3,4)*delta for x in xs]; bb=[x+F(3,4)*delta for x in xs]
    dd=[-e+2*e*(2*i+1)/(2*n+1) for i in range(n)]
    cc=[-e+2*e*(2*i+2)/(2*n+1) for i in range(n)]
    clauses=[tr for a,b,d,f in zip(aa,bb,dd,cc) for tr in (L(a,z0-f),R(b,z0-d))]
    allsets=anchors+clauses
    assert len(set(allsets))==2*n+4
    def pair(x,y): return ((x,F(0)),q(z0-y))
    for j,x in enumerate(xs):
        for k,y in enumerate((dd[j],cc[j])):
            P=pair(x,y); removed=4+2*j+k
            assert not any(keep(p,allsets[removed]) for p in P)
            assert all(any(keep(p,tr) for p in P) for i,tr in enumerate(allsets) if i!=removed)
    assert aa[0]<-e and bb[-1]>e
    assert all(aa[i+1]<bb[i] and dd[i]<cc[i]<dd[i+1] for i in range(n-1))
    if exhaustive:
        def cells(v):
            bs=sorted({-e,e}|{x for x in v if -e<=x<=e})
            return bs+[(a+b)/2 for a,b in zip(bs,bs[1:])]
        for x,y in product(cells(aa+bb),cells(dd+cc)):
            assert not all(any(keep(p,tr) for p in pair(x,y)) for tr in clauses)

if __name__=="__main__":
    for n in range(1,31): triangle(n,n<=4)
    for lam,eta in [(F(2),F(1,2)),(F(1,5),F(19,100)),(F(10),F(1,100)),(F(1),F(1,3))]:
        for n in range(1,21): quad(lam,eta,n,n<=5)
    print("PASS: triangle n=1..30 (cell checks n<=4); four exact quadrilateral shapes n=1..20 (cell checks n<=5).")
