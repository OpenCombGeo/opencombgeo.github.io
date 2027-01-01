from n10_cuts_corrected import *
from itertools import combinations

def signs(E,cuts):
 return [tuple((m>>i)&1 for m in cuts) for i in range(N)]

def admissible_subsets(E,cuts):
 for r in range(1,len(cuts)+1):
  for C in combinations(cuts,r):
   S=signs(E,C)
   if len(set(S))!=N:continue
   yield C,S

def wall_witness(E,C,S):
 # An endpoint must actually be supported on the unchanged wall,
 # witnessed by a separate incident edge crossing that wall. Merely
 # lying on that side is insufficient.
 supported={(u,a) for u,v in E for a in range(len(C)) if S[u][a]!=S[v][a]}
 supported|={(v,a) for u,v in E for a in range(len(C)) if S[u][a]!=S[v][a]}
 witnessed=set()
 for a,b in combinations(range(len(C)),2):
  for u,v in E:
   if S[u][a]!=S[v][a] and S[u][b]==S[v][b]:
    for x in (u,v):
     if (x,b) in supported:witnessed.add((a,b,S[x][a],S[x][b]))
   if S[u][b]!=S[v][b] and S[u][a]==S[v][a]:
    for x in (u,v):
     if (x,a) in supported:witnessed.add((a,b,S[x][a],S[x][b]))
 for u,v in E:
  cross=[i for i in range(len(C)) if S[u][i]!=S[v][i]]
  for a,b in combinations(cross,2):
   if (a,b,S[u][a],S[u][b]) in witnessed or (a,b,S[v][a],S[v][b]) in witnessed:return False
 return True

def run():
 surv=Counter();reps={};edgecross=Counter(); nc=Counter()
 for typ,E in generate():
  cuts,_=compatible_cuts(E)
  if len(cuts)<4:continue
  for C,S in admissible_subsets(E,cuts):
   if wall_witness(E,C,S):
    surv[typ]+=1;reps.setdefault(typ,(E,C,S));nc[len(C)]+=1;edgecross[tuple(sorted(sum(S[u][a]!=S[v][a] for a in range(len(C))) for u,v in E))]+=1
    break
 print('SURV',surv, nc,edgecross)
 for typ,(E,C,S) in reps.items(): print(typ,'cuts',C,'signs',S,'edges',E)
if __name__=='__main__':run()
