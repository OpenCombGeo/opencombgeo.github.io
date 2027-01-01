"""Exact verifier. Read the witnesses directly from the manuscript; no external modules."""
from fractions import Fraction as Q
from pathlib import Path
import re


def check(ok, label):
    if not ok:
        raise ValueError(label)


def rank(rows):
    a = [list(map(Q, row)) for row in rows]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        for k in range(r+1, len(a)):
            t = a[k][j] / a[r][j]
            a[k] = [x-t*y for x, y in zip(a[k], a[r])]
        r += 1
    return r


def verify(c, n, d, negative=False):
    check(len(c) == n and all(len(r) == n for r in c), 'matrix shape')
    diag = [r[i] for i, r in enumerate(c)]
    off = [(r[i], v) for i, r in enumerate(c) for j, v in enumerate(r) if j != i]
    gap = min(a+b for a, b in off)
    top = max(b for a, b in off)
    check(min(diag)>0 and gap>0 and top<=0 and (not negative or top<0), 'intervals')
    check(rank(c)==d, 'exact rank')
    print(n, 'contacts; rank', d, 'diagonal range', min(diag), max(diag),
          'off-diagonal maximum', top, 'minimum row margin', gap)
    return min(diag), max(diag), top, gap


def circulant(row):
    check(len(row)==6 and row[:0:-1]==row[1:], 'symmetric circulant')
    return [[row[(j-i)%6] for j in range(6)] for i in range(6)]


def product(a,b):
    return [[sum(x*y for x,y in zip(r,s)) for s in zip(*b)] for r in a]


src = Path(__file__).with_name('paper.tex').read_text(encoding='utf-8')
def read(name, n, width):
    hits = re.findall(r'\\begin\{verbatim\}\s*'+name+r'\n([^\\]+)\\end\{verbatim\}', src)
    check(len(hits)==1, 'unique data block '+name)
    rows = [list(map(int, line.split())) for line in hits[0].strip().splitlines()]
    check(len(rows)==n and all(len(r)==width for r in rows), 'shape '+name)
    return rows


h,f,g47 = map(circulant, read('H F 47G',3,6))
g = [[Q(v,47) for v in r] for r in g47]
check(rank(h)==6 and product(h,g)==product(f,f), 'Schur complement')
verify([a+b for a,b in zip(h+f,f+g)],12,6)
x,y = (read(name,17,7) for name in ('X','Y'))
c = product(x,list(zip(*y)))
check(verify(c,17,7,True)==(2499972607,2500044109,-71862,64369), 'printed margins')
check(any(r[j]*s[j] != s[i]*r[i] for i,r in enumerate(c) for j,s in enumerate(c)), 'nonsymmetry')
clebsch = [[int(i==j)-int(bin(i^j).count('1') in (1,4)) for i in range(16)] for j in range(16)]
check(rank(clebsch)==6, 'closed endpoint')
R = Q(13**13,12**12)
check(R < Q(3397,100) and (Q(3397,100)-17)**2<288 and R<Q(1341501,1000000)**12, 'rate')


# Four-dimensional sector comparison, Section 9.
from math import isqrt, prod
q=1000
t=3*q
r=2
margins=[]
for m in range(8,2518):
    while (r+1)**3<=m:
        r+=1
    a,b,c=max(v for v in ((r,r,r),(r,r,r+1),(r,r+1,r+1)) if prod(v)<=m)
    u=m-a*b*c
    L=a*b+b*c+a*c+(isqrt(4*u-1)+1 if u else 0)
    while ((t+1)**4-2*(t+1)**3*q+11*(t+1)**2*q**2+
           14*(t+1)*q**3+24*q**4<=24*m*q**4):
        t+=1
    margins.append((18*q**3+11*t*q**2+t**3-6*q**3*L,m))
check(min(margins)==(502442625,15),'four-dimensional sector margin')
print(len(margins), 'sector comparisons; minimum scaled margin and size:',min(margins))
print('Exact checks passed.')
