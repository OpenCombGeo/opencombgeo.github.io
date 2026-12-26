from fractions import Fraction as Q
from math import factorial, isqrt
S=10**30

def floorq(x): return x.numerator//x.denominator
def down(x): return Q(floorq(x*S),S)
def up(x): return -down(-x)

class I:
    def __init__(self,l,h=None):
        self.lo=down(Q(l)); self.hi=up(Q(l if h is None else h)); assert self.lo<=self.hi
    def __add__(self,b):
        b=iv(b); return I(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo)
    def __sub__(self,b): return self+-iv(b)
    def __rsub__(self,b): return iv(b)+-self
    def __mul__(self,b):
        b=iv(b); v=[a*c for a in (self.lo,self.hi) for c in (b.lo,b.hi)]; return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=iv(b); assert b.lo>0; return self*I(1/b.hi,1/b.lo)
    def __rtruediv__(self,b): return iv(b)/self
    def __pow__(self,n):
        assert n>=0; r=I(1)
        for _ in range(n): r=r*self
        return r
    def sqrt(self):
        assert self.lo>=0
        lo=isqrt(floorq(self.lo*S*S)); hi=isqrt(floorq(self.hi*S*S))+1
        return I(Q(lo,S),Q(hi,S))

def iv(x): return x if isinstance(x,I) else I(x)

def atan_small(n):
    x=Q(1,n); v=sum(((-1)**j*x**(2*j+1)/Q(2*j+1) for j in range(50)),Q(0)); rem=x**101/101
    return I(v,v+rem)  # 50 terms: final sign negative, next positive

pi=16*atan_small(5)-4*atan_small(239)

def trig(x,cosine=False):
    x=iv(x); assert x.lo>=0 and x.hi<=Q(2)
    ans=I(0); eps=0 if cosine else 1
    for j in range(16):
        m=2*j+eps; a=x**m/factorial(m)
        ans=ans+a if j%2==0 else ans-a
    m=32+eps; rem=(x**m/factorial(m)).hi
    return I(ans.lo-rem,ans.hi+rem)

def sin(x): return trig(x)
def cos(x): return trig(x,True)
def deg(x): return pi*Q(x)/180

d=Q(64,125); R=1/(2*cos(pi/14)); r=1-R; dp=2*d-R
assert r.hi<d<R.lo and (R-d).hi<r.lo
span_bound=2*r*sin(deg(32)); assert span_bound.lo>Q('0.51629')>d
assert 5*64<360 and 4*64+2*Q(360,7)<360 and 64+Q(180,7)<90

def rho(a):  # a is angle in hundredths of degree; reduced modulo 360/7
    u=abs((7*a+18000)%36000-18000)
    t=deg(Q(u,700)); return -R*cos(t)+(1-R**2*sin(t)**2).sqrt()

a=(2490,8585,14838); x=tuple(map(rho,a))
def chord2(i,j,delta):
    return (x[i]-x[j])**2+4*x[i]*x[j]*sin(deg(Q(delta,200)))**2

c=(chord2(0,1,a[1]-a[0]),chord2(1,2,a[2]-a[1]),chord2(2,2,36000-2*a[2]))
assert x[0].lo>dp.hi
assert all(t.lo>d*d for t in c)

def check(t,l,h): assert Q(l)<t.lo<=t.hi<Q(h)
check(R,'0.51285843','0.51285844'); check(dp,'0.51114156','0.51114157'); check(x[0],'0.51122328','0.51122329')
for t,l,h in zip(c,('0.26223745','0.26232393','0.26234219'),('0.26223746','0.26232394','0.26234220')): check(t,l,h)
print('PASS: radial bounds, tangent span, six-point chain, and all three squared chords')

