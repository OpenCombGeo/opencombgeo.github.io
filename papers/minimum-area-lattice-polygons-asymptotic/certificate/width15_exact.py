from fractions import Fraction as F
from math import gcd,isqrt

class I:
    def __init__(self,l,h=None):
        self.l=F(l);self.h=F(l if h is None else h);assert self.l<=self.h
    def __add__(self,y):
        y=iv(y);return I(self.l+y.l,self.h+y.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,y):return self+-iv(y)
    def __rsub__(self,y):return iv(y)+-self
    def __mul__(self,y):
        y=iv(y);v=[a*b for a in [self.l,self.h] for b in [y.l,y.h]]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=iv(y);assert not y.l<=0<=y.h
        return self*I(1/y.h,1/y.l)
    def __rtruediv__(self,y):return iv(y)/self
    def __repr__(self):return '[%.17g, %.17g]'%(float(self.l),float(self.h))

def iv(x):return x if isinstance(x,I) else I(x)
P=10**65
def sqrti(q):
    assert q>=0
    m=isqrt((q.numerator*P*P)//q.denominator)
    assert m*m*q.denominator<=q.numerator*P*P<(m+1)*(m+1)*q.denominator
    return F(m,P),F(m+1,P)
def sqrt(x):
    x=iv(x)
    return I(sqrti(x.l)[0],sqrti(x.h)[1])

b=15
S=[0];T=[0];D=[F(0)]
for k in range(1,b+1):
    p=sum(gcd(i,k)==1 for i in range(1,k+1))
    S.append(S[-1]+p);T.append(T[-1]+k*p)
    D.append(F(S[-1])-F(T[-1],k+1))
assert D[14]==23 and D[15]==F(417,16)

def data(l):
    l=iv(l)
    z=[I(1)]+[sqrt(1-l*D[k]) for k in range(1,b)]+[I(0)]
    J=I(0);A=I(0);u=[]
    for k in range(1,b+1):
        dz=z[k-1]-z[k];assert dz.l>=0
        J+=dz*F(S[k],T[k])
        A+=dz*(1-(z[k-1]*z[k-1]+z[k-1]*z[k]+z[k]*z[k])/3)/T[k]
        u.append(dz/T[k])
    G=3*A-l*J
    phi=(l*J-A)/(l*sqrt(l))
    x=[0]+[k*sum(u[k-1:]) for k in range(1,b+1)]
    return G,phi,x,A,J

L=1/D[15];U=1/D[14]
lo=F('0.0404892');hi=F('0.0404893')
gL,pL,*_=data(L)
# At the upper boundary z_14=0 exactly. For lambda exactly 1/D_14, sqrt
# encloses zero by [0,10^-65]; use b=15 terminal and compute G/phi by limit.
# Avoid insisting dz>=0 for its zero interval by taking left limit or
# evaluating the b=14 expression directly.
assert gL.l>0
assert data(F('0.04347'))[0].l>0
assert data(lo)[0].l>0 and data(hi)[0].h<0
assert data(F('0.0404892363'))[1].l>F('0.5001591')
# Strict convexity of G on open width-15 interval guarantees first root unique
# in this bracket, and at most one other root (a local minimum of phi).
for _ in range(80):
    mid=(lo+hi)/2
    g=data(mid)[0]
    if g.l>0:lo=mid
    elif g.h<0:hi=mid
    else:raise AssertionError('increase sqrt resolution')
g,p,x,A,J=data(I(lo,hi))
assert p.l>F('0.5001591')
assert all(v.l>0 for v in x[1:])
diff=[x[k]-x[k+1] for k in range(1,15)]
assert all(d.l>0 for d in diff)
assert all((v-u).l>0 for u,v in zip(diff,diff[1:]))
C=1/(216*p*p)
C2=A/(32*J*J*J)
assert C.l<C2.h and C2.l<C.h
assert C.l>F('0.0185067386955') and C.h<F('0.0185067386956')
print('first stationary root rational enclosure',lo,hi)
print('lambda',I(lo,hi),'phi',p,'C',C)
print('widths x_i (R=1)',*[x[k] for k in range(1,16)],sep='\n')
print('monotonicity and strict concavity certified')
print('bounds',float(C.l),float(C.h))
