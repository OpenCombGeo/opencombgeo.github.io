#!/usr/bin/env python3
"""Exact rational certificate, stdlib-only: LXY boundary q=5/166. No floating-point assertions."""
from fractions import Fraction as F

class I:
    """Closed interval of rationals with endpoints stored on the 2^-128 grid."""
    U=1<<128
    def __init__(self,l,h): assert isinstance(l,int) and isinstance(h,int) and l<=h; self.l,self.h=l,h
    @classmethod
    def bounds(cls,l,h=None):
        if h is None:h=l
        l,h=F(l)*cls.U,F(h)*cls.U
        return cls(l.numerator//l.denominator,-((-h.numerator)//h.denominator))
    @classmethod
    def box(cls,x):return x if isinstance(x,cls) else cls.bounds(x)
    def __add__(a,b):b=I.box(b);return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a):return I(-a.h,-a.l)
    def __sub__(a,b):return a+-I.box(b)
    def __rsub__(a,b):return I.box(b)+-a
    def __mul__(a,b):
        b=I.box(b);p=(a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h);return I(min(p)//I.U,-((-max(p))//I.U))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=I.box(b);assert b.l>0 or b.h<0
        return a*I.bounds(F(I.U,b.h),F(I.U,b.l))
    def __rtruediv__(a,b):return I.box(b)/a
    def __pow__(a,n):
        assert isinstance(n,int) and n>=0
        r=I.box(1);t=a
        while n:
            if n&1:r=r*t
            n//=2
            if n:t=t*t
        return r
    def pos(a):return a.l>0
    def inside(a,l,h):return F(l)<F(a.l,I.U) and F(a.h,I.U)<F(h)
    def display(a,k=16):
        ten=10**k
        def fmt(i):d,s=divmod(abs(i),ten);return ('-' if i<0 else '')+str(d)+'.'+str(s).zfill(k)
        return '['+fmt(a.l*ten//I.U)+', '+fmt(-((-a.h*ten)//I.U))+']'

def ZV(t,q):
    Z=(1-q)*(1-q+q*t)/(1-q+q*q)
    V=t*(1-(1-q)*t)/((1-t)*(1+q*t*t))
    return Z,V

qex=F(5,166); lo=F('0.6738005018552248'); hi=F('0.6738005018552250')
def poly(t):z,v=ZV(t,qex);return z**161-v**5
assert poly(lo)>0>poly(hi) # exact Q arithmetic, F_tau<0 proved in the theorem
q=I.box(qex);t=I.bounds(lo,hi);Z,V=ZV(t,q);W=Z*V
b=1-q+q*t;kv=(1-t+t*t)/b;v=1/(1+t+kv);k=kv*v;u=t*v;d=v+q*k;c=k*(1-q)
e0=(d-k)*k*(1-q);ef=k*(v-u)-q*k*(v-k)
for test in (u,v-u,d-v,1-u-d,u+v-d,c,v-c,e0,ef,k,v-k,W,1-W): assert test.pos()
# eta=k(1-q)-c=0 identically; all other inequalities of LXY (5.15) hold.
xlo=F('0.9978405641061895');xhi=F('0.9978405641061897');assert I.box(xlo**166).h<W.l and W.h<I.box(xhi**166).l
x=I.bounds(xlo,xhi);length=1-x
A=1/(1-q);B=q*k*d/e0;C=5*k
# G(x)=x-A*x^6+B*x^167, f=C/G is the integrand in the rational change of variable.
a_all=I.bounds(xlo,1)
G_lower=a_all*(1-A*(a_all**5)+B*(a_all**166));assert G_lower.inside('0.06','0.12')
assert A.inside('1','1.032') and B.inside('0.13','0.135') and C.inside('1.5','1.61')
# |G'| <= 1+6*A+167*B < 31; |G''| <= 30*A+167*166*B < 4000, as 0<a<=1.
assert (1+6*A+167*B).inside(1,31) and (30*A+167*166*B).inside(1,4000)
# f''=C*(2(G')^2/G^3-G''/G^2).
minG=F(3,50);M=17_000_000
assert F(161,100)*(2*31**2/minG**3+4000/minG**2)<M
N=4096

def fun(y):return C/(y*(1-A*y**5+B*y**166))
acc=(fun(x)+fun(1))/2
for j in range(1,N):acc+=fun(x+length*F(j,N))
assert length.inside(0,F(11,5000))
e=F(M,12*N*N)*F(11,5000)**3
integral=length*acc/N+I.bounds(-e,e)
scale=3*(1-c-d+integral);factor=1/scale
assert factor.inside('1.0633083','1.06330834')
print('algebraic tau',t.display(),'a_min',x.display());print('continuous cost integral',integral.display(),'factor',factor.display()); print('Worked boundary example: positive finite chains exceed 1.0633083. Kravatskiy already proved 1.06330832 at another point; no new numerical record.')
