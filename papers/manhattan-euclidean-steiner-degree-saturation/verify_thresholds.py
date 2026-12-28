"""Exact arithmetic for the displayed root bracket and elementary comparisons."""
from fractions import Fraction as F

def polynomial(lam):
    return 4*(lam-1)**2*(lam**2-2*(lam-1)**2)-1

a,b=F(33987,10000),F(8497,2500)
assert polynomial(a)==F(10844362943439,2500000000000000)>0
assert polynomial(b)==-F(19702237081,9765625000000)<0
assert 3<a<b
# Compare rational numbers c to positive multiples m sqrt(2), by squaring.
assert 4**2*2>5**2  # 6+4 sqrt(2) > 11.
assert 28**2*2>38**2  # 6+4 sqrt(2) > 44-24 sqrt(2).
assert 2**2*2>2**2  # 6+4 sqrt(2) > 8+2 sqrt(2).
assert 2**2*2>1**2  # 6+4 sqrt(2) > 7+2 sqrt(2).
print("PASS: exact rational polynomial signs and squared comparison constants.")
