"""Finite shell lemma for the nine-disk piercing problem. Python 3, stdlib."""
from itertools import combinations as choose, permutations, product
from collections import defaultdict
from functools import lru_cache

def pairs(S): return choose(sorted(S),2)
def tri(a,b,c): return tuple(sorted((a,b,c)))
def bits(S): return sum(1<<i for i in S)
def indices(x):
    while x:
        b=x&-x; yield b.bit_length()-1; x-=b
def graph(F): return {e for f in F for e in pairs(f)}

@lru_cache(maxsize=None)
def iso(n,edges):
    E=set(edges); V=range(n)
    N=[{j for e in E if i in e for j in e if j!=i} for i in V]
    col=[len(x) for x in N]
    while True:
        sig=[(col[i],tuple(sorted(col[j] for j in N[i]))) for i in V]
        val={s:k for k,s in enumerate(sorted(set(sig)))}
        c=[val[s] for s in sig]
        if len(set(c))==len(set(col)): break
        col=c
    classes=[[i for i in V if c[i]==t] for t in sorted(set(c))]
    order=list(pairs(V))
    def code(L):
        p=sum((list(x) for x in L),[])
        return bits(k for k,(i,j) in enumerate(order) if p[j] in N[p[i]])
    return min(map(code,product(*(permutations(a) for a in classes))))

def triangulations():
    # Inverse of contracting an edge in exactly two faces and no other 3-cycle.
    F0=frozenset(choose(range(4),3)); cur={iso(4,tuple(sorted(graph(F0)))):F0}
    out=[len(cur)]
    for n in range(4,9):
        nxt={}
        for F in cur.values():
            for v in range(n):
                star=[f for f in F if v in f]; outside=F.difference(star)
                link=defaultdict(list)
                for f in star:
                    i,j=sorted(set(f)-{v});link[i].append(j);link[j].append(i)
                assert all(len(s)==2 for s in link.values())
                cyclic=[min(link)]
                while len(cyclic)<len(link):
                    cyclic.append(next(j for j in link[cyclic[-1]] if j not in cyclic))
                assert cyclic[0] in link[cyclic[-1]]
                m=len(cyclic)
                for i,j in pairs(range(m)):
                    # Split v into v and n. New n receives one consecutive arc.
                    # The other choice gives the same graph with these two renamed.
                    new=set(outside)
                    for k in range(m):
                        u,w=cyclic[k],cyclic[(k+1)%m]
                        new.add(tri(n if i<=k<j else v,u,w))
                    new.update((tri(v,n,cyclic[i]),tri(v,n,cyclic[j])))
                    new=frozenset(new)
                    key=iso(n+1,tuple(sorted(graph(new))))
                    nxt.setdefault(key,new)
        cur=nxt;out.append(len(cur))
    return out, sorted(cur)

def search(T, no_three=True):
    # Mark (base pair, total triple) in 9-bit vertex masks.
    V=range(9); P=list(pairs(V)); edges={e for i,e in enumerate(P) if T>>i&1}
    A=[(bits(e),bits((*e,k))) for e in P for k in V if k not in e
       and all(tuple(sorted((k,i))) in edges for i in e)]
    ids=range(len(A))
    D={bits(i for i in ids if A[i][0]==bits(e)) for e in P if e not in edges}
    for S in choose(V,6):
        for L in choose(S,3):
            if S[0] not in L: continue # unordered split
            s,l=bits(S),bits(L)
            D.add(bits(i for i,(p,t) in enumerate(A)
                  if not t&~s and (p&l).bit_count()==1))
    # Positive demands above. Incompatible pairs cannot both be marked.
    clash=[bits(j for j,(q,u) in enumerate(A) if i!=j and
           (p&u==p or q&t==q)) for i,(p,t) in enumerate(A)]
    # g(t) is a mask of marks with the indicated total vertex set.
    total=defaultdict(int)
    for i,(_,t) in enumerate(A): total[t]|=1<<i
    D=sorted(D,key=lambda x:(x.bit_count(),x))
    nodes=0
    def dfs(unused,chosen,demand):
        nonlocal nodes
        nodes+=1
        if not demand: return tuple(chosen)
        best=min((unused&r for r in demand),key=int.bit_count)
        for i in indices(best):
            b=1<<i;unused&=~b
            w=unused&~clash[i]; t=A[i][1]
            if no_three:
                for j in chosen:
                    u=A[j][1]
                    if not(t&u): w&=~total[511^t^u]
            ans=dfs(w,chosen+[i],[r for r in demand if not r&b])
            if ans is not None: return ans
        return None
    sol=dfs((1<<len(A))-1,[],D)
    return nodes,tuple(A[i] for i in sol) if sol is not None else None

if __name__=='__main__':
    count,graphs=triangulations()
    print('triangulations on 4,...,9 vertices:',count)
    assert count==[1,1,2,5,14,50]
    calls=[];positive=[]
    for T in graphs:
        nodes,cert=search(T);assert cert is None, (T,cert);calls.append(nodes)
        if search(T,False)[1] is not None:positive.append(T)
    print('all 50 templates exhausted; search nodes by template:')
    print(calls); print('total',sum(calls),'; largest',max(calls))
    print('templates admitting an unconstrained marking (positive controls):',positive)
