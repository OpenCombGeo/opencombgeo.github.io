"""Exact replay of scalar identities and numerical budgets in the analytic proof.
This is a supplementary check, not a proof of the Fourier or matrix arguments.
"""
from fractions import Fraction as Q
import sympy as S
beta,alpha,N,I=S.symbols('beta alpha N I',nonzero=True)
g=1/beta;b=(1-g)*alpha;a=alpha*(N-1)
L2=(beta-1)/2; L3=(beta-1)*(g-S.Rational(1,2))
assert S.simplify(L2+L3-(1-g))==0
assert S.simplify(L2*(1-2*g)+L3)==0
A=b*b*(N-2)+2*b*g*(a-I)+g*g*alpha*alpha*N
assert S.simplify(A-alpha*a-(alpha*alpha*(2*g-1)-2*b*g*I))==0
# Fourier error estimate: coefficients of eps^2 and (eta+1/N)/alpha.
assert sum([3,1,8,256])<1000
assert sum([2,4,5,256])<1000
assert Q(1000,8000)==Q(1,8)
assert Q(2000,8000)==Q(1,4)
assert Q(1,8)+Q(1,4)<1
# Derivative remainder estimates with 0<t<=1: absorb lower inverse powers of t.
assert sum([32000,336])<40000
assert sum([40000,10,30,1,1])<10**6
# Final self-map and contraction.
assert Q(1,2)+Q(1,8)==Q(5,8)
assert Q(5,8)+Q(1,4)==Q(7,8)<1
print('PASS: exact normalization cancellation, flat autocorrelation identity, scalar error budgets, final contraction.')
