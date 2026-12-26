"""Replay the two explicit slope examples, not the general divisor theorem.

Uses integer arithmetic only. For the negative example assume an independent
family of anchor boxes covers the test rectangle in the note. For m=n=1,
each next column/row has just one relevant site, so the two possible
neighbors can be derived directly without the general neighbor lemma.
"""
from itertools import combinations, product

def in_lattice(p, b, a):
    x, y = p
    return (y - a*x) % b == 0

def possible_anchors(z, b, a):
    return [(x,y)
        for x in range(z[0]-b,z[0]+1)
        for y in range(z[1]-b,z[1]+1)
        if in_lattice((x,y),b,a)]

def conflict(p,q,b):
    return p != q and max(abs(p[0]-q[0]),abs(p[1]-q[1])) <= b

def positive():
    b,a=5,2
    clique=[(x,y) for x,y in product(range(b+1),repeat=2) if in_lattice((x,y),b,a)]
    assert len(clique)==8 and all(conflict(p,q,b) for p,q in combinations(clique,2))
    def color(p):
        x,y=p
        v=(y-2*x)//5
        return (x%2,(x+v)%4)
    links=[p for p in possible_anchors((0,0),b,a) if p!=(0,0)]
    links += [(x,y) for x,y in product(range(-b,b+1),repeat=2)
              if (x>0 or y>0) and in_lattice((x,y),b,a)]
    assert all(color(p)!=color((0,0)) for p in links)
    # Linearity of the residue pair makes this a check on every edge.
    return len(set(map(color,clique)))

def negative():
    b,a=8,3
    W=b+1
    # In a putative optimal coloring, this backward box has a site of
    # each color. Fix one color and the site chosen for it.
    anchors0=possible_anchors((0,0),b,a)
    assert len(anchors0)==11
    # For rank lattice slope 3 modulo 8, the required site just beyond
    # the right edge, inside its original height, is p+(W,3); its
    # covering anchor must have x=p_x+W. The only possible vertical
    # offsets are -5 and 3. By symmetry the same holds for the upper
    # anchor. These offsets are computed from possible_anchors below.
    p=(0,0)
    opts=sorted(q[1] for q in possible_anchors((W,3),b,a) if not conflict(p,q,b) and q!=p)
    assert opts==[-5,3]
    assert sorted(q[0] for q in possible_anchors((3,W),b,a) if not conflict(p,q,b) and q!=p)==opts
    def in_Q(z):
        return -b<=z[0]<=(2*b+1)*W+b-1 and -b-2*b*(b-1)<=z[1]<=2*b*(b-1)+W+b-1
    good=0
    survivors=0
    for p0 in anchors0:
        for r0,r1 in product(opts,repeat=2):
            ps=[p0,(p0[0]+W,p0[1]+r0),(p0[0]+2*W,p0[1]+r0+r1)]
            for p in ps:
                assert in_Q((p[0]+W,p[1]+3)) and in_Q((p[0]+3,p[1]+W))
            for us in product(opts,repeat=3):
                good+=1
                ups=[(p[0]+u,p[1]+W) for p,u in zip(ps,us)]
                present=ps+ups
                assert len(set(present))==6 and all(in_lattice(q,b,a) for q in present)
                if any(conflict(p,q,b) for p,q in combinations(present,2)):
                    continue
                survivors+=1
                j=next(j for j in (0,1) if us[j]==us[j+1])
                p=ps[j]
                r=(r0,r1)[j]
                u=us[j]
                assert r*u<0
                swap = r<0
                if swap:
                    r,u=u,r
                A=-u
                holes=[(p[0]+(y if swap else x),p[1]+(x if swap else y))
                       for x in range(W-A,W) for y in range(W,W+r)]
                missing=[z for z in holes if in_lattice(z,b,a)]
                assert missing and all(in_Q(z) for z in missing)
                for z in missing:
                    # All possible covering rectangles have an anchor
                    # in this finite backward box. Each one conflicts.
                    assert all(any(conflict(q,v,b) for v in present)
                               for q in possible_anchors(z,b,a))
    assert good==352 and survivors>0
    return good,survivors

if __name__=='__main__':
    print("b=5, a=2, m=n=1: exact chromatic number", positive())
    tried,survived=negative()
    print(f"b=8, a=3, m=n=1: all {tried} local assignments ruled out;"
          f" {survived} reach the uncovered-site check (so more than 11 colors).")

