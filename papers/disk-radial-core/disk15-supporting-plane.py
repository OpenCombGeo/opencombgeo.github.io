#!/usr/bin/env python3
"""Replay arithmetic signs for the exact fifteen-piece supporting plane."""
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



# Rational uniform constants in the angular concavity argument.
lo,hi=F('.3073'),F('.308')
rlo,rhi=F('.192'),F('.312')
assert F(1,2)-hi==rlo and F(1,2)-2*lo*lo<rhi
assert 2*rlo>hi and rhi-rlo<lo and rlo*rlo+lo*lo>rhi*rhi
assert rhi/rlo==F(13,8) and lo*lo/(2*rhi*rhi)>F(12,25)
assert hi*hi/(2*rlo*rlo)<F('1.29') and 1-2*hi*hi>F('.81')
assert F('1.7')**2<3
assert F('.81')*3*F('1.7')/(4*hi)==F(4131,1232)>F(10,3)
def detlower(z):
    k=F(10,3);l=F(12,25)
    return ((k*k-2*k)*l*l+(k-2)*l-k*k/4)*z+(k-2)*l+k*k/2-k*k/(4*z)
assert detlower(F(1))==F(288,125)>0
assert detlower(F(13,8)**2)==F(2977843,1352000)>0
assert 2*F('1.29')*F('.29')/(1-F('.29')**2)==F(7482,9159)<F(5,6)
assert (F(13,8)+F(8,13))/2==F(233,208)<F(9,8)
assert F(5,2)>2*F(9,8)
assert hi<sqrt(3).lo*F('.19') and hi<F('.31')

# Isolate the same witness as the audited upper proof, not another cap.
P6=(1,-12,-13,40,-13,-12,1)
def val(p,t):
    v=0
    for x in p[::-1]:v=v*t+x
    return v
t=I('.07825322679682318552','.07825322679682318554')
assert val(P6,t.lo)>0>val(P6,t.hi)
assert val(tuple(i*P6[i] for i in range(1,len(P6))),t)<0
w=1+sq(t)
d=4*t*(1-sq(t))/sq(w)
assert lo<d<hi and d<sin(pi/10)
assert I('.3073208279095464268')<d<I('.3073208279095464270')
def atan(x):
    y=sq(x);v=x;l=0
    for j in range(20):
        l=l+(-1)**j*v/(2*j+1)
        v=v*y
    return l+I(0,(v/41).hi)
al=atan(t)
A=8*al;x=(2*pi-7*A)/4;C=(A+x)/2;B=A+x/2
assert 0<x<A and 0<C<A
def R(t):return (cos(t)-sqrt(4*sq(d)-sq(sin(t))))/2
def h(t):return sin(t)/sqrt(4*sq(d)-sq(sin(t)))
def angular_derivatives(a,b,gap):
    p,q=R(a),R(b)
    S=(sq(p)-sq(q))/(2*p*q);E=sq(d)/(2*p*q)
    return -h(a)*(E+S)/sin(gap),-h(b)*(E-S)/sin(gap)
# The gaps below are exact by the five upper-construction contact identities.
g1,g2=angular_derivatives(x/2,C,B+C)
gm,_=angular_derivatives(x/2,x/2,2*B)
assert I('-.257')<g1<I('-.255')
assert I('-1.905')<g2<I('-1.902')
assert I('-.489')<gm<I('-.486')
lam=(gm+g1-g2-1)/(1-g1)
assert 0<lam<I('.14')
ga=lam+1+g2;gc=(1+lam/2)*(1+g2);gr=(1+lam/2)*(g2-1)/2
assert max(ga.hi,gc.hi,gr.hi)<0
# The fourth coefficient is identically zero by the definition of lam.
print('PASS: rational Hessian determinant bounds and full real-valued rectangle.')
print('PASS: exact fixed cap; 0 < lambda < 0.14; all three capped-width coefficients negative.')
print('The free-width coefficient vanishes algebraically.')
