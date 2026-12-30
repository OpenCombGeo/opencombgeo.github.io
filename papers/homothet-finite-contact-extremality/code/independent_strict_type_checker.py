from itertools import combinations as choose, permutations as perm, product
from collections import Counter
N=10; V=set(range(N)); maxe=(0,0,1,2,4,5,7,9,10,12,14)
def edges_path(n):return [(x,x+1) for x in range(n-1)]
def edges_cycle(n):return edges_path(n)+[(n-1,0)]
def graph_family():
 p3=edges_path(3); q7=[(x,y) for x,y in choose(range(7),2) if (x^y).bit_count()==1]
 p4=edges_path(4); c4=edges_cycle(4); star=[(0,j) for j in (1,2,3)]; c5=edges_cycle(5); leaf=c4+[(0,4)]
 ladder=edges_path(3)+[(x+3,y+3) for x,y in edges_path(3)]+[(x,x+3) for x in range(3)]
 theta=c4+[(0,4),(4,5),(5,2)]
 cases=[(3,p3,q7,3)]+[(4,a,b,k) for a,k in [(c4,3),(p4,4),(star,4)] for b in (ladder,theta)]+[(5,a,b,4) for a,b in product((c5,leaf),repeat=2)]
 for m,a,b,k in cases:
  for L in choose(range(m),k):
   for R in perm(range(m,N),k):
    E=frozenset(frozenset(e) for e in a+[(x+m,y+m) for x,y in b]+list(zip(L,R)))
    assert len(E)==14
    yield E
partitions=[(frozenset((0,)+s),frozenset(V-set((0,)+s))) for m in range(2,7) for s in choose(range(1,N),m)] # side 0 sizes 3..7
assert len(partitions)==(120+210+252+210+120)//2 # 456

def possible(E,L,R):
 cross=[tuple(e) if next(iter(e)) in L else tuple(reversed(tuple(e))) for e in E if len(e&L)==1]
 # orient explicitly, deterministic irrespective of order of a frozenset
 assert all(x in L and y in R for x,y in cross)
 k=len(cross)
 if k<14-maxe[len(L)]-maxe[len(R)]:return False
 if len(set(x for x,y in cross))<k or len(set(y for x,y in cross))<k:return False
 # order as required by both separately; checking all adjacent pairs in order is equivalent
 for sigma in perm(cross):
  # At each endpoint, count existing edge neighbors among earlier and later matched anchors, independently per side.
  if all(sum(frozenset((sigma[i][s],sigma[j][s])) in E for j in range(i))<=1 and sum(frozenset((sigma[i][s],sigma[j][s])) in E for j in range(i+1,k))<=1 for i in range(k) for s in (0,1)):
   return True
 return False

def sign_distinguishes(C):return len({tuple(x in L for L,R in C) for x in V})==N

def consistent(E,C):
 for (L,R),(A,B) in choose(C,2):
  # The endpoint must be supported by the unchanged-sign wall. Incident
  # crossing edges certify this; absence of such an edge does not certify
  # non-support, but cannot independently witness distinctness.
  supportedL={v for e in E if len(e&L)==1 for v in e}
  supportedA={v for e in E if len(e&A)==1 for v in e}
  known_distinct=set(); need_equal=set()
  for e in E:
   x,y=tuple(e); sx=(x in L,x in A);sy=(y in L,y in A)
   h=sum(a!=b for a,b in zip(sx,sy))
   if h==1:
    known_supported=supportedA if sx[0]!=sy[0] else supportedL
    if x in known_supported:known_distinct.add(sx)
    if y in known_supported:known_distinct.add(sy)
   if h==2:need_equal.update((sx,sy))
  if known_distinct&need_equal:return False
 return True

def run():
 total=0; pair=0; subsets=0; hist=Counter();types=Counter()
 for E in graph_family():
  total+=1
  C=[(L,R) for L,R in partitions if possible(E,L,R)]
  if not sign_distinguishes(C):continue
  pair+=1
  for k in range(4,len(C)+1):
   for selected in choose(C,k):
    if not sign_distinguishes(selected) or not consistent(E,selected):continue
    subsets+=1
    cuts=sum(1 for L,R in selected if min(len(L),len(R))==3)
    assert cuts>0
    for L,R in selected:
     if min(len(L),len(R))!=3:continue
     smaller,bigger=(L,R) if len(L)==3 else (R,L)
     es=[e for e in E if e<=smaller]; eb=[e for e in E if e<=bigger]
     assert len(es)==2 and len(eb)==9
     center=next(v for v in smaller if sum(v in e for e in es)==2)
     cross=[e for e in E if len(e&smaller)==1];assert len(cross)==3
     matching={next(iter(e&smaller)):next(iter(e&bigger)) for e in cross}
     assert len(matching)==3 and len(set(matching.values()))==3
     mid=matching[center];ends=[matching[v] for v in smaller if v!=center]
     deg=lambda v:sum(v in e for e in eb)
     typ=(deg(mid),tuple(sorted(deg(v) for v in ends)))
     assert typ in ((2,(3,3)),(3,(2,2)))
     assert all(frozenset((mid,v)) in E for v in ends) and frozenset(ends) not in E
     types[typ]+=1
    hist[(len(C),len(selected),cuts)]+=1
 print('independent total, pair-separable, valid subsets:',total,pair,subsets)
 print('independent histogram:',sorted(hist.items()))
 print('independent type count:',sorted(types.items()))
 assert (total,pair,subsets)==(5010,166,40) and types=={(2,(3,3)):20,(3,(2,2)):30} and hist=={(4,4,1):30,(4,4,2):10}
if __name__=='__main__':run()
