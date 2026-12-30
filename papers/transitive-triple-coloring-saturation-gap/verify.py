"""Standard-library-only exact verifier. Does not import or call any solver.
Run with ordinary python (assertions must remain enabled).
"""
from itertools import combinations
from pathlib import Path
import json
D=Path(__file__).resolve().parent
N=19
def require(x,msg='certificate invalid'):
    if not x: raise ValueError(msg)

def check():
    raw=json.loads((D/'counterexample-19-5-5.json').read_text())
    colors={}
    triples=list(combinations(range(N),3))
    for t,b in raw:
        require(type(b) is bool and len(t)==3 and tuple(t) not in colors)
        colors[tuple(t)]=b
    require(set(colors)==set(triples),'not a complete coloring')
    for a,b,c,d in combinations(range(N),4):
        v=colors[a,b,c]
        if v==colors[b,c,d]:
            require(v==colors[a,b,d]==colors[a,c,d],'transitivity')
    for a,b,c,d,e in combinations(range(N),5):
        require(not (colors[a,b,c]==colors[b,c,d]==colors[c,d,e]),'monochromatic path')
    certificates=json.loads((D/'unsat-certificates-19-5-5.json').read_text())
    require(len(certificates)==N+1)
    totals=[0,0,0]
    for gap,P in enumerate(certificates):
        # Represent the new vertex by gap, and old vertices retain their order.
        vertices=tuple(range(N+1))
        new_triples=[t for t in combinations(vertices,3) if gap in t]
        nums={t:j+1 for j,t in enumerate(new_triples)}
        rev=lambda t:tuple(v-(v>gap) for v in t)
        clauses=set()
        # A forbidden partial assignment is a tuple of pairs (triple,color).
        # If it agrees with the fixed old colors, negating this assignment on
        # the new variables gives a clause necessary for every extension.
        def forbid(pattern):
            C=[]
            for t,value in pattern:
                if gap not in t:
                    if colors[rev(t)]!=value:return
                else:
                    C.append(-nums[t] if value else nums[t])
            clauses.add(tuple(sorted(C)))
        for a,b,c,d in combinations(vertices,4):
            for value in (False,True):
                for mid in ((a,b,d),(a,c,d)):
                    forbid((((a,b,c),value),((b,c,d),value),(mid,not value)))
        for a,b,c,d,e in combinations(vertices,5):
            for value in (False,True):
                forbid((((a,b,c),value),((b,c,d),value),((c,d,e),value)))
        C=sorted(clauses,key=lambda c:(len(c),c))
        # Proof semantics: each unit is forced by an existing clause under
        # preceding assignments; each leaf falsifies an existing clause;
        # each split exhausts both values of a previously unset variable.
        def verify_node(node,A):
            A=A.copy()
            require(isinstance(node,dict) and isinstance(node.get('units'),list))
            for i,z in node['units']:
                require(type(i) is int and 0<=i<len(C))
                require(type(z) is int and 1<=abs(z)<=len(nums) and abs(z) not in A)
                clause=C[i]
                require(z in clause)
                require(all(abs(w) in A and A[abs(w)]!=(w>0) for w in clause if w!=z))
                A[abs(z)]=z>0
                totals[1]+=1
            if 'conflict' in node:
                require(set(node)=={'units','conflict'})
                i=node['conflict']
                require(type(i) is int and 0<=i<len(C))
                require(all(abs(w) in A and A[abs(w)]!=(w>0) for w in C[i]))
                totals[0]+=1
            else:
                require(set(node)=={'units','split','false','true'})
                z=node['split']
                require(type(z) is int and 1<=z<=len(nums) and z not in A)
                totals[2]+=1
                verify_node(node['false'],{**A,z:False})
                verify_node(node['true'],{**A,z:True})
        verify_node(P,{})
        print(f'gap {gap:2d}: {len(nums)} variables, {len(C)} clauses; certified impossible')
    print(f'PASS: {len(colors)} triples, 3876 quadruples, 11628 five-sets; {totals[0]} conflict leaves, {totals[1]} forced literals, {totals[2]} binary splits')
if __name__=='__main__':check()
