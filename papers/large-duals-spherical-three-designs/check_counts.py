"""Exact checks for the finite arithmetic tables and optional minimal covers.

Run with Python 3.10+ and no third-party packages.
The paper's argument is analytic; numerical tests are not a proof.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb

def C(n,k):
    return comb(n,k) if 0<=k<=n else 0

def B(p,s):
    return Fraction(sum(C(p,(p+u-s)//2) for u in (-1,1)
                        if (p+u-s)%2==0),2**p)

pair_expected={
    (3,3):['9/16','9/16','5/8'],
    (3,5):['15/32','15/32','1/2'],
    (3,7):['105/256','105/256','55/128'],
    (5,5):['25/64','25/64','13/32','7/16','1/2'],
    (5,7):['175/512','175/512','45/128','95/256','13/32'],
    (7,7):['1225/4096','1225/4096','625/2048','325/1024',
           '173/512','95/256','55/128'],
}
for k,l in combinations_with_replacement((3,5,7),2):
    vals=[sum(Fraction(comb(t,i),2**t)*B(k-t,2*i-t)*B(l-t,2*i-t)
              for i in range(t+1)) for t in range(k)]
    assert vals==list(map(Fraction,pair_expected[k,l]))
    print('Pair',k,l,', '.join(map(str,vals)))

single_expected={
    3:{1:[6],3:[6,4]},
    5:{1:[20],3:[18,14],5:[20,12,12]},
    7:{1:[70],3:[60,50],5:[60,44,42],7:[70,40,40,36]}
}
for d in (3,5,7):
    for k in range(1,d+1,2):
        vals=[]
        for q in range(k//2+1):
            p,z=k-q,d-k
            vals.append(sum(comb(p,u)*comb(q,v)*comb(z,w)
               for u,v,w in product(range(p+1),range(q+1),range(z+1))
               if abs(2*(u+v+w)-d)==1 and abs(2*(u-v)-(p-q))==1))
        assert vals==single_expected[d][k]
        print('Single',d,k,vals)

# A separate finite cross-check, not needed by the proof:
# verify every inclusion-minimal cover with odd supports for d<=7.
def union(S):
    y=0
    for s in S:y|=s
    return y
cover_expected={
    3:(1,{6:1},(3,)),
    4:(6,{10:6},(3,3)),
    5:(26,{18:25,20:1},(5,)),
    6:(400,{34:15,36:10},(3,3)),
    7:(6252,{66:21,70:1},(7,))
}
from collections import Counter
for d in range(3,8):
    full=(1<<d)-1
    supp=[sum(1<<i for i in I) for k in range(3,d+1,2)
          for I in combinations(range(d),k)]
    masks={}
    for s in supp:
        I=[i for i in range(d) if (s>>i)&1]
        masks[s]=[]
        # Orient every row to take +1 at a common good sign pattern,
        # and flip all coordinates of that pattern to +1.
        for neg in combinations(I,(len(I)-1)//2):
            c=[-1 if i in neg else 1 for i in I]
            masks[s].append(sum(1<<z for z in range(1<<d)
                if abs(sum(ci*(1-2*((z>>i)&1)) for ci,i in zip(c,I)))==1))
    covers=[0]; high=Counter(); types=Counter()
    def maximum(S):
        best=[0]
        def eval_masks(j,bits):
            if bits.bit_count()<=best[0]:return
            if j==len(S):
                best[0]=bits.bit_count();return
            for v in masks[S[j]]:eval_masks(j+1,bits&v)
        eval_masks(0,(1<<(1<<d))-1)
        return best[0]
    def search(S,j,covered):
        if covered==full:
            covers[0]+=1
            q=maximum(S)
            if q>1<<(d-1):
                high[q]+=1
                types[q,tuple(sorted(s.bit_count() for s in S))]+=1
            return
        for i in range(j,len(supp)):
            s=supp[i]
            if not (s&~covered):continue
            R=S+[s]
            if not all(t & ~union(R[:j]+R[j+1:]) for j,t in enumerate(R)):continue
            search(R,i+1,covered|s)
    search([],0,0)
    top=max(high); top_shapes=sorted(T for(q,T)in types if q==top)
    count,hist,shape=cover_expected[d]
    assert (covers[0],dict(high),top_shapes)==(count,hist,[shape])
    print('Minimal covers',d,covers[0],sorted(high.items()),top_shapes)
print('All exact arithmetic and independent minimal-cover checks passed.')
