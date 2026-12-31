"""Standard-library-only exact verification for six coordinates."""
import json,itertools,pathlib
D=json.loads(pathlib.Path(__file__).with_name('corners-six.json').read_text())
bits=(1,2,4,8,16,32); masks=set(range(64)); edges={x for x in masks if x.bit_count()==2}; base={0,*bits}
sub=[{y for y in masks if y&x==y} for x in masks]
sup=[{y for y in masks if y&x==x} for x in masks]
ps=list(itertools.permutations(bits)); groups={}
def weight(L,S,B,p):
 T=S;q=0
 for j in p:
  if S&j:
   if T not in L or B&j:q+=1
   T^=j
  elif T not in L or ((T&B)|j) not in L:return 0
 return 1<<(6-q)
def covers(a,b,rows):
 # Demand coverage of every hereditary H between a and b.
 if any(L<=a and b<=U for L,U in rows):return True
 x=next((x for L,U in rows for x in L-a if x in b),None)
 if x==None:return False
 return covers(a|sub[x],b,rows) and covers(a,b-sup[x],rows)
exceptions=0
for L,U,V in D:
 L,U=set(L),set(U)
 assert base<=L<=U<=masks and L&edges==U&edges
 assert all(sub[x]<=A for A in (L,U) for x in A)
 G=frozenset(L&edges)
 groups.setdefault(G,[]).append((L,U))
 if V=='obs':
  exceptions+=1
  assert L==U and all(not i&j for i,j in itertools.combinations(edges-G,2))
  assert L=={x for x in masks if sub[x]&edges<=G}
  continue
 if V=='u':orders=dict.fromkeys(ps,1)
 else:orders={ps[int(k)]:v for k,v in V.items()}
 assert all(type(v)==int and v>0 for v in orders.values())
 for S in range(1,64):
  # For fixed S, enlarged B can only decrease each score.
  for B in sub[S]&U:
   if any(j&S and not j&B and (B|j) in U for j in bits):continue
   assert sum(v*(weight(L,S,B,p)-1) for p,v in orders.items())>0
graphs=set()
for G,rows in groups.items():
 assert covers(base|G,{x for x in masks if sub[x]&edges<=G},rows)
 for p in ps:
  graphs.add(frozenset(sum(p[k] for k,b in enumerate(bits) if e&b) for e in G))
assert len(graphs)==2**15 and exceptions==4
print('PASS',len(graphs),len(groups),len(D),exceptions)
