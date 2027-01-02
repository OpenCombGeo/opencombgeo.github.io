"""Exact arithmetic checks for the odd spherical code bound. Python 3.9+, stdlib only.

In the last row use d = 11 + w, for every real w >= 0.  In each row use
L = 2 + z/((1+z)2d). After positive denominator clearing, D has degree
at most (2,5) and F at most (5,12) in (z,w); indeed L, x and M have
denominators 2d(1+z), 2d^2(1+z), d. Thus A,T,E have denominators
dividing 4d^3(1+z)^2, 16d^7(1+z)^4 and 8d^5(1+z)^3, respectively.
The indicated degree bounds follow since A,T,E grow at most linearly
in d for fixed z. Constant numerical factors stay rational. Reconstruct
all coefficients from exact values on an integer grid by forward differences.
"""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("Run this checker without -O")

def root(x, up=True):
    """Directed rational enclosure of sqrt(x) to 10 decimal places."""
    assert x >= 0
    m = 10**10
    k = isqrt(x.numerator*m*m // x.denominator)
    return Q(k+int(up),m)

def coefficients(values):
    """Newton forward polynomial, expanded in the ordinary power basis."""
    out = [0]*len(values)
    basis = [1]
    while values:
        for i,k in enumerate(basis):
            out[i] += values[0]*k
        values = [b-a for a,b in zip(values,values[1:])]
        n = len(basis)
        basis = [Q(a-(n-1)*b,n) for a,b in zip([0]+basis,basis+[0])]
    return out

def cleared(d,c,z):
    n = 2*d+1
    u = 1+z
    L = 2+Q(z,2*u*d)
    x = 1+L/d
    M = 1+Q(1,d)
    A = d+L**2+d*x**2
    T = d+L**4+d*x**4
    E = d+L**3-d*x**3
    D = L**2+2*L*x+3*x**2-4*A/n+c*c
    F = (2*A*A/n-T-2*M**4-c*c*(A-2*M*M))*(L+2*x)-E*D
    return D*d**4*n*u**2, F*d**10*n*u**5

def positive(g,c):
    for i,degree in enumerate((2,5)):
        slices = [coefficients([cleared(g+w,c,z)[i] for z in range(degree+1)])
                  for w in range(13 if g==11 else 1)]
        rows = [coefficients(column) for column in zip(*slices)]
        assert all(min(row)>=0 for row in rows)
        # Positive also at z = 0 and, after division by (1+z)^degree, at infinity.
        assert rows[0][0]>0 and rows[-1][0]>0

def radicals(g,c,q_bound,r_bound):
    t = Q(1,2*g)
    ell = 1-3*t
    u = 1-c+2*t
    a = 1+c
    def row(up):
        return (root(u*(1+ell),up)+root(2*t*ell,up))**2
    for v in (u,u+t):
        upper = (root((u+2*t-v)*(1+ell))+2*root(t*ell))**2
        lower = row(False)*(1+u/(v+t))*(a-v-t)/(a-u)
        assert upper < lower
    assert row(True)/(a-u) < q_bound
    assert (root((1-c+4*t)*(1+t))+2*t)**2/a < r_bound < 1
    assert 2*q_bound/(1-r_bound) < 3-2/c

for d in range(2,6):
    L = 2+Q(1,2*d)
    assert d+L**3-d*(1+L/d)**3 < 0

table = [(103,376,270),(101,361,235),(99,357,213),
         (97,362,200),(96,353,185),(95,348,175)]
for g,(C,U,V) in enumerate(table,6):
    c = Q(C,100)
    positive(g,c)
    radicals(g,c,Q(U,1000),Q(V,1000))
    print("d =",g if g<11 else "11 + w, w >= 0",": PASS")
