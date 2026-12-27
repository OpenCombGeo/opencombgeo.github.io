"""Arithmetic certificate for the fourteen-direction K×D construction.
Only integer and rational operations are used. See the accompanying manuscript for
why these interval checks establish illumination. No numerical optimization is
used by the checker.
"""
from fractions import Fraction as F

# first circle, second circle, K center numerator c (mod 2520),
# pair coefficients A,B, D center numerator d (mod 30).
directions=[
(0,1,769,1,1,3),
(0,1,1309,1,1,20),
(0,1,1579,1,1,4),
(0,1,2119,1,1,21),
(0,2,2434,3,2,28),
(0,2,184,2,3,12),
(0,2,454,3,2,26),
(0,2,994,3,2,17),
(0,2,1894,3,2,7),
(1,2,1174,3,2,1),
(1,2,1444,2,3,9),
(1,2,1714,3,2,23),
(1,2,2254,3,2,14),
(1,2,634,3,2,10),
]
assert len(directions)==14
# Sufficient rational halfwidths 462,370,420 in a circle of circumference 2520.
# cos(11π/30)=sin(2π/15)>2/5 and cos(37π/126)=sin(13π/63)>3/5.
# For 0<x<1, sin x ≥ x−x³/6, and π>157/50; monotonicity of that cubic.
for factor,target in [(F(2,15),F(2,5)),(F(13,63),F(3,5))]:
 x=factor*F(157,50)
 assert factor*F(22,7)<1 and x-x*x*x/6>target
radii={(1,1):(420,420),(3,2):(462,370),(2,3):(370,462)}
circles=[[] for _ in range(3)]
for k,(i,j,c,A,B,d) in enumerate(directions):
 assert i!=j and 0<=c<2520 and 0<=d<30
 r,s=radii[A,B]
 circles[i].append((c,r,d,k));circles[j].append(((c+1260)%2520,s,d,k))
def cyclic_distance(x,y,n):
 return min((x-y)%n,(y-x)%n)
for i,arcs in enumerate(circles):
 endpoints=sorted({(c+z*r)%2520 for c,r,_,_ in arcs for z in (-1,1)})
 mindeg=99;worst=0
 for theta in endpoints:
  active={d for c,r,d,k in arcs if cyclic_distance(theta,c,2520)<r}
  assert len(active)>=3
  pts=sorted(active)
  gaps=[b-a for a,b in zip(pts,pts[1:])]+[pts[0]+30-pts[-1]]
  assert max(gaps)<15,(i,theta,active,gaps)
  mindeg=min(mindeg,len(active));worst=max(worst,max(gaps))
 print(f'C{i}: {len(endpoints)} distinct endpoints; minimum active D centers {mindeg}; maximum cyclic D gap {worst}/30')
print('PASS: fourteen directions illuminate the product extreme set.')
