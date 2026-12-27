#!/usr/bin/env python3
"""Regenerate compact tree profiles and independently check the 49-vertex example."""
import argparse
from fractions import Fraction as F
from math import gcd

def profile(q):
    q=F(q)
    if q <= F(1,2):
        raise ValueError("the tree construction requires q > 1/2")
    A,B=q.numerator,q.denominator
    x=F(2*A,2*A-B); p,b=x.numerator,x.denominator
    d=p*p-b*b
    a=(-p*b**3)%(d*d)
    assert 0 < a < d*d
    h=2*d*d
    while True:
        r,L=1+B*h,(2*A-B)*h-1
        S=r*r-1
        J,rest=divmod(a*L-p*b**3,d*d)
        assert not rest and gcd(b,L)==1
        quotient,rest=divmod(J*S*S+r,L)
        assert not rest
        budget=r*r*(r-1)**2-2*r-J-quotient
        w=budget%(r*r)
        m=(w+2*r+1)//(2*r+2)
        v=m*(2*r+2)-w
        U=m*(r*r+2*r+2)+v*(2*r*r-1)
        M,rest=divmod(budget-U,r*r)
        assert not rest
        if J>=0 and M>=0 and 1<=L<r*r:
            break
        h*=2
    branches=((L,J),((r-1)**2,m),(S//2,v))
    assert all(1<=D<r*r and count>=0 for D,count in branches)
    rs=-r*r*(r-1)**2+2*r+M*r*r+sum(count*(1+F(S*S,D)) for D,count in branches)
    s=rs/r
    assert s == -F(1,L) and (r-1/s)/(2*(r-1)) == q
    N=1+M+2*(r*r+1)+sum(count*(r*r-D+1) for D,count in branches)
    return r,L,M,branches,N,s

def psd_rank(mat):
    a=[[F(x) for x in row] for row in mat]
    rank=0
    while a:
        assert all(row[i]>=0 for i,row in enumerate(a))
        k=next((i for i in range(len(a)) if a[i][i]>0),None)
        if k is None:
            assert all(x==0 for row in a for x in row)
            return rank
        idx=[i for i in range(len(a)) if i!=k]
        piv=a[k][k]
        a=[[a[i][j]-a[i][k]*a[k][j]/piv for j in idx] for i in idx]
        rank+=1
    return rank

def check_example():
    edges=[];N=1
    def add(parent):
        nonlocal N
        v=N;N+=1;edges.append((parent,v));return v
    for _ in range(2):
        center=add(0)
        for _ in range(16):add(center)
    for _ in range(7):add(0)
    leaf=add(0);center=add(leaf)
    for _ in range(5):add(center)
    assert N==49 and len(edges)==N-1
    A=[[0]*N for _ in range(N)]
    for i,j in edges:A[i][j]=A[j][i]=1
    # Six times the claimed spherical Gram matrix. All diagonals are 12:
    # in the original metric the squared norm is 2. On distinct pairs
    # the squared distances are 1 for an edge and 4/3 for a nonedge.
    G=[[8+A[i][j]+4*(i==j) for j in range(N)] for i in range(N)]
    for i in range(N):
        for j in range(i):
            assert F(G[i][i]+G[j][j]-2*G[i][j],6)==(1 if A[i][j] else F(4,3))
    # Gram of point differences from the last point: affine dimension.
    H=[[G[i][j]-G[i][-1]-G[-1][j]+G[-1][-1] for j in range(N-1)] for i in range(N-1)]
    sr,ar=psd_rank(G),psd_rank(H)
    assert sr==ar==47
    # Unit-edge simplex at t=1 has rank 48. Since its centered pencil
    # is affine in t, PSD rank 47 at t=4/3 implies first singularity there.
    return N,sr,ar

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('q',nargs='*',help='positive rational >1/2, written A/B or as an integer')
    args=parser.parse_args()
    N,sr,ar=check_example()
    print(f"Small explicit tree: N={N}; spherical rank={sr}; affine rank={ar}; squared radius=2.")
    for value in args.q:
        try:q=F(value);r,L,M,branches,N,s=profile(q)
        except (ValueError,ZeroDivisionError) as e:parser.error(str(e))
        print(f"q={q}; r={r}; L={L}; s={s}; ordinary leaves={M}; branches (D,multiplicity)={branches}; N={N}; dimension={N-2}.")

