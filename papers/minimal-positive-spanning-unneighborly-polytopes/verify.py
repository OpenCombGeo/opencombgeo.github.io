from fractions import Fraction as Q
from math import comb
from functools import lru_cache
D=10**9
def lp_survivors(r):
    M=(2*(r+2)+2)//3
    F=max(6*r,M+(r+2-M)*comb(M,2))
    H=r+1+(r+2)**2//4
    @lru_cache(None)
    def table(m):
        def phi(j,k):
            th=Q(m*(m-1),(m+k)*(m+k-1)*(m+k-2))
            return int(D*(Q(k,m-2)*(Q(2,m+k)-(2-j)*th)+(2*th if j==0 else 0)))
        opt=[(j,k,phi(j,k)) for j in (0,1) for k in range(r+2-j)]
        a=[[0]*(H+1) for _ in range(m-1)]
        for p in range(m-1):
            for x in range(1,H+1):a[p][x]=10**18
        for i in range(m-2):
            a=[[min(a[p-j][max(0,x-k)]+v for j,k,v in opt if j<=p)
                for x in range(H+1)] for p in range(m-1)]
        return [[(D+b)//comb(m,2) for b in row] for row in a]
    def possible(N,L,t):
        data=[]
        for m in range(max(t+1,3),min(r+2,N)+1):
            x=N-m
            p=min(m-2,L-1-x)
            if p>=0:data.append((table(m)[p][x],r+2-m))
        if not any(w*L<=D for w,z in data):return False
        for u in (0,1,2,3,4,6,8):
            bonuses=[max(24-3*u,32-4*u),max(0,24-6*u),max(0,16-8*u)]+[0]*r
            B=24*(F+1-N)-6*u*(r-3)
            pts=[(w,24*z+bonuses[z]) for w,z in data]
            ok=False
            for w,v in pts:
                if L*w>D:continue
                if L*v>=B:ok=True;break
                if any(L*y>D and (L*y-D)*v+(D-L*w)*b>=B*(y-w) for y,b in pts):
                    ok=True;break
            if not ok:return False
        return True
    out=[]
    for N in range(r,H+1):
        for L in range(max(6,N-r-1),min(comb(N,2),comb(r+2,2))+1):
            if possible(N,L,1):
                if r==7 and N>=14:assert not possible(N,L,7)
                out.append((N,L))
    return out

def block_bound(r):
    m = (2 * (r + 2) + 2) // 3
    return m + (r + 2 - m) * comb(m, 2)


def nonnegative_polynomial(values):
    """Newton coefficients; binom(t,k) >= 0 for integer t >= 0."""
    while values:
        assert values[0] >= 0
        values = [b-a for a,b in zip(values, values[1:])]


def large_rank_checks():
    # r = r0+3*t, t is a nonnegative integer. The expression is
    # a polynomial of degree at most six; seven samples suffice.
    for r0 in (16, 17, 18):
        for z in range(4):
            for upper in (False, True):
                values = []
                for t in range(7):
                    r = r0+3*t
                    m = r+2-z
                    N = r+1+Q((r+2)**2,4) if upper else m
                    B = 1 if z<3 else Q(1,2)
                    d = (m-2)*(2*r+2)
                    values.append((block_bound(r)-N)*(d+N-m)
                                  -d*(z+B)*comb(m,2))
                nonnegative_polynomial(values)
    # First differences of F increase, by evaluating at the
    # previous rank's optimizer. The explicit estimate is
    # F(r)-F(r-1)>=1+4*r for r>=16.
    for r0 in (16,17,18):
        nonnegative_polynomial([block_bound(r0+3*t)-block_bound(r0+3*t-1)
                                -1-4*(r0+3*t) for t in range(4)])
        nonnegative_polynomial([block_bound(r0+3*t)-8*(r0+3*t) for t in range(4)])


def finite_prerequisites():
    for r in range(4,16):
        F=max(6*r,block_bound(r))
        for l,c in ((3,3),(4,2),(5,2)):
            assert l*r+c*(r-3)<=F
        for s in (2,3):
            assert block_bound(r-1)+1+s*r+(4-s)*(r-3)-F <= (9 if s==2 else 12)
    # Check scalar bounds for all group sizes that arise in the
    # finite-rank ledger. q,h are integer; q<=r, h<=a<=r-3.
    for r in range(4,16):
        for u in (0,1,2,3,4,6,8):
            bonuses=[max(24-3*u,32-4*u),max(0,24-6*u),max(0,16-8*u)]+[0]*r
            val=[24*z+bonuses[z] for z in range(r+1)]
            assert val==sorted(val)
            for h in range(1,r-2):
                for g in (2,3,4):
                    if g==2 and h!=1:continue # other g=2 groups paid
                    if g==3 and h<2:continue
                    if g==4 and h<5:continue
                    for q in range(max(h,g-1),r+1):
                        credit=24 if (g,h,q)==(3,5,5) else 0
                        assert 24*(q+h)-6*u*h-credit<=g*val[q-g+1]
    # The remaining rank-nine graph has 8 missing edges.
    for delta in range(4,8):
        assert comb(delta,2)+2*(8-delta)+comb(8-delta,2)<=23
    for g,hs in ((2,[1]),(3,range(2,7)),(4,range(5,7))):
        for h in hs:
            for q in range(max(h,g-1),10):
                assert 2*(q+h-g*max(2,q-g+1))<=h
    assert 9+28*2+23+3 < block_bound(9)


def main():
    import pathlib
    import subprocess
    import tempfile
    source = pathlib.Path(__file__).resolve().parent
    large_rank_checks()
    finite_prerequisites()
    print("Scalar inequalities: PASS",flush=True)
    by_rank = {r:lp_survivors(r) for r in range(4,16)}
    assert {r:len(cases) for r,cases in by_rank.items() if cases}=={6:65,7:54,9:1}
    cases={(r,N,L) for r, pairs in by_rank.items() for N,L in pairs}
    dense={(r,N,L) for r,N,L in cases if r in (6,7) and N<=13}
    sparse={(r,N,L) for r,N,L in cases if r in (6,7) and N>=14}
    analytical={(9,9,28)}
    assert cases==dense|sparse|analytical
    assert len(cases)==len(dense)+len(sparse)+len(analytical)
    assert all(6<=N<=13 and 1<=L<=24 for r,N,L in dense)
    for r,N,L in sparse:
        assert 14<=N<=23
        assert max(11 if r==6 else 14,N-3)<=L<=(17 if r==6 else 20)
        if r==6:assert N+2*(r-3)<max(6*r,block_bound(r))
    print("LP survivors:",{r:len(cases) for r,cases in by_rank.items()},flush=True)
    print("Covered by dense, sparse, analytical:",len(dense),len(sparse),len(analytical),flush=True)
    with tempfile.TemporaryDirectory(prefix="spanning-check-") as tmp:
        binaries={}
        for name in ("rare","dense","sparse"):
            path=pathlib.Path(tmp)/name
            subprocess.run(["g++","-std=c++17","-O3",str(source/(name+".cpp")),"-o",str(path)],check=True)
            binaries[name]=str(path)
        subprocess.run([binaries["rare"]],check=True)
        for arguments in sorted(dense):
            subprocess.run([binaries["dense"],*map(str,arguments)],check=True)
        for r in (6,7):
            for t in range(1,7):
                subprocess.run([binaries["sparse"],str(r),str(t)],check=True)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
