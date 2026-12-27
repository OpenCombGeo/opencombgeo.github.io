#!/usr/bin/env python3
"""Replay strict constants, cyclic occupancies, and hull-pair bookkeeping.
No floating-point decisions; requires only Python 3.9+. Run with python3 disk14.py.
The geometric lemmas, including exact contact identities, are in the proof.
"""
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
u=sqrt(3)
d=I('.31997244370601590603','.31997244370601590604')
def f(t): return t*(u+sqrt((1+t)/(1-t)))-1
assert f(I(d.lo))<0<f(I(d.hi))
A=I('.65140080349279','.65140080349280')
assert sin(I(A.lo)/2)<d<sin(I(A.hi)/2)
C=(pi-A)/4
p=sqrt(1-sq(d))
assert 0<C<A and 9*A<2*pi<10*A and d<I('.32')
def discr(t): return sqrt(4*sq(d)-sq(sin(t)))
def R(t): return (cos(t)-discr(t))/2
def der(t): return R(t)*sin(t)/discr(t)
assert d/(2*sin(C))<cos(C)/2 and 0<I('.18')<R(0)<R(A)<I('.30')
def chord2(x,y,t): return sq(x)+sq(y)-2*x*y*cos(t)
def obtuse(b,t):
    assert pi/2<I(t)<pi
    assert chord2(I('.18'),R(I(b)),I(t))>sq('.32')
# All closed-set colors obey the cyclic pair restrictions.
def dist(i,j,m): return min((j-i)%m,(i-j)%m)
def assignments(m):
    # Restricted growth order counts each assignment up to a color permutation.
    k=m-7; c=14-m
    colors=[]
    def visit(i):
        if i==m:
            yield tuple(tuple(z) for z in colors);return
        for z in colors:
            if all(dist(i,j,m)<k for j in z):
                z.append(i);yield from visit(i+1);z.pop()
        if len(colors)<c:
            colors.append([i]);yield from visit(i+1);colors.pop()
    yield from visit(0)
def starts(block,m):
    return [i for i in block if set(block)=={(i+j)%m for j in range(len(block))}]
for m in (10,11):
    E=m*A-2*pi
    k=m-7
    assert 3*(k-1)<m
    assert 0<2*pi-7*A<pi
    assert 2*R(A-E/4)*sin((2*pi-7*A)/2)>I('.32')
    total=adjacent=0
    for blocks in assignments(m):
        total+=1
        assert len(blocks)==14-m and all(len(z)<=k for z in blocks)
        B=[starts(z,m) for z in blocks if len(z)==k]
        assert len(B)>=2 and all(len(z)==1 for z in B)
        H={z[0] for z in B}
        pairs=[i for i in H if (i+k)%m in H]
        if pairs:
            adjacent+=1
            for i in pairs:
                trailing={(i+j)%m for j in range(2*k,m)}
                outside=[set(z) for z in blocks if set(z)&trailing]
                assert len(outside)==12-m and all(z<=trailing for z in outside)
                if m==11: assert outside==[trailing] and (i+9)%m in trailing
        else:
            assert m==10 and len(H)==2
            i,j=sorted(H)
            assert j-i==5 and sorted(map(len,blocks))==[2,2,3,3]
            W=lambda h:{(h+r)%10 for r in (-1,0,1,2)}
            assert not (W(i)&W(j))
    print("m =",m,"assignments =",total,"adjacent =",adjacent,
          "surviving the angular barriers =",total-adjacent)
    assert total>0
    if m==11:
        assert 3*A<pi
        assert 2*R(A-I('.075'))*sin((3*A-I('.55'))/2)>I('.32')
        assert 2*R(A-I('.55')/4)*sin((3*A-I('.55')+I('.15'))/2)>I('.32')
        assert A-(E-I('.55'))/2>I('.485') and pi-2*A>I('1.838')
        assert A-E/2>I('.21') and I('1.838')+2*A-E/2>I('2.69')
        obtuse('.485','1.838');obtuse('.21','2.69')
    else:
        L=I('.231');w=I('.13')
        assert 0<E<L and pi/2-E/2>I('1.45') and 5*A-I('1.45')<pi
        assert I('1.45')-E/2>A/2 and A-E/2>I('.535')
        assert I('1.45')+A-E/2>I('1.98')
        obtuse('.535','1.98')
        x=A-w/2; y=(A-E+w)/2
        Q=lambda v:I('.284')-I('.22')*v
        U=lambda v:I('.185')+I('.044')*v
        for v in (I(0),L):
            assert R(x)-(v-w)*der(x)/2>Q(v)
            assert R(y)+(v-w)*der(y)/2>U(v)
            assert I('.18')<Q(v)<I('.30') and I('.18')<U(v)<I('.30')
        assert L/2+(L/2)*(L/2)*(L/2)/6<I('.116')
        assert I('.18')>I('.30')*I('.116')
        a,b,c,e=map(F,('.284','-.22','.185','.044'))
        h=F('.116')
        poly=(a*a+c*c-2*h*a*c-F('.32')**2,
              2*(a*b+c*e+a*c-h*(a*e+b*c)),
              b*b+e*e+2*(a*e+b*c-h*b*e),2*b*e)
        assert poly==tuple(map(F,('.00029172','.002943328','-.00382624','-.01936')))
        assert poly[2]<0 and poly[3]<0
        for v in (F(0),F('.231')): assert sum(k*v**i for i,k in enumerate(poly))>0
