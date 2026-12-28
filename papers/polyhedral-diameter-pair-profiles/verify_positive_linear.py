"""Exact replay of the positive linear correction example.
Standard library only. A floating LP was used only to discover the support
indices; all claims below are verified with exact Fraction arithmetic.
"""
from fractions import Fraction as F
from itertools import combinations
M=((-4,8,4),(8,-1,-6),(-6,3,-7),(-5,8,-2),(-9,-2,-5),(-8,-4,4))
m=len(M)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def solve_param(A,b,n):
 R=[[F(x) for x in a]+[F(y)] for a,y in zip(A,b)];p=[];i=0
 for j in range(n):
  piv=next((k for k in range(i,len(R)) if R[k][j]),None)
  if piv is None:continue
  R[i],R[piv]=R[piv],R[i]
  d=R[i][j];R[i]=[x/d for x in R[i]]
  for k in range(len(R)):
   if k==i:continue
   d=R[k][j];R[k]=[x-d*y for x,y in zip(R[k],R[i])]
  p.append(j);i+=1
  if i==len(R):break
 assert all(any(row[:-1]) or not row[-1] for row in R)
 free=[j for j in range(n) if j not in p]
 x0=[F(0)]*n;basis=[[F(0)]*n for j in free]
 for h,j in enumerate(free):basis[h][j]=F(1)
 for k,j in enumerate(p):
  x0[j]=R[k][-1]
  for h,l in enumerate(free):basis[h][j]=-R[k][l]
 return x0,basis
def instance(i,j,k):
 E=[];f=[]
 for group,form,value in [(0,i,0),(0,j,1),(1,i,0),(1,k,1),(2,i,1)]:
  row=[0]*9;row[3*group:3*group+3]=M[form];E.append(row);f.append(value)
 x0,B=solve_param(E,f,9);assert len(B)==4
 A=[];rhs=[]
 for c in [(1,0,0),(0,1,0),(0,0,1),(-1,0,1),(0,1,1),(-1,1,1)]:
  for form in M:
   for sign in (-1,1):
    row=[sign*t*v for t in c for v in form]
    A.append([dot(row,b) for b in B]);rhs.append(F(1)-dot(row,x0))
 return A,rhs
SUPPORTS = {
    (0, 1, 1): (40, 47, 53, 58),
    (0, 1, 2): (10, 40, 55, 71),
    (0, 1, 3): (10, 38, 40, 55),
    (0, 1, 4): (5, 10),
    (0, 1, 5): (5, 10),
    (0, 2, 2): (38, 44, 50, 55),
    (0, 2, 3): (26, 40, 55),
    (0, 2, 4): (44, 50, 55, 62),
    (0, 2, 5): (31, 44, 50, 55, 62),
    (0, 3, 3): (38, 40, 55),
    (0, 3, 4): (5, 34, 40, 55, 62),
    (0, 3, 5): (5, 34, 55, 62),
    (0, 4, 4): (44, 50, 55),
    (0, 4, 5): (31, 44, 50, 55),
    (0, 5, 5): (46, 50, 55),
    (1, 0, 0): (36, 53, 58),
    (1, 0, 2): (34, 36, 53),
    (1, 0, 3): (34, 36, 41, 53, 70),
    (1, 0, 4): (7, 34, 36, 69),
    (1, 0, 5): (21, 29, 34, 60),
    (1, 2, 2): (42, 44, 53),
    (1, 2, 3): (42, 53, 70),
    (1, 2, 4): (44, 53, 60),
    (1, 2, 5): (12, 44, 69),
    (1, 3, 3): (36, 40, 53, 58),
    (1, 3, 4): (5, 34, 42, 53, 60),
    (1, 3, 5): (9, 34, 53, 60),
    (1, 4, 4): (44, 48, 53),
    (1, 4, 5): (12, 21),
    (1, 5, 5): (0, 9),
    (2, 0, 0): (36, 50, 55),
    (2, 0, 1): (26, 31, 45, 63),
    (2, 0, 3): (13, 35, 45, 55, 63),
    (2, 0, 4): (23, 31, 59, 60),
    (2, 0, 5): (31, 39, 55, 57, 69),
    (2, 1, 1): (43, 45, 51),
    (2, 1, 3): (13, 33, 47, 58, 61),
    (2, 1, 4): (12, 23),
    (2, 1, 5): (27, 43, 67, 69),
    (2, 3, 3): (36, 47, 55),
    (2, 3, 4): (23, 31, 60, 71),
    (2, 3, 5): (1, 34, 55, 69),
    (2, 4, 4): (43, 46, 57),
    (2, 4, 5): (46, 57, 67),
    (2, 5, 5): (46, 55, 57),
    (3, 0, 0): (29, 39, 49, 56, 65),
    (3, 0, 1): (49, 65, 70),
    (3, 0, 2): (25, 39, 65),
    (3, 0, 4): (23, 25, 65, 70),
    (3, 0, 5): (49, 63, 65),
    (3, 1, 1): (38, 53, 58),
    (3, 1, 2): (10, 21, 37, 53, 58),
    (3, 1, 4): (23, 34, 37, 53, 69),
    (3, 1, 5): (34, 53, 62),
    (3, 2, 2): (37, 46, 53),
    (3, 2, 4): (23, 37, 46, 53),
    (3, 2, 5): (46, 53, 61),
    (3, 4, 4): (37, 46, 57),
    (3, 4, 5): (46, 57, 61),
    (3, 5, 5): (46, 50, 57),
    (4, 0, 0): (36, 50, 55),
    (4, 0, 1): (26, 53, 60),
    (4, 0, 2): (35, 36, 53),
    (4, 0, 3): (35, 36, 55),
    (4, 0, 5): (29, 36, 59),
    (4, 1, 1): (38, 48, 53),
    (4, 1, 2): (22, 24, 47, 53, 67),
    (4, 1, 3): (24, 47, 53, 62, 67),
    (4, 1, 5): (0, 27, 29, 71),
    (4, 2, 2): (10, 22, 42, 55),
    (4, 2, 3): (13, 42, 47, 53),
    (4, 2, 5): (29, 42, 71),
    (4, 3, 3): (36, 47, 55),
    (4, 3, 5): (1, 29, 36, 71),
    (4, 5, 5): (39, 41, 59),
    (5, 0, 0): (19, 33, 36, 50),
    (5, 0, 1): (26, 57, 60),
    (5, 0, 2): (26, 42, 50, 57, 69),
    (5, 0, 3): (42, 50, 57, 69),
    (5, 0, 4): (26, 42, 57, 69),
    (5, 1, 1): (37, 40, 48, 57),
    (5, 1, 2): (0, 40, 57, 61),
    (5, 1, 3): (0, 33, 40, 53, 61),
    (5, 1, 4): (0, 33, 44),
    (5, 2, 2): (40, 50, 57),
    (5, 2, 3): (42, 50, 57, 62),
    (5, 2, 4): (26, 40, 57),
    (5, 3, 3): (42, 50, 57),
    (5, 3, 4): (26, 42, 57),
    (5, 4, 4): (38, 40, 57),
}


