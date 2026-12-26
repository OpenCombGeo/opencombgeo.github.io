#!/usr/bin/env python3
"""Replay the two finite tables and the harmonic ray arithmetic in paper.tex.

Python 3 with SymPy; the proof in the paper does not assume this code.
Every test is exact. No geometry input beyond six angles, and no search for t.
"""
from itertools import combinations
from sympy import Matrix, Rational, cos, eye, pi, simplify, sin, sqrt, symbols, zeros

s = sqrt(3)
a = sqrt(2)
l = symbols('lambda', positive=True)
angles = [pi*i/6 for i in range(6)]
B = Matrix([[cos(x) for x in angles], [sin(x) for x in angles]])
Q = Matrix([[cos(3*x), sin(3*x), cos(5*x), sin(5*x)] for x in angles])
assert (B*Q).applyfunc(simplify) == zeros(2, 4)
assert (Q.T*Q).applyfunc(simplify) == 3*eye(4)
triples = list(combinations(range(6), 3))
assert all(B[:, [i, j]].det().is_positive for i, j in combinations(range(6), 2))

def bits(m):
    return tuple((m >> i) & 1 for i in range(6))

def mask(d):
    m = sum(x << i for i, x in enumerate(d))
    return m if m < 32 else 63 ^ m

def key(triple):
    return ''.join(map(str, triple))

def signatures(m):
    b = bits(m)
    result = {}
    for triple in triples:
        sub = tuple(b[i] for i in triple)
        if sub == (0, 1, 0):
            result[key(triple)] = 1
        elif sub == (1, 0, 1):
            result[key(triple)] = -1
    return result

full = {m: signatures(m) for m in range(32)
        if set(''.join(signatures(m))) == set('012345')}

def orbit(m):
    found, pending = {m}, [m]
    while pending:
        b = bits(pending.pop())
        for new in [(1-b[-1],)+b[:-1], (b[0],)+tuple(1-x for x in b[1:][::-1])]:
            n = mask(new)
            if n not in found:
                found.add(n)
                pending.append(n)
    return found

targets = {
    2: (6, '012 013 014 015'),
    4: (12, '023 024 025 123 124 125'),
    10: (6, '012 014 015 034 035 -123 234 235'),
    12: (2, '024 025 034 035 124 125 134 135')
}
assert len(full) == 26
assert set().union(*(orbit(i) for i in targets)) == set(full)
for i, (n, labels) in targets.items():
    assert len(orbit(i)) == n
    assert ['-'*(sign < 0)+triple for triple, sign in full[i].items()] == labels.split()

edges = {}
for U in triples:
    V = tuple(i for i in range(6) if i not in U)
    if U > V:
        continue
    e = []
    for c in [(0, 1, 0), (1, 0, 1)]:
        word = [0]*6
        for indices, vals in [(U, (0, 1, 0)), (V, c)]:
            for i, x in zip(indices, vals):
                word[i] = x
        e.append(mask(word))
    edges[key(U)+'/'+key(V)] = tuple(sorted(e))
assert edges == {
    '012/345': (18, 21), '013/245': (18, 25), '014/235': (10, 25),
    '015/234': (10, 22), '023/145': (20, 25), '024/135': (12, 25),
    '025/134': (12, 22), '034/125': (12, 21), '035/124': (12, 26),
    '045/123': (20, 26)
}
S = Matrix([[1-2*x for x in bits(m)]
            for m in sorted(set().union(*(set(e) for e in edges.values())))])
assert S.T*S == Matrix(6, 6, lambda i, j: 8 if i == j else -4 if abs(i-j) == 1
                       else 4 if abs(i-j) == 5 else 0)

def ray(k):
    i, j, h = map(int, k[-3:])
    w = zeros(6, 1)
    w[i] = B[:, [j, h]].det()
    w[j] = -B[:, [i, h]].det()
    w[h] = B[:, [i, j]].det()
    assert (B*w).applyfunc(simplify) == zeros(2, 1)
    raw = Matrix.diag(l, l, 1, 1)*Q.T*w*2/s
    return (raw*(-1 if k.startswith('-') else 1)).applyfunc(simplify)

