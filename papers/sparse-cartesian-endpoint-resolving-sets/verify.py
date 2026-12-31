"""Finite arithmetic and array checks for the examples; not the asymptotic proof."""
from fractions import Fraction as F
from collections import Counter
from itertools import product, combinations

# The quadratic field Q(sqrt(2)), represented by pairs a,b.
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(x,y): return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def nonnegative(x):
    a,b=x
    if a>=0 and b>=0: return True
    if a<0 and b<=0: return False
    if a>=0: return a*a>=2*b*b
    return 2*b*b>=a*a
zero=(F(0),F(0));one=(F(1),F(0))
p=(F(1),F(-1,2));x=(F(-1,2),F(1,2));c=(F(2),F(-1))
assert add(add(p,p),add(x,x))==one and mul(p,sub(one,p))==x
# Vertex order center, pendant u,v, adjacent twins a,b.
d=[[0,1,1,1,1],[1,0,2,2,2],[1,2,0,2,2],[1,2,2,0,1],[1,2,2,1,0]]
nu=[zero,p,p,x,x]
seen=[]
for a,b in combinations(range(5),2):
    law={}
    for j in range(5):
        e=d[a][j]-d[b][j]; law[e]=add(law.get(e,zero),nu[j])
    sq=zero
    for v in law.values(): sq=add(sq,mul(v,v))
    assert nonnegative(sub(c,sq)) and nonnegative(sub(c,law.get(0,zero)))
    if sq==c or law.get(0,zero)==c: seen.append((a,b))
assert seen==[(0,1),(0,2),(3,4)]

# Generalized conference core + exceptional fill + special columns
# at a composite raw alphabet h=6 and prime Q=13.
h=6;Q=13;l=2
chi={pow(2,j,Q):j%h for j in range(Q-1)} # 2 is primitive modulo 13.
assert len(chi)==Q-1
reg=list(range(8));special=list(product((0,1),repeat=l-1))
rows=[]
for t,u,z in product(range(Q+1),product(range(h),repeat=l),range(h)):
    ordinary=[(z+(0 if t==Q else u[0] if t==a else chi[(t-a)%Q]))%h for a in reg]
    extra=[(u[0]+sum(ej*uj for ej,uj in zip(e,u[1:])))%h for e in special]
    rows.append(tuple(ordinary+extra))
assert len(rows)==len(set(rows))
n=len(rows[0]);N=len(rows)
for i,j in combinations(range(n),2):
    table=Counter((row[i],row[j]) for row in rows)
    assert len(table)==h*h and set(table.values())=={N//(h*h)}

# Sign table: delete the all-plus row and attach the negative rows.
for n in range(2,18):
    B=1 << n.bit_length()
    if B<n+1: B*=2
    signrows=[]
    for u in range(1,B):
        row=tuple((-1)**((u&v).bit_count()%2) for v in range(1,n+1))
        signrows.extend([row,tuple(-s for s in row)])
    for i in range(n): assert sum(row[i] for row in signrows)==0
    for i,j in combinations(range(n),2):
        assert sum(row[i]*row[j] for row in signrows)==-2
print("PASS: irrational graph arithmetic, composite alphabet OA2, negative sign correlation")
print("Sanity checks only; see paper.tex for all mathematical proofs.")


# Exact primal-dual verification for the exceptional pineapple square.
# This extends, and does not replace, the preceding finite sanity checks.
V=range(5)
D0=((0,1,1,1,1),(1,0,2,2,2),(1,2,0,2,2),
    (1,2,2,0,1),(1,2,2,1,0))
pairs=((0,0),(0,1),(1,0),(0,3),(3,0),(1,2),(3,4),(1,3),(3,1))
words=list(product(V,repeat=2))
def cls(u):
    return 0 if u==0 else 1 if u<=2 else 2
def orbit(w):
    return tuple(sorted(map(cls,w)))
orbits=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
def tied(i,j,w):
    a,b=pairs[i]; c,d0=pairs[j]; u,v=w
    return D0[a][u]-D0[b][u]+D0[c][v]-D0[d0][v]==0
rows=[]
for i,j in ((1,2),(1,4),(6,0)):
    row=[]
    for o in orbits:
        ww=[w for w in words if orbit(w)==o]
        row.append(F(sum(tied(i,j,w) for w in ww),len(ww)))
    rows.append(row)
assert rows==[[1,F(1,2),1,F(1,2),F(1,2),1],
              [1,F(3,4),F(1,2),F(1,2),F(5,8),0],
              [1,1,F(1,2),1,F(1,2),0]]
dual=[sum(F(w,11)*r[i] for w,r in zip((6,4,1),rows)) for i in range(6)]
assert dual==[1,F(7,11),F(17,22),F(6,11),F(6,11),F(6,11)]
assert min(dual)==F(6,11)
weights={(1,1):2,(1,2):4,(2,2):1}
assert sum(weights.get(orbit(w),0) for w in words)==44
table=[[sum(weights.get(orbit(w),0)*tied(i,j,w) for w in words)
        for j in range(9)] for i in range(9)]
assert table==[
[44,0,0,10,10,20,24,12,12],
[0,20,24,10,24,0,10,6,4],
[0,24,20,24,10,0,10,4,6],
[10,10,24,17,10,2,17,12,5],
[10,24,10,10,17,2,17,5,12],
[20,0,0,2,2,8,16,14,14],
[24,10,10,17,17,16,10,5,5],
[12,6,4,12,5,14,5,10,6],
[12,4,6,5,12,14,5,6,10]]
assert max(table[i][j] for i in range(9) for j in range(9) if i or j)==24
assert F(24,44)==min(dual) and 1/(1-min(dual))==F(11,5)
print("PASS: exceptional pineapple square exact primal and dual tables")
