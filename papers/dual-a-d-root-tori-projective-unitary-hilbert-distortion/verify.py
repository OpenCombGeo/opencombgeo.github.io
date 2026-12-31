"""Exact rational arithmetic checks for the closed formulas and finite exceptional cases.
The general proof is analytic; this script checks constants, not numerical geometry."""
from fractions import Fraction as Q
from math import comb

# A-family circular proof: pi < 22/7 implies overlapping estimates (n >= 4).
pi2_upper = Q(22,7)**2
assert Q(9,16)*pi2_upper < 6
# Three-angle small-resultant branch and sharper chord branch.
assert Q(2,3)*Q(8,27)*pi2_upper < 2
assert Q(1,4) < Q(8,27)*(1+Q(2,3))
# D-family odd small cases.
assert [96-Q(60*q,2*q-1)-9*(4+Q(q,2)) for q in range(2,6)] == [
    Q(11), Q(21,2), Q(54,7), Q(25,6)]
assert Q(11,10)**2 < 2
assert 32*Q(3,8)-3 == 9
assert 32*Q(3,4)-3 == 21
assert 5*3 < 21

# Symbolic coefficient identity verified on integers; the displayed proof
# establishes it for all n, whereas this loop is an exact finite check.
for n in range(2,201):
    cA = Q(n*n-1,3*n*n)
    cD = Q(n-1,2*n) if n%2==0 else Q(2*n-1,4*(n+1))
    M = Q(n,2) if n%2==0 else Q(2*n-1,4)
    s = Q(n,n-1) if n%2==0 else Q(n+1,n)
    assert M/(s*n)==cD
    # Trace moment identities divided by dimension.
    assert 2*2*n*(n-1)//n == 4*(n-1)
    # Primal/dual objective identities in units of pi^2.
    assert Q(2,n)*Q(n,2)*cA==cA
    assert Q(2,n)/s*M/2==cD
    if n%2==0 and n>=4:
        assert 4+Q(n,2)<2*n
    if n%2==1 and n>=7:
        diff=4*(n*n-1)-Q(8,3)*n*(n-2)-(2*n-1)*(4+Q(n,2))
        assert diff==Q(n*(2*n-13),6)>0
assert Q(2-1,2*2)==Q(1,4)
assert Q(2*3-1,4*(3+1))==Q(4*4-1,3*4*4)
print("PASS: A/D exact rational constants, overlap and small-rank checks")
