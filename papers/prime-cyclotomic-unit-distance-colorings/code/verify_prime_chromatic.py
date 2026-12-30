"""Standard-library exact checks of ordinary chromatic classifications."""
from itertools import combinations
from math import comb

def legendre(p,a):
    a%=p
    return 0 if not a else (1 if pow(a,(p-1)//2,p)==1 else -1)

def check3(p,mask):
    f=[-1 if mask>>j&1 else 1 for j in range(p)]
    return (sum(f)%3==0 and
            all(sum(legendre(p,i-j)*f[j] for j in range(p))%3 for i in range(p)))

def exclude3(p):
    # Every negative set can be complemented to size <= p/2 and affine-
    # normalized to contain 0,1. The sum condition gives m=2 mod 3.
    count=0
    q=[sum(1<<j for j in range(p) if legendre(p,i-j)==1) for i in range(p)]
    n=[sum(1<<j for j in range(p) if legendre(p,i-j)==-1) for i in range(p)]
    for m in range(2,p//2+1,3):
        for rest in combinations(range(2,p),m-2):
            mask=3+sum(1<<a for a in rest)
            count+=1
            assert any(((mask&qi).bit_count()-(mask&ni).bit_count())%3==0 for qi,ni in zip(q,n))
    assert count==sum(comb(p-2,m-2) for m in range(2,p//2+1,3))
    return count

def mul(a,b):
    # F4 = F2[w]/(w^2+w+1), symbols 0,1,w,w+1 as bits.
    out=0
    if b&1:out^=a
    if b&2:
        c=a<<1
        if c&4:c^=7
        out^=c
    return out

def xor_sum(xs):
    a=0
    for b in xs:a^=b
    return a

def check4(p,word):
    f=list(map(int,word));assert len(f)==p and all(f)
    z=next(i for i in range(2,p) if pow(i,3,p)==1)
    c={1:1,z:2,z*z%p:3}
    a=[0]+[c[pow(i,(p-1)//3,p)] for i in range(1,p)]
    def conv(v):
        return [xor_sum(mul(a[(i-j)%p],v[j]) for j in range(p)) for i in range(p)]
    g=conv(f);h=conv(g);k=conv(h)
    assert xor_sum(f)==0 and all(g) and all(h)
    scalar=next(i for i in range(1,4) if mul(i,f[0])==k[0])
    assert k==[mul(scalar,i) for i in f]
    return z,''.join(map(str,g)),''.join(map(str,h)),scalar

if __name__=='__main__':
    for p,w in [(13,'1222311113333'),(19,'1133121111111131221')]:
        print('exact no3 normalized masks',p,exclude3(p))
        print('exact F4 all-height witness',p,w,check4(p,w))
    for p,mask in [(31,0x150737),(37,0x13df883),(43,0xd3d0467)]:
        assert check3(p,mask)
        print('exact F3 all-height witness',p,hex(mask),'negative positions',[j for j in range(p) if mask>>j&1])
