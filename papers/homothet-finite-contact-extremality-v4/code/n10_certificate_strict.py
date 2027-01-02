from n10_witness_strict import *
from collections import Counter

def matches(E,m):
 return [(u,v) if (m>>u)&1 else (v,u) for u,v in E if (((m>>u)^(m>>v))&1)]
def runs():
 total=0; valid=0; dist=Counter(); arrangements=Counter(); one=Counter(); types=Counter(); examples={}
 for typ,E in generate():
  total+=1
  cuts,_=compatible_cuts(E)
  for C,S in admissible_subsets(E,cuts):
   if not wall_witness(E,C,S):continue
   valid+=1;dist[(len(cuts),len(C))]+=1
   threecuts=[m if m.bit_count()==3 else full^m for m in C if m.bit_count() in (3,7)]
   assert threecuts,(typ,E,C)
   Eset={frozenset(e) for e in E}
   for m in threecuts:
    small=[i for i in range(N) if (m>>i)&1];big=[i for i in range(N) if i not in small]
    smallE=[(u,v) for u,v in E if u in small and v in small]
    bigE=[(u,v) for u,v in E if u in big and v in big]
    assert len(smallE)==2 and len(bigE)==9
    crossing=matches(E,m);assert len(crossing)==3
    middle=next(i for i in small if sum(i in e for e in smallE)==2)
    big_middle=next(v for u,v in crossing if u==middle)
    big_ends=[v for u,v in crossing if u!=middle]
    big_degree={i:sum(i in e for e in bigE) for i in big}
    t=(big_degree[big_middle],tuple(sorted(big_degree[v] for v in big_ends)),all(frozenset((v,big_middle)) in Eset for v in big_ends))
    types[t]+=1
    one[(len(threecuts), t)]+=1
    examples.setdefault(t,(E,C,m))
   arrangements[len(threecuts)]+=1
 print('TOTAL',total,'VALID SUBSETS',valid,'cut-count distribution',dist,'3+7-cut-count distribution',arrangements)
 print('TYPES',types)
 for t,ex in examples.items():print(t,ex)
if __name__=='__main__':runs()
