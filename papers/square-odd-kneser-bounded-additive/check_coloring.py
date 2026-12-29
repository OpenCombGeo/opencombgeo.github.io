"""Optional direct finite check of the construction (not a proof of the theorem)."""
from itertools import combinations

def check(k):
    m=k+1; N=2*m; M=N if m%2==0 else N+2
    if m%2==0:
        L=list(range(M))
        def add(a,b): return (a+b)%M
        def neg(a): return (-a)%M
    else:
        h=M//(M&-M)
        def add(a,b): return ((a//h)^(b//h))*h+(a%h+b%h)%h
        def neg(a): return (a//h)*h+(-a%h)
        L=[a for a in range(M) if a not in (0,1)]
    assert len(L)==N
    S=0
    for a in L: S=add(S,a)
    full=(1<<N)-1; vertices=[]; sums={}
    for inds in combinations(range(N),m):
        x=sum(1<<j for j in inds); s=0
        for j in inds: s=add(s,L[j])
        vertices.append(x); sums[x]=s
    idx={a:i for i,a in enumerate(L)}; col={}; seen=set(); exceptional=[]
    for x in vertices:
        if x in seen: continue
        s=sums[x]; t=add(S,neg(s)); p=min(s,t)
        if s==t:
            col[x]=(p,0);seen.add(x);continue
        delta=add(t,neg(s)); queue=[x];comp={x};seen.add(x)
        for y in queue:
            step=delta if sums[y]==s else neg(delta)
            for i,a in enumerate(L):
                j=idx.get(add(a,step))
                if j is not None and (y>>i)&1 and not (y>>j)&1:
                    z=y^(1<<i)^(1<<j)
                    if z not in comp: comp.add(z);seen.add(z);queue.append(z)
        if x^full in comp:
            assert m%2 and M&(M-1)==0
            exceptional.append(p)
            pairs=[(i,idx[a^1]) for i,a in enumerate(L) if a%2==0]
            assert len(pairs)==m
            for y in queue:
                assert all(((y>>i)&1)+((y>>j)&1)==1 for i,j in pairs)
                q=[(y>>i)&1 for i,j in pairs];b=[v^q[-1] for v in q[:-1]]
                col[y]=(p,2*b[0]+sum(b)%2)
        else:
            for y in queue:
                b=int(sums[y]!=s);col[y]=(p,b);col[y^full]=(p,b);seen.add(y^full)
    assert len(set(exceptional))<=1
    assert all(col[x]==col[x^full] for x in vertices)
    checks=0
    for x in vertices:
        present=x; absent=full^x
        while present:
            b=present&-present;present-=b
            rest=absent
            while rest:
                d=rest&-rest;rest-=d
                y=x^b^d
                if x<y: assert col[x]!=col[y];checks+=1
    return k,N,M,len(vertices),len(set(col.values())),checks,len(exceptional)

if __name__=='__main__':
    print('k N group_size vertices colors unordered_edges exceptional_components')
    for k in range(1,10):print(*check(k),flush=True)
