from itertools import combinations, permutations
from collections import Counter
N=10
F= (0,0,1,2,4,5,7,9,10,12,14)
full=(1<<N)-1
P3=[(0,1),(1,2)]
C4=[(0,1),(1,2),(2,3),(3,0)]
P4=[(0,1),(1,2),(2,3)]
S4=[(0,1),(0,2),(0,3)]
C5=[(0,1),(1,2),(2,3),(3,4),(4,0)]
C4leaf=C4+[(0,4)]
L6=[(i,i+1) for i in [0,1,3,4]]+[(i,i+3) for i in range(3)]
T6=C4+[(0,4),(4,5),(5,2)]
Q7=[(i,j) for i,j in combinations(range(7),2) if (i^j).bit_count()==1]

def graph(a,ea,b,eb,c,aa,bb):
 return list(ea)+[(a+i,a+j) for i,j in eb]+[(i,a+j) for i,j in zip(aa,bb)]
def generate():
 for bname,eb in [('Q7',Q7)]:
  for bb in permutations(range(7),3): yield '3+7',graph(3,P3,7,eb,3,range(3),bb)
 for aname,ea,c in [('C4',C4,3),('P4',P4,4),('S4',S4,4)]:
  for bname,eb in [('L6',L6),('T6',T6)]:
   for aa in combinations(range(4),c):
    for bb in permutations(range(6),c): yield '4+6:'+aname+bname,graph(4,ea,6,eb,c,aa,bb)
 for aname,ea in [('C5',C5),('C4leaf',C4leaf)]:
  for bname,eb in [('C5',C5),('C4leaf',C4leaf)]:
   for aa in combinations(range(5),4):
    for bb in permutations(range(5),4): yield '5+5:'+aname+bname,graph(5,ea,5,eb,4,aa,bb)

def compatible_cuts(E):
 nbr=[0]*N
 for i,j in E: nbr[i]|=1<<j;nbr[j]|=1<<i
 cuts=[]
 for mask in range(1,full,2): # anchor vertex 0 on one side
  a=mask.bit_count();b=N-a
  if min(a,b)<3:continue
  # first necessary edge matching, endpoints
  matched=[];other=full^mask
  m=mask
  while m:
   bot=m&-m;m-=bot;i=bot.bit_length()-1
   cross=nbr[i]&other
   if cross.bit_count()>1:break
   if cross:matched.append((i,cross.bit_length()-1))
  else:
   if len({j for i,j in matched})!=len(matched):continue
   if len(matched)<14-F[a]-F[b]:continue
   # Necessary shared order: in each side separately, each matched member
   # has at most one preceding and one following neighbor among matched anchors.
   # Union of two sides is NOT required to be a path.
   k=len(matched);sidenbr=[]
   for side in (0,1):
    nn=[set() for _ in matched]
    for c,d in combinations(range(k),2):
     if (nbr[matched[c][side]]>>matched[d][side])&1:
      nn[c].add(d);nn[d].add(c)
    sidenbr.append(nn)
   valid=False
   if all(len(ns)<=2 for nn in sidenbr for ns in nn):
    for order in permutations(range(k)):
     pos={v:i for i,v in enumerate(order)}
     if all(sum(pos[y]<pos[x] for y in ns)<=1 and sum(pos[y]>pos[x] for y in ns)<=1 for nn in sidenbr for x,ns in enumerate(nn)):
      valid=True;break
   if valid:cuts.append(mask)
 return cuts,nbr

def main():
 cnt=Counter();s=Counter();edge_surv=Counter(); reps={}
 for typ,E in generate():
  cnt[typ]+=1
  cuts,nbr=compatible_cuts(E)
  if any(not any(bool((m>>i)&1)!=bool((m>>j)&1) for m in cuts) for i,j in E):continue
  edge_surv[typ]+=1
  signs=[tuple(bool((m>>i)&1) for m in cuts) for i in range(N)]
  if len(set(signs))!=N:continue
  s[typ]+=1;reps.setdefault(typ,(E,cuts))
 print('CANDIDATES',sum(cnt.values()),cnt)
 print('EDGE-SEPARABLE',sum(edge_surv.values()),edge_surv)
 print('PAIR-SEPARABLE',sum(s.values()),s)
 for k,(E,C) in reps.items(): print(k,E,C)
if __name__=='__main__':main()
