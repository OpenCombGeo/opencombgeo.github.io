#!/usr/bin/env python3
"""Exact finite arithmetic used in the Johnson and wheel counterexamples; no large graph built."""
from fractions import Fraction as Q
from math import comb
from itertools import combinations

# Wheel with rim indices 0,...,5 and hub 6.
n = 7
dist = [[0 if i == j else n for j in range(n)] for i in range(n)]
for i in range(6):
    j = (i + 1) % 6
    dist[i][j] = dist[j][i] = 1
    dist[i][6] = dist[6][i] = 1
for k in range(n):
    for i in range(n):
        for j in range(n):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
assert len({tuple(row) for row in dist[:6]}) == 6
A = [sum(dist[i][j] for i in (0, 2, 4)) for j in range(n)]
B = [sum(dist[i][j] for i in (1, 3, 5)) for j in range(n)]
assert A == B == [4] * 6 + [3]
assert all(sum(row[:6]) == 8 and row[6] == 1 for row in dist[:6])

# p(u) = 9/2 - 36u + 105u^2 - 56u^3 + 25u^4/2.
coeff = [Q(9, 2), Q(-36), Q(105), Q(-56), Q(25, 2)]
def derivative(c):
    return [i * c[i] for i in range(1, len(c))]
def evaluate(c, x):
    return sum(a * x**i for i, a in enumerate(c))
d1 = derivative(coeff)
d2 = derivative(d1)
assert d2 == [210, -336, 150]
assert d2[1] ** 2 - 4 * d2[0] * d2[2] == -13104
u0 = Q(1, 5)
assert evaluate(coeff, u0) == Q(134, 125)
assert evaluate(d1, u0) == Q(-8, 25)
assert evaluate(coeff, u0) + evaluate(d1, u0) * (2 - u0) == Q(62, 125) > 0
# Monotonicity quadratic 21/2 - 6u + (5/2)u^2.
assert Q(36) - 4 * Q(21, 2) * Q(5, 2) < 0

# Exact amplification and decimal digit count.
k = 200
a = Q(55, 9)
q = 6**k + k * 6**(k - 1)
partial = sum(Q(comb(k, j), 54**j) for j in range(9))
assert partial == Q(2804599376810121, 72301961339136)
assert partial > Q(103, 3) == 1 + Q(k, 6)
assert a**k > q
assert len(str(q)) == 158
# The limiting relative loss across the family is strictly above one percent.
assert 55**100 > 6 * 54**100

print("wheel rows: alternating sums = [4,4,4,4,4,4,3]")
print("polynomial: positive second derivative and tangent minimum 62/125")
print("binomial partial sum =", partial)
print("k =", k, "; graph order decimal digits =", len(str(q)))
print("exact strengthened lower ratio and one-percent family inequality: PASS")
print("No graph of order q was constructed or enumerated.")

# Johnson graph on 21 pairs; check actual graph distances and difference support.
pairs = list(combinations(range(7), 2))
N = len(pairs)
assert N == 21
D = [[2-len(set(a)&set(b)) for b in pairs] for a in pairs]
d = [[0 if i==j else 1 if D[i][j]==1 else N for j in range(N)] for i in range(N)]
for k in range(N):
    for i in range(N):
        for j in range(N):
            d[i][j] = min(d[i][j], d[i][k]+d[k][j])
assert d == D
assert len(set(map(tuple,D))) == N
diffs = {tuple(x-y for x,y in zip(a,b)) for a in D for b in D}
for i in range(7):
    for j in range(7):
        assert tuple(int(j in b)-int(i in b) for b in pairs) in diffs

# Exact bounds for the near-zero inequality and strict polynomial ratio.
r0sq = Q(122,25)
L0 = (7-r0sq)/2 + Q(1,1000)
assert L0 == Q(1061,1000)
assert 1-Q(6,7)*L0 == Q(634,7000) > Q(3,10)**2
assert 1-L0/7 == Q(5939,7000) > Q(921,1000)**2
assert Q(11,5)**2 < r0sq < Q(221,100)**2
assert 2-Q(3,10)-Q(921,1000) == Q(779,1000) < Q(79,100)
C = Q(489,100)
eps = Q(1,10**8)
assert C-r0sq == Q(1,100)
assert Q(1,1000)**2 > 49*eps
f0 = 21+eps*(C-7)
F0 = 441+eps*(C-49)
assert f0 > 0 and F0-21*f0 == eps/5 > 0
print("Johnson graph: 21 rows, graph distances and all single-element differences: PASS")
print("Johnson ratio =", F0/f0, "; exact excess over 21 =", F0/f0-21)

# K6 minus K3 moment mixtures.
patterns = [(0,0),(0,36),(27,9)]
for weights, b in [([Q(4,5),Q(1,5),Q(0)],Q(-1,5)),
                   ([Q(12,21),Q(1,21),Q(8,21)],Q(1,7))]:
    assert sum(weights) == 1
    plus, minus = [sum(w*p[i] for w,p in zip(weights,patterns)) for i in range(2)]
    assert plus == 6+12*b+18*b and minus == 6+12*b-18*b
print("K6 minus K3: exact moment-mixture coefficients: PASS")

