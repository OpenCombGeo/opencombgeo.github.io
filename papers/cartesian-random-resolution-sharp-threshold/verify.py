from itertools import product, combinations
from fractions import Fraction
from collections import Counter
from math import gcd

def centered(M):
    q=len(M[0])
    D={}
    for i in range(len(M)):
      for j in range(len(M)):
        D[i,j]=tuple(tuple(a-b-c+d for a,b,c,d in zip(M[i][k],M[j][k],M[i][0],M[j][0])) for k in range(q))
    return D

def scalar(A):
    return [[(v,) for v in row] for row in A]

def rank(vectors):
    X=[list(map(Fraction,v)) for v in vectors]
    if not X: return 0
    r=0
    for j in range(len(X[0])):
      i=next((i for i in range(r,len(X)) if X[i][j]),None)
      if i is None: continue
      X[r],X[i]=X[i],X[r]
      t=X[r][j];X[r]=[v/t for v in X[r]]
      for i in range(r+1,len(X)):
        t=X[i][j]
        if t:X[i]=[x-t*y for x,y in zip(X[i],X[r])]
      r+=1
      if r==len(X):break
    return r

for q in range(2,13):
    P=scalar([[abs(i-j) for j in range(q)] for i in range(q)])
    H=scalar([[int(i!=j) for j in range(q)] for i in range(q)])
    for M in (P,H):
      D=set(centered(M).values())
      assert len(D)==q*(q-1)+1
    # Uniform Hamming separation cap.
    z=[int(0!=j)-int(1!=j) for j in range(q)]
    N=Counter(z)
    delta=1-max(Fraction(N[0],q),sum(Fraction(k*k,q*q) for k in N.values()))
    expected=Fraction(1,2) if q==2 else Fraction(2,q)
    assert delta==expected
    # Uniform detecting matrix integer alphabet.
    assert 1-max(Fraction(1,q),q*Fraction(1,q*q))==1-Fraction(1,q)

# Encode tree path indicators via edge cuts. Sample five-vertex tree with branching.
edges=((0,1),(1,2),(1,3),(3,4)); V=range(5)
cuts=[]
for e in edges:
    seen={e[0]};stack=list(seen)
    while stack:
      u=stack.pop()
      for f in edges:
        if f==e or u not in f:continue
        v=next(x for x in f if x!=u)
        if v not in seen:seen.add(v);stack.append(v)
    cuts.append(seen)
M=[[tuple(int((i in A)!=(j in A)) for A in cuts) for j in V] for i in V]
D=centered(M)
assert len(set(D.values()))==21
for e,(u,v) in enumerate(edges):
    projected={tuple(x[e] for x in d) for d in D.values()}
    assert len(projected)==3
    assert rank(D[u,v])==1
    assert all(not x[k] for x in D[u,v] for k in range(len(edges)) if k!=e)
assert rank([v for d in D.values() for v in d])==len(edges)
# Independent versus common scale, product of two ternary Hamming metrics.
q=3; V=list(product(range(q),repeat=2))
M=[[tuple(int(a!=b) for a,b in zip(u,v)) for v in V] for u in V]
D=set(centered(M).values())
assert len(D)==(1+q*(q-1))**2
assert all(len({tuple(v[j] for v in d) for d in D})==1+q*(q-1) for j in range(2))
Ms=scalar([[sum(x) for x in row] for row in M])
assert len(set(centered(Ms).values()))==len(D)
# Vertex and edge contribution functions, different zero sets in finite graph.
for q in range(2,9):
    for M,edges in (([[abs(i-j) for j in range(q)] for i in range(q)],list(zip(range(q-1),range(1,q)))),
                    ([[int(i!=j) for j in range(q)] for i in range(q)],list(combinations(range(q),2)))):
      rows=M+[list(map(min,zip(M[u],M[v]))) for u,v in edges]
      for i,j in combinations(range(len(rows)),2):
        assert len({a-b for a,b in zip(rows[i],rows[j])})>=2
print("PASS: path/Hamming alphabets, exact separation caps, independent tree/product encodings, mixed graph row distinctions")
