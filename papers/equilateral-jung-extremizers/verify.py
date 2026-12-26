#!/usr/bin/env python3
"""Verify the Jung counterexample and equilateral gap. No third-party packages."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
POS = [(3,3,3),(-4,-2,-3),(-2,-3,0),(0,4,4),
       (-2,-3,-4),(-2,1,-4),(-4,1,-4)]
V = POS + [tuple(-t for t in a) for a in POS]
PAIRS = list(combinations(range(4),2))
P = [(F(0),)*3] + [tuple(F(a,180) for a in v)
                     for v in [(11,-2,-9),(36,36,-12),(6,-4,38)]]
Q = [(F(0),)*3] + [tuple(F(a,1980) for a in v)
                     for v in [(396,396,-132),(336,-224,103),(66,-44,418)]]
R, S = F(199,315), F(142,225)
WIN = (1,4,9,12)
EQ = (1,9,10,12)

def check(claim, message):
    if not claim:
        raise ValueError(message)

def d3(rows):
    a,b,c = rows
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))

def dot(u,v):
    check(len(u)==len(v),"vector size")
    return sum(a*b for a,b in zip(u,v))

def transpose(a):
    return list(zip(*a))

def invdet(a):
    """Gauss-Jordan with exact pivots; return the inverse and signed determinant."""
    n=len(a)
    A=[[F(v) for v in row]+[F(i==j) for j in range(n)]
       for i,row in enumerate(a)]
    det=F(1)
    for j in range(n):
        k=next(i for i in range(j,n) if A[i][j])
        if k!=j:
            A[j],A[k]=A[k],A[j]
            det=-det
        p=A[j][j]
        det*=p
        A[j]=[t/p for t in A[j]]
        for k in range(n):
            if k!=j:
                t=A[k][j]
                A[k]=[u-t*v for u,v in zip(A[k],A[j])]
    check(all(A[i][j]==(i==j) for i in range(n) for j in range(n)),
          "Gauss-Jordan inversion")
    return [row[n:] for row in A],det

def dist(a,b):
    return max(dot(v,tuple(x-y for x,y in zip(a,b))) for v in V)

def matrix_rows():
    return [[(int(t==i)-int(t==j))*a for t in (1,2,3) for a in v]
            for i,j in PAIRS for v in V]

def supports():
    """A circuit orientation is chosen so its first unsigned minor has positive sign."""
    check(all(d3([POS[i] for i in t]) for t in combinations(range(7),3)),
          "a zero 3 by 3 minor")
    for t in combinations(range(7),4):
        z=[(-1)**j*d3([POS[t[k]] for k in range(4) if j!=k]) for j in range(4)]
        if z[0]<0:
            z=[-u for u in z]
        w={i+7*(u<0):F(abs(u),sum(map(abs,z))) for i,u in zip(t,z)}
        check(sum(w.values())==1 and all(v>0 for v in w.values()),"circuit weights")
        check(all(sum(q*V[k][j] for k,q in w.items())==0 for j in range(3)),
              "positive balance")
        yield t,tuple(sorted(w)),w

def flatten(points):
    return [v for a in points[1:] for v in a]

def main():
    A = matrix_rows()
    docs = json.loads((ROOT/'circuits.json').read_text(encoding='ascii'))
    check(len(docs)==35 and len(A)==84,"wrong certificate count")
    ids_seen=set()
    caps={}
    trivial=0
    zstar=flatten(P)
    check([dist(P[i],P[j]) for i,j in PAIRS]==[F(11,45)]+5*[1],
          "P pair lengths")
    check(all(dist(Q[i],Q[j])==1 for i,j in PAIRS),"Q pair lengths")
    check((d3(P[1:]),d3(Q[1:]))==(F(43,12150),F(-1,88)),"affine determinants")
    for item,(u,ids,w) in zip(docs,supports()):
        check(tuple(item['unsigned'])==u and tuple(item['signed'])==ids,"circuit identity")
        check([F(v) for v in item['weights']]==[w[k] for k in ids],"circuit weights differ")
        check(ids not in ids_seen,"duplicate support")
        ids_seen.add(ids)
        c=[w[t]*v for t in ids[1:] for v in V[t]]
        code=item['multipliers']
        lam={i:F(v) for i,v in code}
        check(len(lam)==len(code) and all(0<=i<84 and v>0 for i,v in lam.items()),
              "improper dual certificate")
        check(all(sum(q*A[i][j] for i,q in lam.items())==c[j] for j in range(9)),
              f"dual identity fails for {ids}")
        cap=sum(lam.values()); caps[ids]=cap
        check(cap==F(item['upper_bound']),"stored bound differs from rational sum")
        if item['kind']=='heaviest':
            trivial+=1
            check(cap==1-max(w.values()) and cap<=S,"bad elementary cap")
        else:
            check(item['kind']=='active-rows',"unknown certificate type")
        if ids==WIN:
            check(cap==R and dot(c,zstar)==R,"winning objective")
            ix=sorted(lam); M=[A[i] for i in ix]
            check(all(dot(a,zstar)==1 for a in M),"active constraints")
            inv,det=invdet(M)
            check(abs(det)==21600,"incorrect active determinant")
            stiffness=[max(abs(dot(row,col)) for row in A[:14])/lam[i]
                       for i,col in zip(ix,transpose(inv))]
            check(stiffness==[22,F(91,2),F(77,2),35,F(63,2),70,35,22,35],
                  "short-edge sensitivity")
        if ids==EQ:
            check(cap==S and dot(c,flatten(Q))==S,"equilateral objective")
    check(trivial==25 and len(ids_seen)==35,"not all circuits accounted for")
    check(max(cap for ids,cap in caps.items() if ids!=WIN)==S,"second bound")
    check(R-S==F(1,1575) and R/S==F(995,994),"absolute/relative gaps")
    check((F(11,45)-70*(R-S),F(11,45)+70*(R-S))==(F(1,5),F(13,45)),
          "near-extremal edge interval")
    print("PASS: 35 signed supports (up to reversal); all 35 rational dual certificates.")
    print("25 heaviest-point bounds; 10 active-row bounds; winning block |det| = 21600.")
    print("P and Q full dimensional; edge patterns (11/45,1,1,1,1,1) and (1,1,1,1,1,1).")
    print("j =",R,"; j_eq =",S,"; exact gap =",R-S)

if __name__=="__main__":
    main()