def det3(A):
    a,b,c=A
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))

def replay_infeasibility():
    expected={(i,j,k) for i in range(m) for j in range(m)
              for k in range(j,m) if i!=j and i!=k}
    assert set(SUPPORTS)==expected and len(expected)==90
    for (i,j,k),supp in sorted(SUPPORTS.items()):
        A,b=instance(i,j,k)
        assert len(A)==len(b)==72
        assert len(supp)==len(set(supp)) and 1<=len(supp)<=5
        assert all(0<=l<len(A) for l in supp)
        # Reconstruct Farkas multipliers from A^T y=0, b^T y=-1.
        V=[list(col) for col in zip(*A)]+[b]
        rhs=[F(0)]*4+[F(-1)]
        y,ker=solve_param([[row[l] for l in supp] for row in V],
                          rhs,len(supp))
        assert not ker and all(v>=0 for v in y)
        assert all(sum(row[l]*x for l,x in zip(supp,y))==q
                   for row,q in zip(V,rhs))
    print("PASS: all 90 four-positive-face candidates exactly infeasible")

def replay_witness():
    dets=[abs(det3([M[i] for i in I])) for I in combinations(range(m),3)]
    assert len(dets)==20 and min(dets)==80
    b=(F(0),F(0),F(0),F(1,10),F(-17,20),F(-23,20))
    points=[
      (F(3,1000),F(23,2000),F(-1,50)),
      (F(137,4800),F(53,480),F(-3,25)),
      (F(41,900),F(31,225),F(1,50)),
      (F(391,4480),F(299,4480),F(-207,4480)),
    ]
    types=[{0:0,5:1},{5:0,2:1},{2:0,0:1},{0:0,2:0,5:0}]
    margin=F(1)
    for x,typ in zip(points,types):
        for j in range(m):
            v=dot(M[j],x)-b[j]
            if j in typ: assert v==typ[j]
            else:
                assert 0<v<1
                margin=min(margin,v,1-v)
    assert margin>0
    # Active rank is two for each of the positive-dimensional face types,
    # and three for the singleton; every triple of rows is independent.
    assert [len(t) for t in types]==[2,2,2,3]
    for i,j in combinations(range(len(types)),2):
        a,btype=types[i],types[j]
        assert any(k in btype and a[k]!=btype[k] for k in a)
    print("PASS: row determinants min",min(dets),
          "; three positive faces and singleton, inactive exact margin",margin)

if __name__=="__main__":
    replay_infeasibility()
    replay_witness()
