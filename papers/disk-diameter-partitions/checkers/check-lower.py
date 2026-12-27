"""Exact rational scalar gates for the two radial-core disk obstructions."""
from fractions import Fraction as Q
from math import factorial, isqrt

def q(s): return Q(s)
def bounds_series(x, parity):
    assert q(0) <= x <= q(1)
    if parity == 2:
        t = [(-1)**k*x**(2*k+1)/(2*k+1) for k in range(13)]   # atan
    else:
        t = [(-1)**k*x**(2*k+parity)/factorial(2*k+parity) for k in range(13)]
    lo, hi = sum(t[:12]), sum(t[:13])
    assert lo <= hi
    return lo, hi

def sin(x): return bounds_series(x,1)
def cos(x): return bounds_series(x,0)
def atan(x): return bounds_series(x,2)

def sqrt(x):
    assert x>0
    S=10**30
    p=isqrt((x.numerator*S*S)//x.denominator)
    out=(Q(p,S),Q(p+1,S))
    assert out[0]**2 <= x < out[1]**2
    return out

def radial(d,x):
    sl,sh=sin(x); cl,ch=cos(x)
    u=4*d*d-sh*sh; v=4*d*d-sl*sl
    a,b=sqrt(u)[0],sqrt(v)[1]
    lo,hi=(cl-b)/2,(ch-a)/2
    assert 0<lo<hi
    return lo,hi

def between_increasing(f,xlo,xhi,target):
    assert f(xlo)[1]<target<f(xhi)[0]

def sqchord_at(d,b,v):
    """Lower bound on squared distance of rays 2b apart at phases b+v and b-v."""
    u1,U1=radial(d,b+v); u2,U2=radial(d,b-v)
    sl=sin(b)[0]; cl=cos(b)[0]
    return (u1+u2)**2*sl**2 + max(q(0),u1-U2)**2*cl**2

xlo,xhi=atan(Q(1,5)); ylo,yhi=atan(Q(1,239))
P0=q('3.14159265358979'); P1=q('3.14159265358980')
assert P0 < 16*xlo-4*yhi < 16*xhi-4*ylo < P1
hlo,hhi=sqrt(q(2))

d=q('0.2967')
A0,A1=q('0.602470'),q('0.602471')
L0,L1=q('1.635794'),q('1.635796')
B0,B1=q('0.190970'),q('0.190971')
C0,C1=q('0.568699'),q('0.568701')
between_increasing(sin,A0/2,A1/2,d)
between_increasing(sin,L0/2,L1/2,d/(1-2*d))
xlo,xhi=(1-2*d*d)/(2*hhi*d),(1-2*d*d)/(2*hlo*d)
assert cos(B0)[0]>xhi>xlo>cos(B1)[1]
assert cos(C0)[0]>1/(4*d)>cos(C1)[1]
assert 0<B0<B1<C0<C1<A0
assert d*d<Q(1,8) and d*d<Q(1,6)  # radius roots are the smaller roots
W0,W1=4*B0-P1+4*A0,4*B1-P0+4*A1
E1=4*L1-2*P0; G0=2*P0-3*L1
assert 3*L1<2*P0 and 3*L1<2*P0 and 0<W0<W1
assert E1<G0 and A1<G0
assert A1+4*B1<G0
assert (A0-2*W1)/2>E1
assert A0-W1>C1
print('12+4 at 0.2967: exact rational strict gates pass.')
print('  overlap width <',float(E1),'seam gap >',float(G0),
      'high tip phase >',float(A0-W1),'phase at radius d <',float(C1))

d=q('0.2937')
A0,A1=q('0.59619051'),q('0.59619052')
between_increasing(sin,A0/2,A1/2,d)
E0,E1=11*A0-2*P1,11*A1-2*P0
assert 10*A1<2*P0<11*A0
assert d< Q(5,3)*(Q(1,2)-d)   # d<sqrt(3)*(1/2-d), hence >=4 inner pieces
assert d<q('0.2967')
assert 0<(3*A0-E1)/2<1
assert 2*radial(d,A0-E1/4)[0]*sin((3*A0-E1)/2)[0]>d   # no 3-index pair
B=q('0.53881')
assert 2*radial(d,B)[0]*sin(B)[0]>d
D0=4*(A0-B)
assert 2*D0>E1
assert 2*D0-E1>q('0.184')
assert E1<q('0.275')
edge=[q('0.184'),q('0.207'),q('0.230'),q('0.253'),q('0.275')]
squared=[]
for lo,hi in zip(edge,edge[1:]):
    beta=A0-(E1+hi)/8
    eps=(3*lo-E1)/8
    assert 0<eps<beta and beta+eps<A0
    lower=sqchord_at(d,beta,eps)
    assert lower>d*d
    squared.append(lower)
assert radial(d,A0-(E1-D0)/2)[0]>q('0.3074')
assert radial(d,A0-E1/4)[0]>q('0.2806')
radius=q('0.3074')-d
assert q(0)<radius<Q(1,2)-d
assert q('0.2806')+radius>d
print('11+5 at 0.2937: exact rational strict gates pass.')
print('  adjacent-triple four squared chord bounds (presentation only):')
for b in squared: print(' ',float(b),'>',float(d*d))
print('  all pairs miss radius',float(radius),'and triple tip radius >0.2806.')
