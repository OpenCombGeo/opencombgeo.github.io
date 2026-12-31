"""Independent assertion layer over corrected, necessary-only graph filters."""
from n10_witness_strict import generate,compatible_cuts,admissible_subsets,wall_witness,N,full,Counter
from itertools import combinations

def verify():
    total=0;valid=0;counts=Counter();types=Counter();subtypes=Counter()
    for typ,E in generate():
        total+=1
        assert len(E)==14 and len({frozenset(e) for e in E})==14
        cuts,_=compatible_cuts(E)
        for C,S in admissible_subsets(E,cuts):
            if not wall_witness(E,C,S):continue
            valid+=1
            assert len(C)==len(cuts)==4
            realcuts=[m if m.bit_count()==3 else full^m for m in C if m.bit_count() in (3,7)]
            assert realcuts,(E,C)
            counts[len(realcuts)]+=1
            Es={frozenset(e) for e in E}
            this=[]
            for m in realcuts:
                small=[i for i in range(N) if (m>>i)&1]
                big=[i for i in range(N) if i not in small]
                sE=[e for e in E if all(i in small for i in e)]
                bE=[e for e in E if all(i in big for i in e)]
                assert len(sE)==2 and len(bE)==9
                middle=next(i for i in small if sum(i in e for e in sE)==2)
                match={u:v for e in E if len(set(e)&set(small))==1 for u,v in [tuple(sorted(e,key=lambda i:i not in small))]}
                assert len(match)==3 and len(set(match.values()))==3
                bmiddle=match[middle];bends=[match[i] for i in small if i!=middle]
                bdegree={i:sum(i in e for e in bE) for i in big}
                td=(bdegree[bmiddle],tuple(sorted(bdegree[i] for i in bends)))
                assert td in ((2,(3,3)),(3,(2,2)))
                assert all(frozenset((i,bmiddle)) in Es for i in bends)
                assert not frozenset(bends) in Es
                types[td]+=1;this.append(td)
            subtypes[tuple(sorted(this))]+=1
    assert total==5010 and valid==40 and counts=={1:30,2:10}
    assert types=={(2,(3,3)):20,(3,(2,2)):30}
    print('STRICT ACTUAL-SUPPORT FIXED BODY GRAPH CERTIFICATE PASS',total,valid,counts,types,subtypes)
if __name__=='__main__':verify()