# Coordinates for five representative hulls and their reflected images.
zero=I(0)
def polar(t,r): return (r*cos(t),r*sin(t))
def D2(a,b): return sum(sq(x-y) for x,y in zip(a,b))
T=R(C); V=R((A+C)/2)
points={'O':(zero,zero),'B1':(I('.5'),zero),'B2':polar(C,I('.5')),
        'B3':(d/2,p/2),'B4':(-d/2,p/2),'Q0':polar(-C,T),
        'Q1':(T,zero),'Q2':polar(C,T),'Q3':polar((pi-C)/2,V),
        'Q4':polar((pi+C)/2,V),'P':(d/2,p/2-d),
        'R':(d/2,d-p/2),'S':(-d/2,p/2-d)}
hulls=('B1 B2 Q1 Q2','B2 B3 Q2 P Q3','B3 B4 Q3 Q4',
       'O R Q0 Q1 Q2 P','O P Q3 Q4 S')
# R denotes P prime, S denotes P double prime. Each contact identity follows
# from a defining circle, reflection or an explicit algebraic identity.
contacts=set(map(frozenset,[s.split() for s in (
    'B1 Q2','B2 Q1','B2 Q3','B3 Q2','B3 P','B3 B4','B3 Q4',
    'B4 Q3','Q0 Q2','Q0 P','Q2 R','P S')]))
seen=set();strict=0
for hull in hulls:
    for a,b in combinations(hull.split(),2):
        t=D2(points[a],points[b]); edge=frozenset((a,b))
        if edge in contacts:
            seen.add(edge)
            # Interval overlap checks bookkeeping, NOT the proof of equality.
            assert not (t<sq(d) or t>sq(d))
        else:
            assert t<sq('.308'), (a,b)
            strict+=1
assert contacts==seen
# Symbolic identities for all nontrivial contact types. Polynomials over
# rational coefficients, with u^2=3, p^2=1-d^2 and dp=(1-ud)(1-d).
# The relations hold by definition of C and the scalar equation for d.
from itertools import product
class Poly(dict):
    @staticmethod
    def const(x): return x if isinstance(x,Poly) else Poly({(0,0,0):F(x)})
    def __add__(a,b):
        r=Poly(a)
        for k,v in Poly.const(b).items(): r[k]=r.get(k,0)+v
        return r
    __radd__=__add__
    def __mul__(a,b):
        r=Poly()
        for ((i,j,k),v),((m,n,o),w) in product(a.items(),Poly.const(b).items()):
            l=(i+m,j+n,k+o); r[l]=r.get(l,0)+v*w
        return r
    __rmul__=__mul__
    def __neg__(a): return a*(-1)
    def __sub__(a,b): return a+(-Poly.const(b))
    def __rsub__(a,b): return Poly.const(b)+(-a)
def identity(t): assert not any(t.values()), t
D,U0,H=[Poly({k:F(1)}) for k in ((1,0,0),(0,1,0),(0,0,1))]
rel_u=U0*U0-3
rel_h=H*H+D*D-1
rel_contact=D*H-(1-U0*D)*(1-D)
# Four times the squared-distance residuals.
identity((U0*D)*(U0*D)+D*D-4*D*D-D*D*rel_u)  # B1-Q0, B1-Q2
identity((2*D)*(2*D)-4*D*D)                    # four axial pairs (including B3-P)
identity((1-(1+U0)*D)*(1-(1+U0)*D)+(H-D)*(H-D)-4*D*D
         -D*D*rel_u-rel_h+2*rel_contact)        # Q0-P, Q2-R
