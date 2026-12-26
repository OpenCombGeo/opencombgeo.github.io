#!/usr/bin/env python3
"""Outward-rational replay of an illustrative upper cover, not an optimality proof."""
from fractions import Fraction as F
from math import factorial, isqrt
from itertools import combinations
if not __debug__:
    raise RuntimeError("Run without -O: assertions are part of the proof.")
S = 10**38
def fl(x): return F((x*S)//1,S)
def ce(x): return -fl(-x)
class I:
    def __init__(self,a,b=None):
        self.lo=fl(F(a)); self.hi=ce(F(a if b is None else b))
        assert self.lo<=self.hi
    def __add__(a,b):
        b=iv(b); return I(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a): return I(-a.hi,-a.lo)
    def __sub__(a,b): return a+(-iv(b))
    def __rsub__(a,b): return iv(b)-a
    def __mul__(a,b):
        b=iv(b); p=[x*y for x in (a.lo,a.hi) for y in (b.lo,b.hi)]
        return I(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=iv(b); assert b.lo>0
        return a*I(1/b.hi,1/b.lo)
    def __rtruediv__(a,b): return iv(b)/a
    def __lt__(a,b): return a.hi<iv(b).lo
    def __gt__(a,b): return a.lo>iv(b).hi
def iv(x): return x if isinstance(x,I) else I(x)
def sq(x): return iv(x)*x
def sqrt(x):
    x=iv(x); assert x.lo>=0
    return I(F(isqrt((x.lo*S*S)//1),S),F(1+isqrt((x.hi*S*S)//1),S))
def trig(x,start):
    x=iv(x); assert -4<x<4
    # Terms up to degree 46 (cos) or 47 (sin), Taylor remainder.
    y=sq(x); a=I(1)
    for k in range(46+start,start,-2): a=1-y*a/(k*(k-1))
    e=F(4**(47+start),factorial(47+start))
    return (a*x if start else a)+I(-e,e)
def sin(x): return trig(x,1)
def cos(x): return trig(x,0)
def atan_inv(n):
    w=sum(F((-1)**j,n**(2*j+1)*(2*j+1)) for j in range(32))
    return I(w,w+F(1,n**65*65))
pi=16*atan_inv(5)-4*atan_inv(239)

d=I('0.307322')
aw=["0.51326742253","0.62475265178","0.47747918618","0.62475265178","0.62475265178","0.47747918618","0.62475265178","0.57793722381","0.52429461415","0.62475265178"]
shift_fractions=["0.04833752633","0.01851839896"]
a=[I(w) for w in aw];a.append(2*pi-sum(a))
assert all(0<x<1 and sin(x/2)<d for x in a)
th=[-pi]
for w in a:th.append(th[-1]+w)
def R(b):return (cos(b)-sqrt(4*sq(d)-sq(sin(b))))/2
def point(t,r):return r*cos(t),r*sin(t)
def dist2(P,Q):return sq(P[0]-Q[0])+sq(P[1]-Q[1])
mu=[(th[i]+th[i+1])/2 for i in range(11)]
psi=[th[i]+(a[i]-a[i-1])/2 for i in range(11)]
Q=[point(psi[i],R((a[i-1]+a[i])/2)) for i in range(11)]
M=[point(mu[i],R(a[i]/2)) for i in range(11)]
angles={2:mu[2],5:mu[5]}
X={2:M[2],5:M[5]}
for i,f in zip((8,10),map(I,shift_fractions)):
    assert 0<f<1
    delta=f*a[i-1]/2
    angles[i]=mu[i]-delta
    X[i]=point(angles[i],R(a[i]/2+delta))
    assert psi[i]<angles[i]<mu[i]<psi[(i+1)%11]+(2*pi if i==10 else 0)
z=point(psi[4],I('.004'))
blocks=[(10,2,(0,1,2),(10,0,1)),(2,5,(3,4,5),(3,4)),(5,8,(6,7,8),(6,7)),(8,10,(9,10),(8,9))]
n=0;worst=F(0)
for start,end,tips,mids in blocks:
    left=angles[start]-(2*pi if start==10 else 0);right=angles[end]
    for i in tips:assert left<psi[i]<right
    for i in mids:assert left<mu[i]-(2*pi if i==10 and start==10 else 0)<right
    # Certify that no unlisted change of circular branch lies strictly inside.
    for j in range(11):
        for turn in (-1,0,1):
            t=psi[j]+turn*2*pi
            if j in tips and turn==0:assert left<t<right
            else:assert t<left or t>right
            t=mu[j]+turn*2*pi
            if (j==start or j==end) and j in (2,5) and turn==0:
                continue  # Exactly the boundary seam, already included as X.
            if j in mids and turn==(-1 if j==10 and start==10 else 0):
                assert left<t<right
            else:assert t<left or t>right
    P=[z,X[start],X[end]]+[Q[i] for i in tips]+[M[i] for i in mids]
    for p,q in combinations(P,2):
        t=dist2(p,q); assert t<sq(d); worst=max(worst,t.hi);n+=1
# Every tip and every midpoint is strictly within this shifted common d-disk.
assert all(dist2(z,P)<sq(d) for P in [*Q,*M])
# The origin is genuinely not an adequate common anchor for this witness.
assert sq(d)<dist2(Q[4],(I(0),I(0)))
print('PASS:',n,'vertex-pair comparisons across four frontier sectors; exact cap',d.lo)
assert worst < F('.094444905')
print('Every checked squared distance is below 0.094444905; squared slack >',sq(d).lo-F('.094444905'))
print('Origin rejected; shifted center checked on all 22 vertices.')
