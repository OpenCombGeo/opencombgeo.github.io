#!/usr/bin/env python3
"""Check exact algebra used in two-cap stagger and the scope example."""
from itertools import combinations
from sympy import Rational as Q, Symbol, simplify, expand

s,e = Symbol('s'),Symbol('e')
a,b=s*(1+e)/2,s*(1-e)/2
lam=Q(4,5); k=1-s; A=2-s
p=(2-lam)/A; B=(1+s-lam+k*p)/A
sl=B+Q(3,20)*(a-b)*(1-a)
sr=B-Q(3,20)*(a-b)*(1-b)
assert simplify((1-b)*sl+(1-a)*sr-1-s+lam-k*p)==0
hl=lam+a-a*b-(2-a-2*b)*sl
c=8-25*s+Q(33,2)*s*s-Q(9,4)*s**3
poly=14-5*s*s+c*e+A*A*e*e*((13-3*s)/2+3*s*e/4)
assert expand(simplify(20*A*A*hl/(s*s)-poly))==0
equal=lam+a-a*b-(2-a-2*b)*B
assert simplify(equal.diff(s).subs(s,0)-3*e/10)==0
assert c.subs(s,Q(1,2)) == -Q(21,32)
for t, residue in ((Q(1,2),-Q(1,40)),(Q(9,10),-Q(21,200))):
    assert (s*s/2-Q(9,10)*s+Q(3,10)).subs(s,t)==residue
points=[(0,0),(0,40),(20,-3),(20,23),(40,-4),(40,4)]
def det(p,q,r):
    return abs((q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]))
areas={i:det(*(points[k] for k in i)) for i in combinations(range(6),3)}
assert {i for i,d in areas.items() if d==1600}=={(0,1,4),(0,1,5)}
assert max(d for d in areas.values() if d<1600)==1000
print("Exact stagger identities, row endpoints and six-vertex example pass.")