# All B_(i+-1)-Q_i contacts: with X=cos b, Y=sqrt(4d^2-sin^2 b)
# and radius (X-Y)/2, the residual uses only Y^2=X^2+4d^2-1.
X,Y=U0,H
identity((X-Y)*(X-Y)-2*X*(X-Y)+1-4*D*D-(Y*Y-X*X+1-4*D*D))
# Directed edge cancellation, including all 10 actual outer arcs.
from collections import Counter
edges=Counter()
def polygon(vertices):
    for a,b in zip(vertices,vertices[1:]+vertices[:1]): edges[a,b]+=1
def name(t,i): return t+str(i%10)
chain=[]
for i in range(10):
    insert=[name('X',i)] if i in (2,4,7,9) else []
    polygon([name('B',i),name('B',i+1),name('Q',i+1)]+insert+[name('Q',i)])
    chain+=[name('Q',i)]+insert
    edges[name('B',i),name('B',i+1)]-=1
startsX=[j for j,z in enumerate(chain) if z.startswith('X')]
for i,j in zip(startsX,startsX[1:]+[startsX[0]+len(chain)]):
    polygon(['O']+(chain+chain)[i:j+1])
assert all(edges[a,b]==edges[b,a] for a,b in edges)
print("PASS: strict constants and contact identities; representative pairs:",strict,"strict,",len(seen),
      "contact labels; directed edges cancel.")

# Uniform sufficiency of all four independent splits.
L=2*C-A
assert 0<L<C<A<pi/3 and A-C<I('.029') and d>I('.30')
P_y=p/2-d
P_len2=sq(d/2)+sq(P_y)
assert P_y>0 and p-2*d<d and sq('.22')<P_len2<sq('.23')
for t,sgn in [('.76',1),('.77',-1)]:
    assert sgn*(P_y*cos(I(t))-d/2*sin(I(t)))>0
assert A<I('.76') and I('.77')-L<I('.18')
assert I('.25')+sq('.23')-I('.22')*cos(I('.18'))<sq(d)
assert I('.77')+A-C<I('1.15') and pi/2+A/2-I('.76')<I('1.15')
assert cos(I('1.15'))>I('.40')
for a in (I(0),I('.30')):
    for b in (I(0),I('.23')): assert sq(a)+sq(b)-I('.8')*a*b<sq(d)
    for b in (I(0),I('.30')): assert sq(a)+sq(b)-a*b<sq(d)
# The outer join angles are affine in the four split variables. Endpoint tests
# bound their full box since no angles wrap in the chosen lift.
for t0,t1,t4,t6 in product((L,A),repeat=4):
    a=[t0,t1,2*C-t1,A,t4,2*C-t4,t6,2*C-t6,A,2*C-t0]
    th=[-t0]
    for width in a: th.append(th[-1]+width)
    psi=[th[i]+(a[i]-a[i-1])/2 for i in range(10)]
    for i in range(10):
        assert -I('.029')<psi[i]-th[i]<I('.029')
        assert 0<psi[(i+1)%10]+(2*pi if i==9 else 0)-psi[i]<pi/3
    # Insertion X_i touches Q_i,Q_(i+1) and the tips in either incident block.
    # The antipodal pair of triples supplies the only exceptions.
    angles={2:I('.76','.77'),4:pi-I('.76','.77'),7:pi+I('.76','.77'),
            9:2*pi-I('.76','.77')}
    incident={2:[0,1,2,3,4],4:[3,4,5,6,7],7:[5,6,7,8,9],9:[8,9,0,1,2]}
    exceptional={(2,0),(4,7),(7,5),(9,2)}
    for i,angle in angles.items():
        for j in incident[i]:
            if (i,j) not in exceptional:
                delta=angle-psi[j]-(2*pi if i==9 and j<3 else 0)
                assert -I('1.15')<delta<I('1.15')
        moving=i if i in (2,7) else i+1
        assert -I('.18')<angle-th[moving]<I('.18')
print("PASS: four independent arc splits, analytic bounds and all 16 affine corners.")
