#!/usr/bin/env python3
"""Replay the exact scalar algebra in the full-side proof (not a covering check)."""
from sympy import Rational as Q, symbols, expand, simplify
p,b,e,z=symbols('p b e z')
lam=Q(4,5);q=Q(7,12)
u=(1-p)/lam;v=(p-b)/lam;S=b/lam;W=p/lam
assert expand(lam*(S+v)-p)==0
assert expand(lam*(1-u)-(1-p))==2*p-Q(6,5)
assert expand(lam*(1-v)-(1-b))==2*b-p-Q(1,5)
poly=Q(15,8)*(2*b-p)*(p-b)-q*(p-b)-(q-b)*(2*b-3*p+1)
assert expand(24*poly)==-42*b**2+63*b*p+10*b-45*p**2+28*p-14
assert simplify(poly.subs({p:Q(3,5)+e,b:Q(1,2)-e/4})-e*(54-845*e)/320)==0
assert expand(24*poly.diff(b)).subs({p:Q(3,5),b:Q(11,20)})==Q(8,5)
assert 54-Q(845,18)>0
E=lambda x:x-lam*(1-x)/lam
H=lambda z,Eset: sum([c*(z-w) for w,c,key in [(b,1,'b'),(p,Q(1,2),'p'),(S,-lam,'S'),(W,-lam,'W'),(u,-lam/2,'u')] if key in Eset])
U=lambda z,Eset:-2*(p-Q(3,5))*z+sum([c*(z-w) for w,c,key in [(p,-1,'p'),(u,lam,'u')] if key in Eset])
V=lambda z,Eset:H(z,Eset)-Q(2,5)*U(z,Eset)+Q(4,5)*(p-Q(3,5))*(1-z)
assert expand(U(b,{'u'})-(1-p)*(2*b-1))==0
assert expand(H(p,{'u','b','S'})-(Q(1,2)-Q(7,10)*p))==0
assert expand(V(p,{'u','b','S'})-(Q(21,50)-Q(31,50)*p))==0
assert expand(V(z,{'u','b','p','S','W'})-Q(21,50)*(1-z))==0
assert expand(H(Q(1),{'u','b','p','S','W'}))==0
assert Q(21,50)-Q(31,50)*Q(59,90)>=Q(1,150)
assert expand(Q(1,2)-Q(2,5)*E(p)+Q(4,5)*(p-Q(3,5)))==Q(21,50)
print('Exact full-side crossing polynomial and tent endpoint identities pass.')
