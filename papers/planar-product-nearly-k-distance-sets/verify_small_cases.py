"""Exhaustive integer check of the only rank table used in Section 6."""
from itertools import product

def products(r, a, b, c):
    return (a*b, (r+1-a)*c, (r+1-b)*(r+1-c))

def states(r):
    for a,b,c in product(range(1,r+1), repeat=3):
        yield (a,b,c), products(r,a,b,c)

assert max(sum(p) for _,p in states(2)) == 7
assert max(sum(p) for _,p in states(3)) == 13
relaxed, legal = [], []
for x,p in states(3):
    for j in [None,0,1,2]:
        sizes=tuple(min(5,v+(i==j)) for i,v in enumerate(p))
        if sum(sizes)>12: relaxed.append((x,j,sizes))
        if j is not None and p[j]==4 and sizes[j]==5: continue
        legal.append(sum(sizes))
assert len(relaxed)==3 and {x for x,_,_ in relaxed} == {(2,2,2)}
assert max(legal)==12
print('OK: double/triple endpoint products 7/13; five-point cap and injectivity give 12.')
