"""Generate or check a short labelled branching certificate for the nine-disk lemma.
python certificate.py make ; python certificate.py check. Uses only Python stdlib.
Each stored node is [unsatisfied demand's index, list of children in mark order].
An empty list certifies that the indicated demand has no compatible mark.
"""
from itertools import combinations as C
from pathlib import Path
import json,sys
from verify import triangulations
U=tuple(range(9)); P=list(C(U,2))
def atoms(T):
    E={e for j,e in enumerate(P) if T>>j&1}
    A=[(e,k) for e in P for k in U if k not in e
       and all(tuple(sorted((v,k))) in E for v in e)]
    D=[{i for i,(p,v) in enumerate(A) if p==q} for q in P if q not in E]
    for s in C(U,6):
        for left in C(s,3):
            if s[0]!=left[0]:continue
            D.append({i for i,(p,v) in enumerate(A) if set(p)<=set(s)
                      and v in s and len(set(p)&set(left))==1})
    return A,D

def build(T):
    A,D=atoms(T);V=[frozenset(e+(k,)) for e,k in A]
    P0=[set(e) for e,k in A]
    incompatible=[{j for j in range(len(A)) if j!=i and (P0[i]<=V[j] or P0[j]<=V[i])}
                  for i in range(len(A))]
    def go(X,pending,avail):
        assert pending, ('counterexample',T,X)
        di=min(pending,key=lambda i:(len(D[i]&avail),i))
        candidates=sorted(D[di]&avail);kids=[]
        for i in candidates:
            bad=set(incompatible[i])|{i}
            for h in X:
                if V[i].isdisjoint(V[h]):
                    bad.update(j for j in avail if V[j].isdisjoint(V[i]|V[h]))
            kids.append(go(X+[i],[d for d in pending if i not in D[d]],avail-bad))
        return [di,kids]
    return go([],list(range(len(D))),set(range(len(A))))

def check(T,tree):
    # Independently recompute live child labels by direct inspection of the path,
    # not a propagated compatibility state, not using the author's search.
    A,D=atoms(T)
    nodes=0
    def allowed(X,j):
        e,k=A[j]; Y=set(e+(k,))
        for i in X:
            b,l=A[i]; Z=set(b+(l,))
            if set(e)<=Z or set(b)<=Y:return False
        for h,i in C(X,2):
            a,x=A[h];b,y=A[i]
            if len(Y|set(a+(x,))|set(b+(y,)))==9:return False
        return True
    def go(X,tr):
        nonlocal nodes
        nodes+=1
        assert type(tr)==list and len(tr)==2;d,children=tr
        assert type(d)==int and 0<=d<len(D) and D[d].isdisjoint(X)
        live=[j for j in sorted(D[d]) if allowed(X,j)]
        assert len(children)==len(live)
        for j,c in zip(live,children):go(X+[j],c)
    go([],tree);return nodes

if __name__=='__main__':
    root=Path(__file__).resolve().parent; _,trees=triangulations()
    dump=root/'certificate.json'
    if sys.argv[1:] == ['make']:
        cert={str(t):build(t) for t in trees}
        dump.write_text(json.dumps(cert,sort_keys=True,separators=(',',':'))+'\n')
    else: assert sys.argv[1:]==['check']
    data=json.loads(dump.read_text());assert set(data)==set(map(str,trees))
    res=[check(t,data[str(t)]) for t in trees]
    print('independently validated proof nodes:',sum(res),'across',len(res),'templates; maximum',max(res))
    print(res)
