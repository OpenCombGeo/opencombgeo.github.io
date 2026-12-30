from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
# Each coordinate is exact affine polynomial b+c*a.
def A(b=0,c=0): return (F(b),F(c))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sc(s,x): return (s*x[0],s*x[1])
def ev(x,t): return x[0]+x[1]*t
def summ(xs): return (sum(x[0] for x in xs),sum(x[1] for x in xs))
def dot(x,y):
 return (sum(a[0]*b[0] for a,b in zip(x,y)),sum(a[0]*b[1]+a[1]*b[0] for a,b in zip(x,y)),sum(a[1]*b[1] for a,b in zip(x,y)))
def qe(p,t):return p[0]+t*p[1]+t*t*p[2]
def rng(p,l,h):
 r=[qe(p,l),qe(p,h)]
 if p[2]:
  ep=-p[1]/(2*p[2])
  if l<ep<h:r.append(qe(p,ep))
 return min(r),max(r)
def inK(z,d,t):
 x=[ev(a,t) for a in z]; lam=F(d+2,d)
 return sum(x)==0 and max(map(abs,x))<=1 and all(abs(x[i]-x[j])<=1 and abs(lam*x[i]+x[j])<=1 for i in range(len(x)) for j in range(len(x)) if i!=j)
C={11:(539948623803,539948623804,['011111222223','121221312120','112220221311']),12:(582637450619,582637450620,['0111111222222','2111122021221','2111212212021']),13:(586370354274,586370354275,['01111112222223','12121211232012','11211222320112'])}
for d,(ln,hn,words) in C.items():
 n=d+1;k=d//2;lam=F(d+2,d);a0=F(d,2*n);l=F(ln,10**12);h=F(hn,10**12)
 a=A(0,1);c=A(1,-lam);e=A(-a0)if d==11 else A(-1,1);mid=sc(-1,add(a,sc(k,add(c,e))))
 vals=[a,c,e,mid]
 z=[[vals[int(i)]for i in w]for w in words]
 assert all(len(w)==n and Counter(w)==Counter({'0':1,'1':k,'2':k,**({'3':1}if d%2 else {})})for w in words)
 assert len({w.index('0')for w in words})==3
 L,H=(a0,1-a0)if d==11 else (1-a0,F(d,n))
 assert L<l<h<H
 for t in (L,H,l,h):assert all(inK(y,d,t)for y in z)
 for t in (l,h):
  assert all(t>F(1,2) and all(abs(ev(x,t))<=1-t for x in vals[1:3+d%2]) for _ in range(1))
 np=dot(z[0],z[0]);assert all(dot(y,y)==np for y in z)
 assert qe(np,l)>2>qe(np,h)
 assert (qe(np,L)>2>qe(np,H)) if d==11 else (qe(np,L)>2>qe(np,H))
 # Cluster coordinates scaled by sqrt(2), all rational constants.
 u=[[A(int(i==j)-F(1,n)) for j in range(n)]for i in range(n)]
 X=u+[[sc(-lam,a)for a in x]for x in u]
 diffs=[[add(a,sc(-1,b))for a,b in zip(v,w)]for v in X for w in X]
 for i,j in combinations(range(3),2):
  a,b=rng(dot(z[i],z[j]),l,h);assert max(abs(a),abs(b))/2 < F(1,13)
  bound={11:[21718,59073,59073],12:[44082]*3,13:[14242]*3}[d][[(0,1),(0,2),(1,2)].index((i,j))]
  assert 10**6*max(abs(a),abs(b))/2 < bound
  mn=None;count=0
  for sig in (-1,1):
   w=[add(a,sc(sig,b))for a,b in zip(z[i],z[j])]
   for delta in diffs:
    V=[add(a,b)for a,b in zip(w,delta)]
    p=dot(V,V);lo,hi=rng(p,l,h);sl=lo/2-1
    mn=sl if mn is None else min(mn,sl);count+=1
    assert sl>0
  expected={11:[43434,92301,92301],12:[88163]*3,13:[137588]*3}[d][[(0,1),(0,2),(1,2)].index((i,j))]
  assert mn*10**6 >= expected
  print('d',d,'pair' ,i,j,'distances',count,'dot_bound',float(max(abs(a),abs(b))/2),'slackfloor',mn*10**6//1)
 i,j={11:(2,3),12:(1,5),13:(1,4)}[d];assert z[0][i]==z[0][j] and z[2][i]==z[2][j] and z[1][i]!=z[1][j]; assert ev(z[1][i],l)-ev(z[1][j],l) and ev(z[1][i],h)-ev(z[1][j],h);print('hpair',(i,j))
# Independent parity verification of column multiplicity formula for all four base classes.
for k in range(7,11):
 m=2*k-2;B=(-2,0,2);sg=1 if k%2==0 else -1;P=(sg-1,sg+1,sg-1);T=-4 if k%4 in (1,2)else 0
 cols=[];mult=[]
 for x in product((-1,1),repeat=3):
  a,b,c=x
  v=m+sum(u*v for u,v in zip(x,B))+a*b*P[0]+a*c*P[1]+b*c*P[2]+a*b*c*T
  assert v>=0 and v%8==0;mult.append(v//8);cols.extend([x]*(v//8))
 eps=[list(row)+[x[i]for x in cols]for i,row in enumerate(((0,1,1),(-1,0,1),(-1,-1,0)))]
 assert all(len(e)==2*k+1 and Counter(e)==Counter({-1:k,1:k,0:1}) for e in eps)
 assert all(sum(a*b for a,b in zip(eps[i],eps[j]))==sg for i,j in combinations(range(3),2))
 assert all(eps[i][j]+eps[j][i]==0 for i,j in combinations(range(3),2))
 print('generic k',k,mult)
print('all independent polynomial checks passed')
