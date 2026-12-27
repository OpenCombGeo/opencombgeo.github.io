"""Reproduce the exact length-229 Paley orbit sums and sign vector.

Run: python3 verification/verify_orbit_table.py
Uses only the Python standard library. No numerical optimization or
exhaustive search over cyclic codes is performed.
"""
from math import isqrt, gcd
p, g = 229, 6
assert all(p % a for a in range(2, isqrt(p) + 1))
assert pow(g, 228, p) == 1
assert [pow(g, k, p) for k in (114, 76, 12)] == [228, 134, 165]
assert [pow(3, k, p) for k in (57, 19, 3)] == [1, 134, 27]

def chi(a):
    a %= p
    if a == 0:
        return 0
    e = pow(a, (p-1)//2, p)
    assert e in (1, p-1)
    return 1 if e == 1 else -1

H = {pow(g, 6*j, p) for j in range(38)}
assert len(H) == 38
orbits = [{0}] + [{pow(g,i,p)*h % p for h in H} for i in range(6)]
assert sum(map(len,orbits)) == p and len(set.union(*orbits)) == p
counts = []
for i in range(6):
    vals = [chi(1-pow(g,i,p)*h) for h in H]
    counts.append((i,pow(g,i,p),vals.count(1),vals.count(-1),vals.count(0),sum(vals)))
assert counts == [(0,1,22,15,1,7),(1,6,16,22,0,-6),
                  (2,36,17,21,0,-4),(3,216,19,19,0,0),
                  (4,151,17,21,0,-4),(5,219,22,16,0,6)]
c = [v[-1] for v in counts]
q = [[0] + [38*(-1)**i for i in range(6)]]
q += [[(-1)**i] + [(-1)**i*c[(j-i)%6] for j in range(6)] for i in range(6)]
x = [1,1,-1,1,-1,-1,-1]
out = [sum(a*b for a,b in zip(row,x)) for row in q]
assert out == [152,8,-2,8,-14,-14,10]
assert all((a+b)%3 == 0 for a,b in zip(out,x))
word = [0]*p
for val,O in zip(x,orbits):
    for i in O:
        word[i] = val
assert all(v in (-1,1) for v in word)
assert sum(word) == -75
# Direct application of the full p-by-p matrix, independent of orbit table.
assert all((sum(chi(i-j)*word[j] for j in range(p))+word[i])%3 == 0
           for i in range(p))
for row in counts:
    print(*row)
print('coordinate sum:',sum(word))
print('orbit product:',out)
print('All exact checks passed.')
