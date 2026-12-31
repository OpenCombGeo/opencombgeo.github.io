"""Exact finite coefficient-lex independent sanity check of the claimed optimizer.
Not needed for the analytic proof; not a claim about a uniform geometric threshold.
Run python -B regular-simplices-even-exact-optimizer-check.py [MAX_R]
"""
import sys
from math import comb

def prediction(r,k,s):
    step=4 if r<2*k-3 else 2
    base=(s//(step*r))*step
    residual=s-base*r
    full,left=divmod(residual,step)
    vals=[base+step]*full
    if left: vals.append(base+left)
    vals += [base]*(r-len(vals))
    return tuple(sorted(vals))

def objective_polynomial(a,k):
    # p[z][q] exact integer coefficients of product of linear-in-q quadratics.
    p=[[0]*(k+1) for _ in range(k+1)]
    p[0][0]=1
    for d in a:
        delta=int(d%4!=0)
        new=[row[:] for row in p]
        for j in range(k+1):
            for i,b in enumerate(p[j]):
                if not b: continue
                for l,c in ((1,d),(2,d-delta)):
                    if j+l<=k:
                        new[j+l][i]+=b*c
                        if i<k:new[j+l][i+1]+=b
        p=new
    return tuple(reversed(p[k]))

def possible(r,s):
    # All sorted deviation multisets inside [0,4], no assumptions on parity.
    for a0 in range(r+1):
        for a1 in range(r-a0+1):
            for a2 in range(r-a0-a1+1):
                a3=4*(r-a0-a1-a2)+a1+2*a2-s
                a4=r-a0-a1-a2-a3
                if a3<0 or a4<0:continue
                yield tuple([0]*a0+[1]*a1+[2]*a2+[3]*a3+[4]*a4)

def main(maxr):
    total=0
    for r in range(4,maxr+1):
        for k in range(4,r+1):
            for s in range(4*r):
                best=None; winners=[]
                for a in possible(r,s):
                    v=objective_polynomial(a,k)
                    if best is None or v>best:best=v;winners=[a]
                    elif v==best:winners.append(a)
                assert winners==[prediction(r,k,s)],(r,k,s,winners,prediction(r,k,s))
                total+=1
        print('r=',r,'PASS',flush=True)
    print(total,'parameter/residue cases; exact polynomial lexicographic optimizer PASS')
if __name__=='__main__':main(int(sys.argv[1])if len(sys.argv)>1 else 12)
