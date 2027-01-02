"""Exact rational support check; no numerical tolerance."""
from fractions import Fraction as F
ci,cj,ck=F(3,20),F(1,4),F(49,250)
c=(ci,cj,ck);S=sum(c);t=1-S;w=tuple(t+x for x in c)
assert S==F(149,250) and t==F(101,250)
for i in range(3):
    j,k=[x for x in range(3) if x!=i]
    assert c[i]*t>c[j]*c[k]
Delta=ck*t-ci*cj;rho=Delta/(ck*w[0]*w[1])
P=lambda x:x[0]/w[0]+x[1]/w[1]+rho*x[2]
p=(ci+t*(ci-ck)/(ci+cj),cj+t*(cj-ck)/(ci+cj),ck*(1+2*t/(ci+cj)))
q=(ci/(ci+ck),cj/(cj+ck),(ck**2-ci*cj)/((ci+ck)*(cj+ck)))
assert P(p)==1 and P(q)>1
A=[tuple(F(0) if j==i else c[j]/(S-c[i]) for j in range(3)) for i in range(3)]
B=[tuple(w[i] if j==i else c[j] for j in range(3)) for i in range(3)]
anchors=A+B+[p,q]
for i,x in enumerate(anchors):
    assert sum(x)==1
    residuals=[*x,*(w[j]-x[j] for j in range(3)),P(x)-1,P(q)-P(x)]
    assert all(r>=0 for r in residuals)
    assert [j for j,r in enumerate(residuals) if r==0]==[i],(i,x,residuals)
print('RATIONAL EIGHT SUPPORTS PASS; c=',c,'p=',p,'q=',q,'H=',P(q))
