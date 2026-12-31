"""Exact symbolic checks and finite Gauss--Radau rational-weight decision.

Run python3 -B check_arithmetic.py
or  python3 -B check_arithmetic.py --quadrature D E
Requires SymPy. All calculations are rational; no numerical root solving.
"""
import argparse
from math import lcm
import sympy as sp

t,s,z,d=sp.symbols('t s z d')

def moment(j,D):
    if j%2:return sp.S.Zero
    if not j:return sp.S.One
    return sp.prod(sp.Rational(2*k+1)/(D+2*k) for k in range(j//2))

def integrate_t(F,D):
    return sp.expand(sum(a*moment(k[0],D)
                         for k,a in sp.Poly(sp.expand(F),t).terms()))

def kernel(D,E):
    return sp.expand(sp.gegenbauer(E,sp.Rational(D,2),t)
                     +sp.gegenbauer(E-1,sp.Rational(D,2),t))

def decision(D,E):
    assert D>=3 and E>=1
    P=kernel(D,E)
    M=sp.binomial(D+E-1,E)+sp.binomial(D+E-2,E-1)
    assert P.subs(t,1)==M and sp.Poly(sp.gcd(P,(t-1)*sp.diff(P,t)),t).degree()==0
    for j in range(E+1):
        assert integrate_t(P*t**j,D)==1
    A=integrate_t((t-1)*sp.div(P-P.subs(t,s),t-s,t)[0],D).subs(s,t)
    W=sp.rem(A*sp.invert((t-1)*sp.diff(P,t),P,t),P,t)
    poly=sp.Poly(sp.resultant(P,z-W,t),z,domain=sp.QQ).monic()
    factors=sp.factor_list(poly)[1]
    if any(f.degree()!=1 for f,_ in factors):
        return poly,None,None
    weights=[-f.nth(0)/f.nth(1) for f,k in factors for _ in range(k)]
    assert len(weights)==E and sum(weights)==1-1/M and all(w>0 for w in weights)
    L=lcm(*(int((M*w).q) for w in weights))
    return poly,sorted(weights),L

def check_cubic():
    a=(d+2)*(d+4); b=3*(d+2); c=-b
    P=a*t**3+b*t**2+c*t-3
    assert sp.expand(sp.gegenbauer(3,d/2,t)+sp.gegenbauer(2,d/2,t)-d*P/6)==0
    J=(a*t+b-a)/d-(a*t*t+b*t+c)
    U=-(d-2)*(d+1)*(d+2)*(d+4)*t*t-(d-5)*(d-2)*(d+2)*t+2*(d+2)*(2*d*d+4*d-7)
    V=6*d*(d+1)*(d+5)
    Q=3*(d-2)*(d+1)*(d+2)*(d+4)*t*t-3*(d-2)*(d+2)*(d*d+5*d+10)*t-6*(d+2)*(d*d+d+3)
    assert sp.expand(V*J-U*(t-1)*sp.diff(P,t)-P*Q)==0
    assert sp.factor(P.subs(t,-2/(d+1))-(d-1)*(3*d*d+22*d+31)/(d+1)**3)==0
    assert sp.expand(sp.discriminant(P,t)-108*(d+1)*(d+2)**2*(d+5)**2)==0
    k=sp.symbols('k'); B=3*k*k+1
    H=z**3+B*z**2-B*z-B*(k*k+1)
    assert sp.expand(H.subs(z,-B)-2*B*k*k)==0
    assert sp.expand(H.subs(z,-B-1)+B*(k*k+2)+1)==0
    print('All strength-six symbolic identities: PASS')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--quadrature',nargs=2,type=int,metavar=('D','E'))
    args=parser.parse_args()
    check_cubic()
    for h in range(3,201):
        D=h*h-3
        counts=[sp.Rational(D*(D+3)-2+sign*h*(D-2),4) for sign in (-1,1)]
        assert all(v>0 for v in counts)
        assert lcm(*(int(v.q) for v in counts))==(2 if h%4==0 else 1)
    print('Strength-four sample parity checks (h=3,...,200): PASS')
    examples=[(3,1,1),(3,2,None),(6,2,1),(13,2,2),(22,2,1),(33,2,1),
              (3,3,None),(6,3,None),(11,3,None),(26,3,None)]
    for D,E,expected in examples:
        _,weights,L=decision(D,E)
        assert L==expected,(D,E,L)
        print(f'd={D}, e={E}: denominator lcm={L}; weights={weights}')
    if args.quadrature:
        D,E=args.quadrature
        poly,weights,L=decision(D,E)
        print(f'd={D}, e={E}: weight polynomial = {poly.as_expr()}')
        print(f'rational weights = {weights}; denominator lcm = {L}')

if __name__=='__main__':main()
