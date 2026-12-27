"""Exact rational checks of the illustrative three-level chain (not the general proof)."""
from fractions import Fraction as F
from itertools import combinations

def b(p):
    t,c=p
    return c-t*t/2

def step(old,T):
    T=F(T)
    ans=[]
    for t,c in old:
        s=(T*T/2+c)/(T-t)
        ans.append((s,T*T/2-T*s))
    return old+ans+[(T,-T*T/2)]

def chain_test(p):
    assert all(x[0]<y[0] for x,y in zip(p,p[1:]))
    slopes=[(b(y)-b(x))/(y[0]-x[0]) for x,y in zip(p,p[1:])]
    assert all(x>y for x,y in zip(slopes,slopes[1:]))
    return slopes

def incidence(a,b):
    return a[1]+b[1]+a[0]*b[0]==0

def layers():
    a=[(F(0),F(0))]
    b0=step(a,1)
    c=step(b0,7)
    for p in (a,b0,c):
        chain_test(p)
    for j in range(3):
        q=c[3+j]
        assert incidence(q,c[j]) and incidence(q,c[6])
    assert incidence(c[6],c[6])
    # Old guaranteed incidence pattern: three positive/negative labels,
    # four directed cross-cluster edges plus two anchor edges.
    old_edges={(0,0),(2,2),(0,1),(1,0),(1,2),(2,1)}
    edges=old_edges|{(6,6)}
    for j in range(3):
        edges|={(3+j,j),(j,3+j),(3+j,6),(6,3+j)}
    assert len(edges)==19
    assert all(incidence(c[i],c[j]) for i,j in edges)
    return c,old_edges,edges

if __name__=='__main__':
    labels,old,edges=layers()
    for i,q in enumerate(labels,1):
        print(f'{i}: t={q[0]}, c={q[1]}, b={b(q)}')
    print('strict slopes:', ', '.join(map(str,chain_test(labels))))
    print(f'{len(labels)} labels, {len(edges)} guaranteed lifted edges: PASS')
