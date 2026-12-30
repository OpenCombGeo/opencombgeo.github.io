from itertools import combinations
def isprime(p): return p>=2 and all(p%d for d in range(2,int(p**.5)+1))
def leg(p,a):return 0 if a%p==0 else (1 if pow(a%p,(p-1)//2,p)==1 else -1)
for p in (13,19):
    Q=[sum(1<<j for j in range(p) if leg(p,i-j)==1) for i in range(p)]
    N=[sum(1<<j for j in range(p) if leg(p,i-j)==-1) for i in range(p)]
    total=0;ok=0
    for m in range(2,p//2+1,3):
        for A in combinations(range(p),m):
            mask=sum(1<<j for j in A);total+=1
            if all(((mask&q).bit_count()-(mask&n).bit_count())%3 for q,n in zip(Q,N)):ok+=1
    print('independent entire smaller half, no affine normalization',p,total,ok);assert ok==0
count=0
for p in range(7,1500,6):
    if not isprime(p) or ((p-1)//6)%3==0 or pow(2,(p-1)//3,p)!=1:continue
    s=(p-1)//6
    g=next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)})==p-1)
    A={0}|{pow(g,6*k,p) for k in range(s)}
    if s%3==2:A|={pow(g,6*k+2,p) for k in range(s)}
    assert (2*len(A)-p)%3==0
    assert all(sum(leg(p,i-j) for j in A)%3 for i in range(p))
    count+=1
print('independent analytic family sanity',count,'primes under 1500')