# Constant inequalities used in the two infinite Johnson families.
# The displayed symbolic proof applies to all a>=3; these are the
# threshold rational constants, not a finite search standing for the proof.
assert Q(4,(10-2)*(10+1)) == Q(1,22)
assert 1+Q(1,44) == Q(45,44)
assert 9-2 >= Q(25,36)*9
assert 9+1 <= Q(10,9)*9
assert 9+3 <= Q(4,3)*9
assert Q(45,440) < Q(19,100)
assert Q(45,44)/Q(19,10) == Q(225,418) < Q(27,50)
assert Q(3,4)-Q(9,50) == Q(57,100)
assert 9-Q(23,22) > Q(81,100)*9
assert Q(23,22)/Q(19,10) == Q(115,209) < Q(57,100)
assert Q(1,2) < Q(57,100)
print("Infinite Johnson families: rational threshold inequalities: PASS")


# All-m classification: exact finite exceptions and rational inequalities.
# The appendix provides the analytic proof for unbounded m.  No numerical
# search over phases or finite cutoff for the infinite cases is used.
from math import isqrt
def Cstar(m):
    q = comb(m, 2)
    c = Q(q*m-m*m, q-1)
    assert c == m-2-Q(4,(m-2)*(m+1))
    return c

table = [
    (3,1,Q(-1,2),Q(0),Q(0)),
    (5,3,Q(-2,3),Q(25,9),Q(25,9)),
    (6,4,Q(-7,8),Q(81,16),Q(27,7)),
    (8,4,Q(-3,4),Q(25,4),Q(160,27)),
    (11,5,Q(-9,10),Q(256,25),Q(242,27)),
    (13,5,Q(-4,5),Q(289,25),Q(845,77)),
    (18,6,Q(-11,12),Q(625,36),Q(1215,76)),
    (20,6,Q(-5,6),Q(169,9),Q(3400,189)),
    (22,6,Q(-3,4),Q(81,4),Q(2299,115)),
]
for m,k,x,r2,c in table:
    assert 0<k<=m-2 and (m-2-k)%2==0 and abs(x)<=1
    assert x == Q(m-4-k*k,4*k)
    assert (k+2*x)**2 == r2 == m-4+4*x*x
    assert c == Cstar(m) and r2>=c
assert Cstar(7)==Q(49,10)>Q(122,25)
# Enumerate only a<=6 to check the exceptional list in the proof.
exceptions=[]
for a in range(2,7):
    for m in range(max(3,(a-1)**2+1),(a+1)**2):
        if (m-a)%2==0 or isqrt(m)**2==m:
            continue
        tau=m-a*a
        if m==7 or (a>=3 and tau in (1,3)):
            continue
        if (a>=3 and tau>=5) or (a>=6 and tau<=-3):
            continue
        exceptions.append(m)
assert exceptions==[3,5,6,8,11,13,15,18,20,22,24,35]

# tau>=5, a>=3: l>=15a^2/32 and integer l>=5.
assert Q(448,1000)**2>Q(1,5)
assert Q(24,25)>Q(9,10)**2
assert Q(16,15)*(1+Q(488,1000)**2)<Q(133,100)<Q(13,10)**2
assert 7*Q(52,100)**2<Q(19,10)
assert -Q(4,10)+Q(97,100*9)+Q(64*4,105*9)+Q(1,49*25)==-Q(2713,132300)<0

# tau<=-3, a>=6, by monotonic lower bound in a.
assert 1-Q(4,36)-Q(4,5)==Q(4,45)>0

# tau=-1, a>=7.
assert Q(7*7-7-2,2)>=Q(2,5)*7*7
assert Q(224,1000)**2>Q(1,20)
assert (1+Q(2265,10000)**2)/Q(8,10)<Q(132,100)<Q(27,20)**2
assert 1-Q(1,25**2)>Q(99,100)**2
assert 2*Q(50125,100000)**2/Q(199,100)<Q(254,1000)
assert Q(3,10)-Q(27,20)**2/49-Q(508,1000*7)>0

# Remaining three cases, a=4,5,6 and tau=-1.
assert Q(3,10)-Q(27,20)**2/16-Q(528,1000*4)==Q(1731,32000)>0
assert Q(1,2)/Q(19,10)<Q(264,1000)
assert Q(45,100)**2>Q(1,5)
assert 1+Q(49,100)**2<Q(1241,1000)
for a,p,l in [(4,9,5),(5,14,9),(6,20,14)]:
    assert p==(a*a+a-2)//2 and l==(a*a-a-2)//2
    assert 1-Q(1,p*p)>Q(9,10)**2
    assert p>=Q(a*a,2) and Q(27,20*a)>=Q(225,1000)
    if a>=5:
        assert Q(1241,2000*l)<Q(27,20*a)**2
assert (1-Q(45,100)-Q(4,100))/2==Q(51,200)
assert (1-Q(27,80)+Q(4,100))/2==Q(281,800)
J=(1-Q(27,80)**2)*(Q(281,800)**2/9+Q(149,200)**2/5)
assert J==Q(20368808579,184320000000)<Q(729,6400)
print("All-m Johnson classification: exact exceptional phase table, case list, and rational inequalities: PASS")
