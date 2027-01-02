#!/usr/bin/env python3
"""Exact check of small odd replacement lengths, using integer arithmetic only.
Each endpoint-distance pattern is normalized by its minimum; the possible
patterns obey |a_ij-a_i'j'| <= 1 on adjacent positions of the 2-by-2 array.
The script checks a negative quadratic value for each of the 38 cases.
"""
from itertools import product

# Flattened 3x3 mixed Gram block -> vector (U0,U1,V-1,V0,V1,W-1,W0,W1).
WITNESSES = {
 (0,0,0,0,0,0,0,0,0): (2,1,1,1,0,1,1,0),
 (-1,0,0,0,0,0,0,0,0): (1,1,1,1,0,1,1,0),
 (1,0,0,0,0,0,0,0,0): (1,2,0,1,1,0,1,1),
 (2,0,0,0,0,0,0,0,0): (1,2,0,1,1,0,1,1),
 (-1,0,0,0,-2,0,0,0,-2): (1,0,0,1,0,0,1,0),
 (-2,0,0,0,-2,0,0,0,-2): (1,0,1,0,0,1,0,0),
 (0,0,-1,0,0,0,0,0,0): (1,1,1,1,0,0,1,1),
 (0,0,0,0,0,0,-1,0,0): (1,1,0,1,1,1,1,0),
 (0,0,1,0,1,1,1,1,0): (2,0,1,1,-1,1,1,-1),
 (0,0,0,0,0,1,0,1,1): (2,1,1,1,0,1,1,0),
}

def patterns():
    pairs = ((0,1),(0,2),(1,3),(2,3))
    return [a for a in product(range(3), repeat=4) if min(a)==0
            and all(abs(a[i]-a[j])<=1 for i,j in pairs)]

def cross_block(L,a):
    m=(L-1)//2
    def D(t,s):
        u,v=m-t,m-s
        assert 0<=u<=L and 0<=v<=L
        p,q=(u,L-u),(v,L-v)
        return min(L*a[2*i+j]+p[i]+q[j] for i,j in product(range(2),repeat=2))
    return tuple(D(t+1,s)+D(t,s+1)-D(t,s)-D(t+1,s+1)
                 for t,s in product(range(-1,2),repeat=2))

def energy(M,c):
    u,v,w=c[:2],c[2:5],c[5:]
    return (2*sum(x*x for x in c)
          - 2*sum(u[i]*(v[j+1]+w[j+1]) for i in range(2) for j in range(-1,2) if i-j in (0,1))
          + 2*sum(v[i]*M[3*i+j]*w[j] for i,j in product(range(3),repeat=2)))

def main():
    a_list=patterns(); assert len(a_list)==19
    checked=0; observed=set()
    for L in (5,7):
        for a in a_list:
            M=cross_block(L,a); observed.add(M)
            c=WITNESSES[M]; q=energy(M,c)
            assert q==-2,(L,a,M,c,q)
            checked+=1
            print(L,''.join(map(str,a)),M,c,q)
    assert checked==38 and observed==set(WITNESSES)
    print('PASS: 38 exact integer checks, 19 normalized arrays per edge length, ten observed blocks.')

if __name__=='__main__':
    main()
