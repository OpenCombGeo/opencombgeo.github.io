#!/usr/bin/env python3
"""Find candidate primal/dual vectors with HiGHS and verify all conditions exactly."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
from itertools import combinations
from fractions import Fraction as Q
from math import comb

expected = ["1","1","6/5","4/3","3/2","42/25","376/203","208/105","59/28","73/33","2328/1001"]

for n in range(2,13):
    subsets=[(k,S) for k in range(1,n//2+1) for S in combinations(range(n),k)]
    z=len(subsets)
    v=n+z+1
    # variables a_0,...,a_{n-1}, z_S, D; all inequality rows <=0.
    A=lil_matrix((2*z+n-1+n//2,v),dtype=int)
    for j,(k,S) in enumerate(subsets):
        for i in S:
            A[2*j,i]=1
            A[2*j+1,i]=-1
        A[2*j,n+j]=A[2*j+1,n+j]=-1
    for i in range(n-1):
        A[2*z+i,i]=1
        A[2*z+i,i+1]=-1
    for k in range(1,n//2+1):
        row=2*z+n-2+k
        for j,(kk,S) in enumerate(subsets):
            if kk==k:A[row,n+j]=1
        A[row,-1]=-comb(n,k)
    eq=np.zeros((2+n,v),dtype=int)
    eq[0,:n]=1
    eq[1,:n]=[2*i-n+1 for i in range(n)]
    for i in range(n):
        eq[2+i,i]+=1
        eq[2+i,n-1-i]+=1
    b_eq=np.r_[0,n*(n-1),np.zeros(n,dtype=int)]
    A=A.tocsr()
    res=linprog(np.r_[np.zeros(v-1),1],A_ub=A,b_ub=np.zeros(A.shape[0]),A_eq=eq,b_eq=b_eq,bounds=[(None,None)]*n+[(0,None)]*(z+1),method='highs')
    assert res.success
    def rat(x): return Q(float(x)).limit_denominator(10**7)
    x=list(map(rat,res.x))
    y=list(map(rat,res.ineqlin.marginals))
    w=list(map(rat,res.eqlin.marginals))
    # Exact rational primal feasibility.
    assert all(sum(int(A.data[k])*x[A.indices[k]] for k in range(A.indptr[i],A.indptr[i+1]))<=0 for i in range(A.shape[0]))
    assert all(sum(int(eq[i,j])*x[j] for j in np.nonzero(eq[i])[0])==int(b_eq[i]) for i in range(len(b_eq)))
    assert all(t>=0 for t in x[n:])
    # Exact rational dual feasibility for a minimization with Ax<=0 and equality rows.
    assert all(t<=0 for t in y)
    dual=[Q(0)]*v
    for i in range(A.shape[0]):
        for k in range(A.indptr[i],A.indptr[i+1]):
            dual[A.indices[k]]+=int(A.data[k])*y[i]
    for i in range(len(w)):
        for j in np.nonzero(eq[i])[0]:
            dual[j]+=int(eq[i,j])*w[i]
    assert all(dual[j]==0 for j in range(n)) # free a
    assert all(dual[j]<=0 for j in range(n,v-1)) # nonnegative z
    assert dual[-1]<=1 # nonnegative objective variable
    # Agreement of exact primal/dual costs is the certificate.
    assert sum(int(b_eq[i])*w[i] for i in range(len(w)))==x[-1]==Q(expected[n-2])
    print(n,x[-1],"primal/dual PASS")
