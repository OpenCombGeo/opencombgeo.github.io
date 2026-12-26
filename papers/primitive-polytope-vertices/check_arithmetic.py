"""Exact binomial comparisons and generating function check, using Python 3 only."""
from math import comb
from fractions import Fraction

def U(l,n):
    if l == 0: return 1
    if l == 1: return 2
    return comb(n-(l+1)//2,n-l)+comb(n-(l+2)//2,n-l)

def T(k,d):
    return sum(comb(k,j)*U(k-j,d-j) for j in range(k+1))

print('d  all  noncube')
for d in range(3,21):
    assert T(0,d) == 1 and T(1,d) == 3 and T(2,d) == d+5
    if 4 <= d <= 18:
        assert T(3,d) == 5*d
        assert all(64*T(k,d) <= 5*d*4**k for k in range(3,d))
    if d >= 19:
        assert 4*d+5 < 4*(d+5)
        assert d*d+21*d-30 < 32*(d+5)
        upper = max(Fraction(T(k,d),4**k) for k in range(5,d))
        assert upper == {19:Fraction(693,512),20:Fraction(1533,1024)}[d]
        assert upper < Fraction(d+5,16)
    noncube = 2**d * max(Fraction(3,4),Fraction(d+5,16))
    assert noncube.denominator == 1
    print(d,max(2**d,int(noncube)),int(noncube))

# Coefficients of sum_{d>=1} sum_{k<d} 2^(d-2k) T(k,d) w^d.
# The proposed numerator is 2w-w^2; denominator is
# (1-w)(1-3w+2w^2-w^3/2) = 1-4w+5w^2-(5/2)w^3+w^4/2.
coeff = [Fraction(0)]
den = [1,-4,5,Fraction(-5,2),Fraction(1,2)]
for d in range(1,31):
    numerator = {1:2,2:-1}.get(d,0)
    recurrence = numerator - sum(den[j]*coeff[d-j] for j in range(1,min(d,4)+1))
    direct = sum(Fraction(2)**(d-2*k)*T(k,d) for k in range(d))
    assert recurrence == direct
    coeff.append(recurrence)
print('All exact comparisons and 30 generating-function coefficients verified.')
