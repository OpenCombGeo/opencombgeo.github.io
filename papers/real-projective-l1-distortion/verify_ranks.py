from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache
D=10**36
def root(q):
    n=isqrt((q.numerator*D*D)//q.denominator)
    return Q(n,D),Q(n+1,D)
def arctan(x):
    s=sum(((-1)**j*x**(2*j+1)/Q(2*j+1) for j in range(50)),Q(0))
    return s,s+x**101/101
l,u=arctan(Q(1,5));v,w=arctan(Q(1,239));PL=16*l-4*w;PU=16*u-4*v
cl=root(2/PU)[0];cu=root(2/PL)[1]
@lru_cache(None)
def values(s):
    x=s/2;t=Q(1);E=t;I=t
    for j in range(1,101):
        t*= -x/j; E+=t;I+=t/(2*j+1)
    t*=-x/101
    em,ep=E+t,E; im,ip=I+t/203,I
    assert em>0 and im>0
    rl,ru=root(s)
    return rl,ru,em,ep,im,ip
def bounds(k,s):
    rl,ru,em,ep,im,ip=values(s)
    if k%2:
        d=1;fl,fu=cl*em,cu*ep;pl,pu=cl*rl*im,cu*ru*ip
    else:
        d=2;fl,fu=rl*em,ru*ep;pl,pu=1-ep,1-em
    while d<k:
        pl,pu=pl-ru*fu/d,pu-rl*fl/d
        fl,fu=fl*s/d,fu*s/d;d+=2
    return fl,fu,pl,pu
c=Q(21917,10000)
a=Q(49,40)**2;fl,fu,pl,pu=bounds(1,a); assert Q(1,2)<pl<=pu<1
assert fu<c*pu*(1-pu)
print('k1 candidate q upper',float(fu/(pu*(1-pu))))
assert Q(4)*(1-Q(1,35))>c*root(PU)[1]
count=0;best=None
for k in range(2,36):
    for i in range(80):
        a=Q(k-1)+Q(i,40);b=a+Q(1,40)
        _,_,p,_=bounds(k,a);f,_,_,_=bounds(k,b)
        den=p*(1-p) if p>Q(1,2) else Q(1,4)
        assert f>c*den, (k,i,float(f/den))
        count+=1
        if best is None or f/den<best: best=f/den
print('all finite rank bounds pass',count,'minimal certified lower',float(best))
