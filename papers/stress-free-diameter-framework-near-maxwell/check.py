"""Exact symbolic consistency checks for the formulas in the note.

This is a supplement to the analytic proof, not a numerical rank test.
Requires SymPy. All identities are checked with exact rational arithmetic.
"""
from sympy import symbols, expand, factor, diff, Rational, simplify

p, c, t, m, d, n, k, eps = symbols("p c t m d n k eps")
D = 1+p*c
Q = (2*t*t-1)*D+c*(-1+4*t-4*t*t)

# D times the desired Gram norm equation, using H^-1 = I-cJ/D.
g2 = p*c*c+4*c*t+2*t*t
gsum = p*c+2*t
assert expand(D*g2-c*gsum**2-D*(1+c)-Q) == 0
assert expand(Q.subs(t,Rational(1,2))+D/2) == 0
assert expand(Q.subs(t,Rational(3,4))-(1+c*(p-2))/8) == 0
assert expand(diff(Q,t)-4*t*(1+c*(p-2))-4*c) == 0

# Barycentric coefficients use sum beta = (pc+2t)/D.
assert factor(gsum/D-1) == (2*t-1)/D
beta_special = t+c*(1-2*t)/D
assert simplify(beta_special-(t*(1+c*(p-2))+c)/D) == 0
beta_other = c*(1-2*t)/D
assert simplify(2*beta_special+(p-2)*beta_other-gsum/D) == 0

# Edge count and Maxwell bound, including parity deficit.
E = (p+1)*m+p*(p+1)/2-2+m-eps
M = d*n-d*(d+1)/2
assert expand((M-E).subs({n:d-1+m,p:d-2})-1-eps) == 0
h = k*n-k*(k+1)/2
assert expand(h.subs(k,k+1)-h-(n-k-1)) == 0

# The n=d+2 case.
assert expand(M.subs(n,d+2)-((d+2)*(d+1)/2-1)) == 0
assert simplify(1-(d-1)/(2*d)-(d+1)/(2*d)) == 0

print("PASS: exact Gram, root signs, derivative, barycentric, Maxwell and edge-count identities.")
print("The angle, affine-independence and stress arguments are proved analytically in the paper.")
