"""Exact finite triangular-lattice anchor check for the union switch.
Coordinates (i,j) mean i*u+j*v, where u,v have unit length and angle 60 degrees.
The proof of global rigidity is geometric triangle-adjacency propagation, not a numerical solver.
"""
from collections import defaultdict, deque
from itertools import combinations
F = {(0,0),(1,1),(3,5)}
T = []
for i in range(-2,12):
    for j in range(-2,12):
        for t in [((i,j),(i+1,j),(i,j+1)),
                  ((i+1,j+1),(i+1,j),(i,j+1))]:
            if not set(t)&F:
                T.append(t)
V = set().union(*map(set,T))
E = defaultdict(list)
for i,t in enumerate(T):
    for a,b in combinations(t,2):
        E[tuple(sorted((a,b)))].append(i)
def norm2(a,b=(0,0)):
    x,y=a[0]-b[0],a[1]-b[1]
    return x*x+x*y+y*y
assert all(norm2(a,b)==1 for a,b in E)
adj = [set() for _ in T]
for inc in E.values():
    for i in inc:
        adj[i].update(inc)
seen = {0}
queue = deque([0])
while queue:
    i=queue.popleft()
    for j in sorted(adj[i]-seen):
        seen.add(j)
        queue.append(j)
assert (len(T),len(V),len(E),len(seen)) == (374,222,597,374)
assert not V&F
assert {(1,0),(0,1),(2,1),(-1,0),(6,10),(4,5)} <= V
assert {(i,j) for i in range(8,11) for j in range(8,11)} <= V
pq = tuple(sorted(((1,0),(0,1))))
assert pq not in E and norm2(*pq)==1
assert norm2((3,5))==49 and norm2((6,10))==196
assert norm2((4,5),(3,5))==1
assert norm2((0,1),(2,1))==4
assert norm2((-1,0),(1,0))==4
print("triangles, vertices, elementary edges, dual reachable:",len(T),len(V),len(E),len(seen))
print("required points, midpoint witnesses, path saturation, patch, pq added: PASS")
print("anchor edges after pq:",len(E)+1)