def v(*xs):
    return Matrix(xs)

def eq(x, y):
    if isinstance(x, Matrix) or isinstance(y, Matrix):
        assert (x-y).applyfunc(simplify) == zeros(*x.shape), (x, y)
    else:
        assert simplify(x-y) == 0, (x, y)

def data(rep):
    labels = labels_for(rep)
    return [(k, ray(k)) for k in labels]

def labels_for(rep):
    return targets[rep][1].split()

eq(ray('012'), v(0, -l, s, -1))
norm_long = 4*(l*l+1)
norm_short = l*l+4
a12 = ['024', '135']
for k, u in data(12):
    eq(u.dot(u), 9*l*l if k in a12 else norm_long)
eq(ray('024'), v(3*l, 0, 0, 0))
eq(ray('135'), v(0, 3*l, 0, 0))
mixed = [u for k, u in data(12) if k not in a12]
eq(sum(mixed, zeros(4, 1))/6, l*(s+1)/2*v(1, 1, 0, 0))
for u in mixed:
    eq(u.dot(v(1, 1, 0, 0)), l*(s+1))

long10 = ['014', '034', '035', '235']
v10 = v((s-1)/(2*l), (s-1)/(2*l), 1, -1)
for k, u in data(10):
    eq(u.dot(u), norm_long if k in long10 else norm_short)
    eq(u.dot(v10), 3 if k in long10 else (s+3)/2)
rawH = ray('014')+ray('235')
rawL = ray('034')+ray('035')
eq(rawH, v(l*(s-1), l*(s-1), s+1, -s-1))
eq(rawL, v(l*(s+1), l*(s+1), 2, -2))
mu = (s+1)/3
numerator = (mu*rawH+(1-mu)*rawL)/4
eq(numerator.dot(numerator), (2+s)*l*l/36+Rational(8, 9))

v2 = v(1, -1, 3, -1)
v4 = v(3, 1, 0, 2)
for rep, center, check in [
    (2, v2, {
        '012': (norm_short, l+3*s+1), '013': (norm_long, l*(1+s)+6),
        '014': (norm_long, l*(1+s)+3*s+1), '015': (norm_short, l+6)
    }),
    (4, v4, {
        '023': (norm_long, (3*s-1)*l+4), '024': (9*l*l, 9*l),
        '025': (norm_long, (3*s+1)*l+2), '123': (norm_short, 3*l+2*s),
        '124': (norm_long, (3*s+1)*l+2), '125': (norm_long, (3+s)*l+2*s)
    }),
]:
    for k, u in data(rep):
        eq(u.dot(u), check[k][0])
        eq(u.dot(center), check[k][1])

# Normalized Gram of the primary-source arrangement, in its printed order.
amy = Matrix([[1, 0, 0, 0], [-1, 0, 1, -1], [0, 0, 1, 0],
              [0, 1, -1, -1], [0, 1, 0, 0], [1, -1, 0, -1]])
amy = Matrix.diag(1, 1/s, -1, -1/s, 1, 1/s)*amy
harmonic = Q*Matrix.diag(1/a, 1/a, 1, 1)*sqrt(Rational(2, 3))
eq(amy*amy.T, harmonic*harmonic.T)

t0 = 8-4*s
f0 = 1/(1+t0)
U = (2+s)*l*l/(4*(1+l*l))
V = ((2+s)*l*l/36+Rational(8, 9))/(1+l*l)
G = 9*l*l/(4*(l*l+1)*(2*l*l+2-s))
H = 6*(2+s)*l*l/(4*(l*l+4)*(2*l*l+2-s))
for x in [U, V, G]:
    eq(x.subs(l, sqrt(t0)), f0)
assert simplify((H-G).subs(l, sqrt(t0))).is_positive
assert all(simplify((x-U).subs(l, 1)).is_positive for x in [H, G])
assert simplify(Rational(1, 2)-f0).is_positive
print('26 antipodal masks, 4 orbits, 10 complementary splits; exact checks passed.')
