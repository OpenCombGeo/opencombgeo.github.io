"""Necessary integer tests for positive facial excess."""
from functools import lru_cache
from itertools import product
def G(h,d):
    if not h or d<2:return d*d//4
    return (d+3)**2//4-(1,3,2,2,2,3)[d%6]-1-d
def parts(n,a=2):
    if n==0:yield ()
    for i in range(a,n+1):
        for p in parts(n-i,i):yield (i,)+p
@lru_cache(None)
def zmin(m,L):
    return min(a+b for i in range(1,m) for j in [m-i]
      for a in range(i+1) for b in range(j+1)
      if L<=min(i+a*(j-1),j+b*(i-1),a*b+i+j-a-b))
@lru_cache(None)
def R(A,h,t):
    return 0 if not t else max(G(h,j)+R(A,h,t-j) for j in range(1,min(A,t)+1))
@lru_cache(None)
def cap(A,h,T,b,c):
    return max(min((T-t)*c//10,(T-t)*(T-t-1)//2)+
      min(R(A,h,t),(b*b+8*h*t)//16) for t in range(T+1))
def rows(h,D,seven_core=True):
    for k in range(1,2*D-3):
        b=2*D-k
        for r in range(1,k+1):
            p=max(0,2*r-k)
            Q=G(h,D)+1-r
            if 64*Q>b**3:continue
            if 48*Q>80*(D+2*r-p)+max(0,3*b*b-(40-12*h)*b):continue
            for m in parts(b):
                n=len(m)
                if n<2:continue
                M=[x//2 for x in m]
                H=h if n>2 else 0
                A=sum(M[-2-H:])
                c=(16 if seven_core else 10) if n>2 else 5
                T=D+2*r-p
                while T>=0 and cap(A,H,T,b,c)>=Q:T-=1
                w=D+2*r-T-1
                if w<p:continue
                z=min(w,2*w-2*p,p+3*(k-p))
                pairs=[(i,j) for i in range(n) for j in range(i)]
                def qcap(L):return sum(min(L[i]*M[j],L[j]*M[i]) for i,j in pairs)
                U=[a*a//4 for a in m]
                if qcap(U)<Q:continue
                for L in product(*(range(1,x+1) for x in U)):
                    if sum(L[i]*L[j] for i,j in pairs)<Q+r+p or qcap(L)<Q:continue
                    if k-p<=2 and sum(max(0,2*x-a) for a,x in zip(m,L))>z+(k-p)//2:continue
                    Z=sum(zmin(a,x) for a,x in zip(m,L))
                    if Z>z or Z+sum(a==4 and x==3 for a,x in zip(m,L))>z+(k-p)//2:continue
                    yield h,D,k,r,m,L,w
