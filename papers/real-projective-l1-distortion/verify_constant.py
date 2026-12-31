from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache
D=10**30
def root(q):
    n=isqrt((q.numerator*D*D)//q.denominator)
    return Q(n,D),Q(n+1,D)
def arctan(x):
    s=sum(((-1)**j*x**(2*j+1)/Q(2*j+1) for j in range(25)),Q(0))
    return s-x**51/51,s
l,u=arctan(Q(1,5));v,w=arctan(Q(1,239));PL=16*l-4*w;PU=16*u-4*v
cl=root(2/PU)[0];cu=root(2/PL)[1]
@lru_cache(None)
def bounds(s):
    x=s/2;t=Q(1);E=t;I=t
    for j in range(1,41):
        t*= -x/j; E+=t;I+=t/(2*j+1)
    t*=-x/41
    em,ep=E+t,E; im,ip=I+t/83,I
    rl,ru=root(s)
    return cl*em,cu*ep,cl*rl*im,cu*ru*ip
c=Q(219155,100000);stack=[(Q(0),Q(5),0)];n=0;depth=0
while stack:
    a,b,l=stack.pop();_,_,p,_=bounds(a);f,_,_,_=bounds(b)
    den=p*(1-p) if p>Q(1,2) else Q(1,4)
    if f>c*den:n+=1;depth=max(depth,l);continue
    assert l<30,(a,b,float(f/den))
    m=(a+b)/2;stack.extend([(a,m,l+1),(m,b,l+1)])
print('k1 lower exact', c,'leaves',n,'depth',depth)
a=Q(49,40)**2;fl,fu,pl,pu=bounds(a); assert Q(1,2)<pl<=pu<1
U=fu/(pu*(1-pu))
Clo=c*root(2*PL)[0]/4;Chi=U*root(2*PU)[1]/4
print('C lower, upper',float(Clo),float(Chi))
assert Clo>Q(137335,100000) and Chi<Q(137336,100000)
