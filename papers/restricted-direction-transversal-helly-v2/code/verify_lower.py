"""Exact rational version of Halman's Example 5.6."""
from fractions import Fraction as F
from itertools import combinations
p = [(F(2), F(2)), (-F(9,4), F(0)), (-F(19,9), F(4)),
     (F(4,5), F(8)), (-F(3,2), F(-4)), (-F(1), F(12)),
     (F(5,7), F(-8))]
s = [F(1801,100), F(699,100), -F(7983,1700), -F(801,100)]
length = F(3999,1000)
assert min(max(abs(x-u), abs(y-v)) for (x,y),(u,v) in combinations(p,2)) == 4
assert length < 4
def gap(a, omitted=None):
    v = [y-a*x for i,(x,y) in enumerate(p) if i != omitted]
    return max(v)-min(v)-length*(1+abs(a))
full = [F(18109,900000), F(21593,700000), F(38583,1700000), F(1151,100000)]
assert [gap(a) for a in s] == full
assert min(full) > 0
witness = [0,3,0,2,2,1,1]
deleted = [-F(82754237,6300000), -F(199599,100000), -F(147849,100000),
           -F(581817,1700000), -F(774167,1700000), -F(425221,2100000),
           -F(98201,100000)]
assert [gap(s[j],i) for i,j in enumerate(witness)] == deleted
assert max(deleted) < 0
print("Lower bound PASS: seven disjoint closed squares, all four slopes fail, all seven deletions succeed")
