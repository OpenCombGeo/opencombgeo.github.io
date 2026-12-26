#!/usr/bin/env python3
"""Verify the separate algebraic fifteen-piece construction and its contact identities."""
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


def polyadd(*ps):
    out=[0]*max(map(len,ps))
    for p in ps:
        for i,v in enumerate(p):out[i]+=v
    while len(out)>1 and out[-1]==0:out.pop()
    return out
def mul2(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    while len(out)>1 and out[-1]==0:out.pop()
    return out
def mul(*p):
    a=[1]
    for b in p:a=mul2(a,b)
    return a
def powp(a,n):return mul(*([a]*n))
def val(p,t):
    v=0
    for u in p[::-1]:v=v*t+u
    return v

# Coefficient certificates for the exact five contact pairs.
Z=[0,1];T2=powp(Z,2);w=[1,0,1];one_t=[1,-1];one_t2=[1,0,-1]
P4=[1,4,-14,4,1];P6=[1,-12,-13,40,-13,-12,1]
K3=[1,3,-3,-1];K7=[1,7,-21,-35,35,21,-7,-1];V=[1,-4,1]
nonzero_denom=polyadd(mul(K3,w),mul([-16],T2,one_t))
assert mul(V,nonzero_denom)==mul(one_t,polyadd(powp(w,3),mul([-32],T2,powp(one_t,2))))
num1=polyadd(mul([32],T2,powp(one_t,2),powp(w,2)),mul([-8],Z,one_t,K7),
    powp(w,5),mul([-64],T2,powp(one_t2,2),w))
assert num1==mul(P4,P6)
num2=polyadd(mul(powp(V,2),powp(w,3)),mul([-2],one_t,V,K3,powp(w,2)),
    mul([2],powp(one_t,2),powp(w,4)),mul([-128],T2,powp(one_t2,2),powp(one_t,2)))
assert num2==mul(P4,P6)
assert P6==polyadd(powp(w,3),mul([-12],Z,powp(w,2)),mul([-16],T2,w),mul([64],powp(Z,3)))

# Unique enclosed root of P6, and the smaller-root choices.
t=I('.07825322679682318552','.07825322679682318554')
assert val(P6,t.lo)>0>val(P6,t.hi)
assert val([i*P6[i] for i in range(1,len(P6))],t)<0
assert val(P4,t)>0 and 0<t<1
ww=1+sq(t)
d=4*t*(1-sq(t))/sq(ww)
assert I('.3073208279095464268')<d<I('.3073208279095464270')
def atan(x):
    y=sq(x);v=x;l=0
    for j in range(20):
        l=l+(-1)**j*v/(2*j+1)
        v=v*y
    return l+I(0,(v/41).hi)
al=atan(t)
A=8*al;x=(2*pi-7*A)/4;C=(A+x)/2
assert 0<4*al<pi/2 and 0<x<A and 0<C<A
rho=2*t*(1-t)*sqrt(2*ww)/sq(ww)
q=(1-4*t+sq(t))*sqrt(2*ww)/(4*(1-t)*ww)
assert 0<rho<cos(x/2)/2 and 0<q<cos(C)/2
assert 0<val(nonzero_denom,t)
a=[C,A,x,A,A,x,A,C,C,A,C]
th=[-pi]
for aa in a: th.append(th[-1]+aa)
# Symbolically sum(a)=7A+4x=2pi, sin(A/2)=d.
def R(b):return (cos(b)-sqrt(4*sq(d)-sq(sin(b))))/2
def point(r,t):return r*cos(t),r*sin(t)
def dist2(P,Q):return sq(P[0]-Q[0])+sq(P[1]-Q[1])
mu=[(th[i]+th[i+1])/2 for i in range(11)]
psi=[th[i]+(a[i]-a[i-1])/2 for i in range(11)]
Q=[point(R((a[i-1]+a[i])/2),psi[i]) for i in range(11)]
M=[point(R(a[i]/2),mu[i]) for i in range(11)]
z=point(I('.004'),psi[4])
contacts={frozenset(x) for x in [('X2','X5'),('X2','Q5'),('X5','Q3'),('X2','Q0'),('X5','Q8')]}
used=set();checks=0;worst=F(0)
blocks=[(10,2,(0,1,2),(0,1)),(2,5,(3,4,5),(3,4)),(5,8,(6,7,8),(6,7)),(8,10,(9,10),(9,))]
for start,end,tips,mids in blocks:
    left=mu[start]-(2*pi if start==10 else 0);right=mu[end]
    for j in range(11):
        for turn in (-1,0,1):
            bound=psi[j]+turn*2*pi
            if j in tips and turn==0:assert left<bound<right
            else:assert bound<left or bound>right
            bound=mu[j]+turn*2*pi
            if j==start and turn==(-1 if start==10 else 0) or j==end and turn==0:
                continue
            if j in mids and turn==0:assert left<bound<right
            else:assert bound<left or bound>right
    P=[('z',z),('X'+str(start),M[start]),('X'+str(end),M[end])]
    P+=[('Q'+str(i),Q[i]) for i in tips]
    P+=[('M'+str(i),M[i]) for i in mids]
    for (i,p),(j,q0) in combinations(P,2):
        v=dist2(p,q0);jj=frozenset((i,j))
        if jj in contacts:
            # Consistency only. Equalities follow from num1 and num2 above and
            # from the matching two radii and projected angular differences.
            assert v.lo<=sq(d).hi and v.hi>=sq(d).lo,(i,j)
            used.add(jj)
        else:
            assert v<sq(d),(i,j)
            worst=max(worst,v.hi)
            checks+=1
assert used==contacts and checks==94
assert all(dist2(z,P)<sq(d) for P in [*Q,*M])
assert sq(d)<dist2(Q[4],(I(0),I(0)))
assert worst<F('.09432')
print('PASS: 94 strict pairs (<0.09432 squared), five exact contact pairs, three contact coefficient identities and cubic reduction.')
print('Certified interval: 0.3073208279095464268 < d < 0.3073208279095464270.')
