"""Necessary label-pair constraints on the specified annular patterns."""
from itertools import combinations,product
def match(L):
 if len(L)==0:yield [];return
 a=L[0]
 for i,b in enumerate(L[1:]):
  if (b-a)%6 in [2,3,4]:
   for rest in match(L[1:i+1]+L[i+2:]):yield [(a,b)]+rest
def test(pattern,inner):
 n=len(pattern)
 inner=set(inner)
 if 'IIWII' in pattern+pattern:return
 if any(pattern[i]==pattern[i-1]=='I' and ((i in inner)!=((i-1)%n in inner))for i in range(n)):return
 # each pos center 0, left 1, right 2
 H=[3*i+j for i in sorted(inner) for j in ([1,2] if pattern[i]=='W' else [2,1])]
 for M in match(list(range(6))):
  x=list(range(3*n))
  def join(a,b):
   u,v=x[a],x[b]
   for j,w in enumerate(x):
    if w==v:x[j]=u
  for i in range(n):
   j=(i+1)%n
   if (i in inner)==(j in inner):
    join(3*i,3*j+1);join(3*i+2,3*j)
   else:join(3*i,3*j);join(3*i+2,3*j+1)
  for a,b in M:join(H[a],H[b])
  E=[(x[3*i],x[3*i+2])for i in range(n)]+[(x[3*i+1],x[3*i+2])for i in range(n)if pattern[i]=='I']
  P=[(x[H[a]],x[H[c]])for (a,b),(c,d) in combinations(M,2) if a<c<b<d]
  if len(set(map(frozenset,E+P)))<len(E+P)or any(a==b for a,b in E+P):continue


  yield M,[(x[3*i],x[3*i+1],x[3*i+2])for i in range(n)],P


def rings(n,i):
 seen=set()
 for Id in combinations(range(n),i):
  X=''.join('I' if j in Id else 'W' for j in range(n))
  if 'III' in X+X:continue
  if X!=min(Y[j:]+Y[:j] for Y in [X,X[::-1]] for j in range(n)):continue
  yield X

for n,z in [(11,7),(10,6),(9,6),(8,5),(7,4),(6,4),(6,3),(8,4),(9,5)]:
 for X in rings(n,z):
  survivors=[(inner,row)for inner in combinations(range(n),3) for row in test(X,inner)]
  assert not survivors
