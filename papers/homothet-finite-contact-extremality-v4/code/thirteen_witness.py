"""Exact rational 13-member packing; Python standard library only."""
from fractions import Fraction as F
from itertools import combinations
i,j,k=F(1,10),F(6,25),F(33,200)
c=i,j,k;t=1-sum(c);w=tuple(t+x for x in c)
wi,wj,wk=w
L=tuple(1/(1-x) for x in w)
def ap(x,y):return x,y,1-x-y
a=[tuple((y*Li if l!=m else F(0)) for l,y in enumerate(c)) for m,Li in enumerate(L)]
b=[tuple(y+t*(l==m) for l,y in enumerate(c)) for m in range(3)]
p=ap(i+t*(i-k)/(i+j),j+t*(j-k)/(i+j))
q=ap(i/(i+k),j/(j+k))
r=ap(F(21,40),F(73,1080));s=ap(F(189196,9429919),F(124032,177923))
P=lambda z:z[0]/wi+z[1]/wj+z[2]*(t*k-i*j)/(k*wi*wj)
Y=lambda z:z[1]+F(3604,6439)*z[2]
fs=[lambda z,l=l:z[l] for l in range(3)]+[P,Y]
A=a+[p,r];B=b+[q,s]
for l,f in enumerate(fs):
 print(l,f(A[l]),f(B[l]),[str((f(y)-f(x))/(f(B[l])-f(A[l]))) for x,y in zip(A,B)])
 assert all(f(A[l])<f(z)<f(B[l]) for z in A+B if z not in (A[l],B[l]))
 assert all(abs(2*(f(y)-f(x)))!=f(B[l])-f(A[l]) for m,(x,y) in enumerate(zip(A,B)) if m!=l)
def add(x,y,t=1):return tuple(u+t*v for u,v in zip(x,y))
def sc(k,z):return tuple(k*x for x in z)
def match(T,a,b,g):
 x,y=T
 return g,add(add(y,a,x),b,-g)
Z={(): (F(1),(0,0,0))}
for l in range(3): Z[(l,)]=match(Z[()],a[l],b[l],L[l])
for l,m in combinations(range(3),2):
 n=3-l-m
 Z[l,m]=match(Z[(l,)],a[m],b[m],(t*c[n]-c[l]*c[m])*L[l]*L[m]/t)
for l in range(2):
 Z[l,3]=match(Z[(l,)],p,q,L[l]*p[1-l]/q[1-l])
Z[0,1,3]=match(Z[0,1],p,q,L[2])
for key,g in zip([(0,),(0,2),(0,3)],[F(16163800,9429919),F(359264600,160308623),F(6854110,3024691)]):
 Z[key+(4,)]=match(Z[key],s,r,g)
W=[0,0,0,0,L[0]*Y(s)]
def img(T,x):return add(T[1],x,T[0])
assert len(Z)==13
contacts=0
for key,T in Z.items():
 assert T[0]>0
 assert sum(img(T,p))==1
 for l,f in enumerate(fs):
  assert (f(img(T,A[l]))>=W[l] if (l not in key)^(l==4) else f(img(T,B[l]))<=W[l]),(key,l)
  if l in key:
   J=tuple(z for z in key if z!=l)
   if J in Z:
    assert img(T,(B if l!=4 else A)[l])==img(Z[J],(A if l!=4 else B)[l])
    contacts+=1
print(contacts)

assert contacts==19
