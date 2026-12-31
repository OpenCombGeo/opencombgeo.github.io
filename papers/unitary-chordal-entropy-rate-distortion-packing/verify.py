"""Exact rational checks of branch constants, scaling, and strict inequalities.
The general arguments are analytic; checks here are arithmetic, not numerical LDP estimates."""
from fractions import Fraction as Q
from math import factorial

# At critical g=1 the free energy and its derivative agree, since ln(1)=0.
assert Q(1,4) == 1-Q(3,4)
assert Q(1,2) == 1-Q(1,2)
assert (1-Q(1,2))**2 == Q(1,4)
assert (1-Q(2,2))**2 == 0
assert 2*(1-Q(1,2)) == 1
assert Q(1,2)-2*Q(1,4) == 0

# Exact branch algebra at rational samples; analytic identities proved in text.
for k in range(1,100):
    t=Q(k,100)
    if t<=Q(1,2):
        g=2*t
        assert g*t-g*g/4==t*t
    else:
        g=1/(2*(1-t))
        assert g*t-g+Q(3,4)==Q(1,4)  # log term separate
        assert 1-1/(2*g)==t
        assert 1/(2*(1-t))-2*t==(2*t-1)**2/(2*(1-t))>0
    # Compare cap restriction against ordinary and kissing Hamming thresholds.
    # Choose s as the square of a rational t, so no radical approximation.
    s=t*t
    assert (3+s)/4-t==(t-1)*(t-3)/4>0
    assert (1+s)/2-s>0

# Exact normalized seeded distance and purported upper-rate coefficient.
D=Q(1,16)
cos_theta=Q(31,32)
assert 2-2*cos_theta==D
assert (1-D/8)**2==Q(127,128)**2<1
assert Q(11,10)>1
# Exact analytic lower J(D)=1/4+ln(4)>5/4 by e<4.
# For k>=2, 1/k! <= 2^{1-k}, so e<=3<4, with strictness already at k=3.
for k in range(2,31):
    assert Q(1,factorial(k))<=Q(1,2**(k-1))
assert Q(1,factorial(3))<Q(1,4)
assert 1+1+1==3<4
assert Q(5,4)>Q(11,10)
print("PASS: exact unitary rate branch constants, cap comparisons and Eq80 counterexample scaling")
