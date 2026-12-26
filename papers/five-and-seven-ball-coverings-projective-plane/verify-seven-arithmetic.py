#!/usr/bin/env python3
"""Replay the exact scalar inequalities and seven-site signed averages."""
from fractions import Fraction as F
from itertools import combinations

def area_tan_squared(m):
    return (1-m)**2 * (1+2*m) / (1+3*m)**2

q = F(151, 500)
assert q*q - area_tan_squared(F(953, 2000)) == F(3104852431, 5902470250000)
assert F(147, 500) - (q - q**3/3 + q**5/5) == F(318180572747, 468750000000000)
assert F(47, 100)**2 - area_tan_squared(q) == F(52545641, 9082090000)
assert 2*(F(47, 100) + 9*F(147, 500)) == F(779, 125) < F(628, 100)

a, b, d = F(2, 5), F(73, 200), F(47, 200)
j, k, L, M = F(3, 10), F(7, 50), F(19, 100), F(7, 50)
assert a+b+d == 1 and all(0 <= z <= 1 for z in [a,b,d,j,k,L,M])
d0 = a*a + b*b + d*d + L*j*j + M*k*k
assert d0 == F(184147, 500000)
alpha, beta, gamma = a*b, a*d+L*j*(1-j), b*d+M*k*(1-k)
assert (alpha, beta, gamma) == (F(73, 500), F(1339, 10000), F(102631, 1000000))
q, g, f = F(39, 50), F(29, 20), F(9, 10)
coefficients = [
    (alpha/q, L*(1-j)**2 + beta/g),
    (alpha*q, gamma/f),
    (beta*g, M*(1-k)**2 + gamma*f),
]
assert coefficients == [
    (F(73, 390), F(53779, 290000)),
    (F(2847, 25000), F(102631, 900000)),
    (F(38831, 200000), F(1959119, 10000000)),
]
upper = (d0 + sum(map(max, coefficients))) / (1+L+M)
assert upper == F(1012541203, 1556100000)
assert F(651, 1000) - upper == F(479897, 1556100000)

rows = [(1,1,1,1), (1,1,-1,-1), (1,-1,1,-1), (1,-1,-1,1)]
for i, j in combinations(range(4), 2):
    assert sum(a*b for a,b in zip(rows[i],rows[j])) == 0
for i, j in combinations(range(1,4), 2):
    assert tuple(a*b for a,b in zip(rows[i],rows[j])) in rows[1:]
for i, j in combinations(range(4), 2):
    assert sum(row[i]*row[j] == -1 for row in rows[1:]) == 2

# Arithmetic in Q(sqrt(3)): (a,b) represents a+b*sqrt(3).
def mul(a,b):
    return a[0]*b[0]+3*a[1]*b[1], a[0]*b[1]+a[1]*b[0]
star=(F(5,13), F(2,13))
assert mul((F(5),-F(2)),star)==(1,0)
assert mul((F(5,3),-F(2,3)),star)==(F(1,3),0)
assert F(433,250)**2 < 3 and F(125,192) > F(651,1000)
print('Seven sites: exact area comparisons, nonstellar certificate, Walsh counts, and sharp radical verified.')
