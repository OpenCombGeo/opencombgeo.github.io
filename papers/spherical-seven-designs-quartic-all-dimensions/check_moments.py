"""Exact rational checks for the latitude equations and support counts.
Mathematical arguments in the paper establish all dimensions; finite enumeration
is only a supplementary check of the support-count identity.
Requires Python 3 and SymPy. No optimization, randomness or network.
"""
from math import comb
import sympy as s
from collections import Counter
x,d,r,t=s.symbols('x d r t')
def expressions(d,m):
    L=m+2; P=3*L*d/(d+2); Q=15*L*d*d/((d+2)*(d+4))
    S=L-m*x; D=2*(P-m*x*x)-S*S
    F=m*x**3+(3*S*(P-m*x*x)-S**3)/2-Q
    return S,D,F
S,D,F=expressions(d,9); lo=s.Rational(1089,2500); hi=s.Rational(1369,2500)
assert s.expand(s.diff(D,x))==198-198*x
assert D.subs({x:lo,d:9})==s.Rational(2898821,6250000)
assert s.expand((S-2*x)**2-(2*(33-9*x*x)-S*S))==220*x*x-440*x+176
assert (220*x*x-440*x+176).subs(x,hi)==s.Rational(320771,312500)
assert S.subs(x,lo)==s.Rational(17699,2500)
polys=[s.Poly(s.cancel(F.subs(x,p)*3125000000*(d+2)*(d+4)).subs(d,r+9),r) for p in (lo,hi)]
assert polys[0].all_coeffs()==[-29276013569,200874424344,-690986190367]
assert polys[0].discriminant()==-40566749985170256528956
assert polys[1].all_coeffs()==[1657371991,1255125677784,7786537944713]
print('PASS: uniform d>=9 endpoint polynomials and height inequalities')
small=[(3,1,21,22,[-45819,7000000,11301,875000],['29277/10000','117/50','1563/625','321/100','18441/2500']),
       (5,3,29,30,[-208393,2100000,191,2100],['54139/14000','7/2','286/35','587/100','267661/8750']),
       (7,4,34,35,[-7921,68750,779,4400],['3466/625','39/10','187/20','234/25','10258/125'])]
for dim,m,l,u,ends,mins in small:
    S,D,F=expressions(s.Integer(dim),m); lo,hi=s.Rational(l,100),s.Rational(u,100)
    assert F.subs(x,lo)==s.Rational(*ends[:2]); assert F.subs(x,hi)==s.Rational(*ends[2:])
    tests=(D,S-2*x,(S-2*x)**2-D,2*dim-S,(2*dim-S)**2-D)
    for e,expected in zip(tests,mins):
        p=s.Poly(e.subs(x,lo+(hi-lo)*t),t); k=p.degree()
        bs=[sum(p.nth(j)*s.Rational(comb(i,j),comb(k,j)) for j in range(i+1)) for i in range(k+1)]
        assert min(bs)==s.Rational(expected)>0
print('PASS: exact endpoint and 15 Bernstein positivity checks for dimensions 3, 5, 7')
for n in range(1,21):
    q=1<<(n-1).bit_length(); T=2*q
    counts=Counter(sum(((a&i).bit_count()+b)%2 for i in range(n)) for a in range(q) for b in (0,1))
    raw=24*sum(k**3*c for k,c in counts.items())+24*T*n//4
    assert raw==24*T*n*(n+1)*(n+2)//8
print('PASS: support-count finite smoke n=1..20; all-n identity follows by indicator expansion')
