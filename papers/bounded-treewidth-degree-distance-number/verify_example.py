"""Optional exact arithmetic example of the universal construction.
Theorems 1 and 2 have analytic proofs, independent of this finite example.
For D=w=2, include all words of lengths up to 4.  Represent each element
of Q(beta), beta^81=2, by its nonzero rational coefficients in the power basis.
Check distinctness, every edge/third-vertex determinant, and squared lengths.
Uses only the Python 3 standard library."""
from fractions import Fraction as Q
from itertools import product,combinations
from collections import defaultdict
D=2; w=2; depth=4
m=2*D; L=m*m+1
a=(Q(m*m-1,L),Q(2*m,L))
B=3**(2*w)
def clean(z):return {e:c for e,c in z.items() if c}
def add(x,y,sgn=1):
 t=defaultdict(Q);t.update(x)
 for e,c in y.items():t[e]+=sgn*c
 return clean(t)
def mul(x,y):
 t=defaultdict(Q)
 for e,c in x.items():
  for f,d in y.items():
   q,r=divmod(e+f,B);t[r]+=2**q*c*d
 return clean(t)
def scale(x,c):return clean({e:c*v for e,v in x.items()})
def cadd(x,y,s=1):return add(x[0],y[0],s),add(x[1],y[1],s)
def cmul_a(x):return add(scale(x[0],a[0]),scale(x[1],a[1]),-1),add(scale(x[0],a[1]),scale(x[1],a[0]))
def Sj(j,x):return cadd(cmul_a(x),({0:Q(j)},{}))
def Z(u,i):
 x=({3**(2*i):Q(1)},{3**(2*i+1):Q(1)})
 for j in reversed(u):x=Sj(j,x)
 return x
def d2(x,y):
 dr,di=cadd(x,y,-1);return add(mul(dr,dr),mul(di,di))
def det(x,y,z):
 r,s=cadd(y,x,-1);t,u=cadd(z,x,-1)
 return add(mul(r,u),mul(s,t),-1)
def key(x):return tuple(sorted(x.items()))
words=[u for l in range(depth+1) for u in product(range(1,D+1),repeat=l)]
V=[(u,i) for u in words for i in range(w)]
X={v:Z(*v) for v in V}
E=[]
for u in words:
 for i,j in combinations(range(w),2):E.append(((u,i),(u,j)))
 if len(u)<depth:
  for t in range(1,D+1):
   for i,j in product(range(w),repeat=2):E.append(((u,i),(u+(t,),j)))
assert len({(key(x[0]),key(x[1])) for x in X.values()})==len(V)
P=set();N=0
for v,u in E:
 P.add(key(d2(X[v],X[u])))
 for z in V:
  if z not in (v,u):
   assert det(X[v],X[u],X[z]),(v,u,z)
   N+=1
print('Exact algebraic finite sanity:',len(V),'vertices',len(E),'edges',N,'edge/third-vertex determinants',len(P),'distinct squared edge-lengths, bound',w*(w-1)//2+D*w*w)
