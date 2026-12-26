from fractions import Fraction as F
from itertools import combinations
from math import gcd
from collections import Counter
import time

def dot(a,p):return a[0]*p[0]+a[1]*p[1]
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def norm(x,y,z):
 if z<0:x,y,z=-x,-y,-z
 g=gcd(gcd(abs(x),abs(y)),z)
 return(x//g,y//g,z//g)
def inter(a,b):
 z=det(a,b)
 if z==0:return None
 return norm(a[2]*b[1]-a[1]*b[2],a[0]*b[2]-a[2]*b[0],z)
def bound(D,A,B):
 # Q is the quadrilateral at the box midpoint, not the unknown K
 V=[(A,0),(0,B),(A-D,0),(0,B-D)]
 ds=[(x[0]-y[0],x[1]-y[1]) for x,y in combinations(V,2)]
 es=ds+[(-x,-y) for x,y in ds]
 # For the box of half-side 1/D. In normalized coordinates Q-Q subset L'.
 # Each of its six difference vectors has L' norm >= r = (12D-62)/(15D).
 N=[]
 for d in ds:
  E=set()
  for e in es:
   u=inter((15*d[0],15*d[1],12*D-62),(e[0],e[1],D))
   if u and all(dot(s,u)<=D*u[2] for s in es):E.add(u)
  if not E:return -1
  # The line section is an interval; all retained intersections are on its boundary
  P=sorted(E,key=lambda u:F(d[1]*u[0]-d[0]*u[1],u[2]))
  N.append((P[0],P[-1]))
 lines=set(u for pair in N for u in pair)
 # If boundedness is not proved we do not accept this box.
 for u in lines:
  p=(u[1],-u[0])
  if all(dot(s,p)*dot(t,p)<=0 for s,t in N):return 0
 lines=list(lines)+[(-x,-y,z) for x,y,z in lines]
 pts=set()
 for u,v in combinations(lines,2):
  p=inter(u,v)
  if not p:continue
  for s,t in N:
   a,b=dot(s,p),dot(t,p);c,k=s[2]*p[2],t[2]*p[2]
   if (a>c and b>k) or (a< -c and b< -k):break
  else:pts.add(p)
 if not pts:return 0
 H=[]
 for v,w in zip(V,V[1:]+V[:1]):
  n=(w[1]-v[1],v[0]-w[0]); H.append((n[0],n[1],F(dot(n,v),D)))
 # Prove gamma <= 799/1000, not just 4/5. Integer directions have arbitrary scale.
 for j,k in [(0,0),(1,1),(2,2),(2,1),(1,2),(3,3),(1,3),(3,1),(0,2),(2,0),(2,4),(4,2)]:
  f=(D-j*(A-B),D);g=(D,-D-k*(A-B))
  m=abs(det(f,g))
  if m==0:continue
  w=max(F(dot(f,p),p[2]) for p in pts);z=max(F(dot(g,p),p[2]) for p in pts)
  if min(w,z)<=0:continue
  # A translate of this rectangle is inside Q when four halfplanes intersect.
  hs=[(s[0],s[1],s[2]-F(250,799*m)*(abs(det(s,g))*w+abs(det(f,s))*z)) for s in H]
  for s,t in combinations(hs,2):
   m2=det(s,t)
   if m2==0:continue
   x=(s[2]*t[1]-s[1]*t[2])/m2;y=(s[0]*t[2]-s[2]*t[0])/m2
   if all(h[0]*x+h[1]*y<=h[2] for h in hs):return 1
 return 0
def run():
 stats=Counter();t=time.time()
 def cover(m,i,j):
  # Parameter ordering A >= B >= 1/2, and r_Q >= 4/5 forces b+(4/5)a <= 1.
  if j>i+1 or 5*j+4*i>5*m:return True
  status=bound(2*m,2*i+1,2*j+1)
  if status:
   stats[(m,status)]+=1
   return True
  if m>=8192:
   print("UNRESOLVED",m,i,j,flush=True)
   return False
  return all(cover(2*m,2*i+x,2*j+y) for x in range(2) for y in range(2))
 ok=cover(8,4,4)
 print("PASS" if ok else "HOLD", sorted(stats.items()),"seconds",time.time()-t,flush=True)
if __name__=="__main__":run()
