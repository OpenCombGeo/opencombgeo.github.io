"""Exact finite diagnostic for the gap-cover and subsequence characterizations.
No third-party packages, no randomness, no mathematical proof depends on this test.
"""
from functools import lru_cache
from itertools import combinations, product

def words_rgs(n, r, prefix=(), used=0):
    if n==0:
        yield prefix
        return
    for a in range(min(r,used+1)):
        yield from words_rgs(n-1,r,prefix+(a,),max(used,a+1))

@lru_cache(None)
def patterns(c):
    r=len(c); out=set()
    def recurse(prefix, remain):
        for b in range(r):
            if b!=prefix[-1]:
                out.add(prefix+(b,))
                if remain[b]:
                    new=list(remain);new[b]-=1
                    recurse(prefix+(b,),tuple(new))
    for a in range(r):recurse((a,),c)
    return sorted(out, key=lambda x:(-len(x),x))

def good_word(w,c):
    for q in patterns(c):
        p=0
        for a in w:
            if a==q[p]:
                p+=1
                if p==len(q):break
        if p!=len(q):return False
    return True

def good_gaps(w,c):
    n=len(w);full=(1<<n)-1
    all_masks={0}
    for i,budget in enumerate(c):
        pos=[j for j,a in enumerate(w) if a==i]
        if not pos:return False
        def mask(a,b):
            return ((1<<b)-1)^((1<<a)-1)
        tails=mask(0,pos[0])|mask(pos[-1]+1,n)
        inner=[mask(a+1,b) for a,b in zip(pos,pos[1:]) if b>a+1]
        local={tails}
        for k in range(1,min(budget,len(inner))+1):
            for choice in combinations(inner,k):
                x=tails
                for m in choice:x|=m
                local.add(x)
        all_masks={a|b for a in all_masks for b in local}
        if full in all_masks:return False
    return full not in all_masks

def test_case(r,c,nmax,canonical):
    count=0; first=None; witness=None
    for n in range(nmax+1):
        words=words_rgs(n,r) if canonical else product(range(r),repeat=n)
        for w in words:
            g=good_gaps(w,c); q=good_word(w,c)
            assert g==q,(r,c,w,g,q)
            count+=1
            if g and first is None:first=n;witness=w
    print(r,c,nmax,canonical,count,first,witness)
    return count,first

total=0
for r,k,nmax,expected in [(2,0,8,3),(2,1,9,5),(2,2,10,7),(3,0,8,5),
                           (3,1,11,11),(4,0,8,7),(4,1,9,None)]:
    count,first=test_case(r,(k,)*r,nmax,True)
    assert first==expected
    total+=count
for c in [(0,1,2),(0,0,2),(0,2,2),(1,1,2)]:
    count,_=test_case(3,c,7,False)
    total+=count
assert total==79445,total
print('PASS: independent literal subsequence and interior-gap tests agree on',total,'words')
