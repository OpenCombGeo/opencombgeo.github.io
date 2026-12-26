#!/usr/bin/env python3
"""Independent verifier for the exact F2 dyadic proof, without the author's JS."""
from collections import Counter
from decimal import Decimal, localcontext
from hashlib import sha256
from itertools import combinations, groupby, product
from math import comb, lcm
from pathlib import Path
import json
import sys

PIN = "b06c140253e322388309630cd8faf86e26599a5df3ba1b7035b165f772872155"
DENQ = 10**6
# Each coordinate below is (constant, coefficient of a, b, c).
ORIGINAL = (
    ((0,-2,0,0), (0,0,0,0)),
    ((0,0,2,0), (0,0,0,0)),
    ((1,0,1,0),  (1,0,-1,0)),
    ((1,0,0,-1), (1,0,0,1)),
    ((-1,0,0,1), (1,0,0,1)),
    ((-1,-1,0,0),(1,-1,0,0)),
)

def require(condition, info):
    if not condition:
        raise ValueError(f"referee check failed: {info!r}")

def valid_tuple(a, n):
    return type(a) is list and len(a) == n and all(type(j) is int for j in a)

def verify_counts(table):
    """Count all ordered fine-index triples, checking the prefixes are disjoint."""
    depth = max(k for _,_,_,k in table)
    n = 1 << depth
    total = 0
    for i,j,z,k in table:
        for h in range(k):
            shift = k-h
            require((i>>shift,j>>shift,z>>shift,h) not in table, ("overlapping ancestor",i,j,z,k))
        block = 1 << (depth-k)
        mass = 1
        for _, grp in groupby((i,j,z)):
            m = len(tuple(grp))
            mass *= comb(block+m-1,m)
        total += mass
    require(total == comb(n+2,3), ("missed ordered finest-grid index",total,comb(n+2,3)))
    return depth,total

def half_vertices(a,b,c, Qline, L):
    """All feasible intersections of two actual supporting/cutting lines.
    Return coordinates with the exact common denominator 2L.
    """
    lines = ((0,-1,0), (0,1,L+c), (-1,-1,2*a), (1,-1,2*b),
             (-1,1,2*L), (1,1,2*L), Qline)
    V = set()
    for (x1,t1,r1),(x2,t2,r2) in combinations(lines,2):
        di = x1*t2-x2*t1
        if di:
            # di in {-2,-1,1,2}, so 2x and 2t are always integral.
            X = (2*(r1*t2-r2*t1))//di
            T = (2*(x1*r2-x2*r1))//di
            if all(x*X+t*T <= 2*r for x,t,r in lines):
                V.add((X,T))
    return V

def split_nodes(axes, selector, q, L):
    """Split where any original vertex changes its relation to the cut."""
    cuts = [{a,b} for a,b in axes]
    for coords in ORIGINAL:
        const, *coeff = coords[selector]
        nz = [(j,s) for j,s in enumerate(coeff) if s]
        if not nz:            # Constant vertices cannot cross in parameter.
            continue
        require(len(nz) == 1, ("non-univariate face test", coords))
        j,s = nz[0]
        u,r = divmod(q-const*L,s)
        require(r == 0, ("breakpoint not on grid",q,const,L,s))
        if axes[j][0] < u < axes[j][1]:
            cuts[j].add(u)
    arr = tuple(tuple(sorted(i)) for i in cuts)
    # Checking this Cartesian set checks every vertex of every resulting chamber.
    return arr

def main(path):
    raw = Path(path).read_bytes()
    require(sha256(raw).hexdigest() == PIN and len(raw)==439777, "data pin")
    rows = json.loads(raw)
    require(type(rows) is list and rows, "not a nonempty array")
    table = {}
    for entry in rows:
        require(type(entry) is list and len(entry) in (1,2), ("invalid entry",entry))
        b = entry[0]
        require(valid_tuple(b,4), ("invalid box",b))
        i,j,z,k = b
        require(0 <= k <= 10 and 0 <= i <= j <= z < 1<<k, ("box range/order",b))
        key = tuple(b)
        require(key not in table, ("duplicate",key))
        w = entry[1] if len(entry)==2 else None
        if len(entry)==2:
            require(valid_tuple(w,6), ("invalid metric/cut",w))
        table[key] = w

    depth, total = verify_counts(table)
    counts = Counter()
    best_n, best_d = 0, 1
    best_where = None
    for (i,j,z,k), witness in table.items():
        n = 1<<k
        if witness is None:
            near = 100*(i+j+z+3) <= n
            high = 3*i >= 2*n
            require(near != high, ("analytic box has no exact exclusion",i,j,z,k))
            counts["nearTriangle" if near else "impossibleCorner"] += 1
            continue
        axis,selector,intercept,U,V,W = witness
        det = U*W-V*V
        require(0<=axis<=2 and selector in (0,1) and U>0 and W>0 and det>0, ("invalid witness",witness))
        L = lcm(n,2*DENQ)
        d = [(v*(L//n),(v+1)*(L//n)) for v in (i,j,z)]
        axes = [d[(axis+1)%3], d[(axis+2)%3], d[axis]]
        q = intercept*(L//DENQ)
        ns = split_nodes(axes, selector, q, L)
        if any(len(x)>2 for x in ns):
            counts["interiorBreakpointLeaves"] += 1
        # The two pieces are closed. No possible boundary intersection can be lost.
        cutn = ((1,0,q),(-1,0,-q)) if selector==0 else ((0,1,q),(0,-1,-q))
        for a,b,c in product(*ns):
            m = 0
            counts["nodeTests"] += 1
            for line in cutn:
                vv = half_vertices(a,b,c,line,L)
                counts["closedHalfNodes"] += 1
                counts["emptyOrPointHalfNodes"] += (len(vv)<=1)
                for (x,t),(y,s) in combinations(vv,2):
                    dx,dt = x-y,t-s
                    val = U*dx*dx+2*V*dx*dt+W*dt*dt
                    require(val>0, "positive-definite metric produced nonpositive value")
                    m = max(m,val)
                    counts["pairTests"] += 1
            # m/(4L^2) is the displayed squared-diameter bound; S=(L+a+b+c)/L.
            # 27 S^2 det(Q) > 16 (m/(4L^2))^2 iff below.
            numer = m*m
            denom = 27*(L+a+b+c)**2 * det * L*L
            require(0 < numer < denom, ("nonpositive or nonstrict node",i,j,z,k,witness,(a,b,c,L),numer,denom))
            if numer*best_d > best_n*denom:
                best_n,best_d = numer,denom
                best_where = ((i,j,z,k),witness,(a,b,c,L))
        counts["arithmeticLeaves"] += 1

    with localcontext() as ctx:
        ctx.prec = 25
        relative_margin = str(1 - Decimal(best_n)/Decimal(best_d))
    print(json.dumps({"maxDepth":depth,"orderedFinestIndices":total,"allLeaves":len(table),**counts,
                      "minimumRelativeSquaredMargin":relative_margin,"worstInput":best_where},
                      sort_keys=True))

if __name__ == "__main__":
    main(sys.argv[1])
