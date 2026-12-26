from collections import Counter
from functools import lru_cache
from itertools import product, permutations

N = 8
sets = [{i + 4*b[i] for i in range(4)} for b in product((0, 1), repeat=4)]
M = {sum(1 << (N*x + y) for x in A for y in B if (x+y)%N in C)
     for A in sets for B in sets for C in sets}
assert Counter(z.bit_count() for z in M) == {4:256, 6:1024, 8:1536, 10:1024, 12:256}
first = min(z for z in M if z.bit_count() == 12)
assert first == 50794254
D = list(product(range(N), repeat=2))
S = [(i//N, i%N) for i in range(N*N) if (first >> i)&1]
orbit = set()
for p in permutations(range(3)):
    for t in (1, 3, 5, 7):
        for a,b in D:
            orbit.add(sum(1 << (N*((t*(x,y,-x-y)[p[0]]+a)%N)
                                    + (t*(x,y,-x-y)[p[1]]+b)%N)
                          for x,y in S))
assert orbit == {z for z in M if z.bit_count() == 12}
full = (1 << 64)-1
M = sorted(M, key=lambda x: (-x.bit_count(), x))
B = [tuple(z for z in M if (z >> i)&1) for i in range(64)]
calls = Counter()

@lru_cache(None)
def cover(U, k):
    calls[k] += 1
    n = U.bit_count()
    if not n:
        return True
    if n > 12*k:
        return False
    if k == 1:
        return any(z & U == U for z in B[(U&-U).bit_length()-1])
    need = n - 12*(k-1)
    cand = None
    for i in range(64):
        if (U >> i)&1:
            Z = {z & U for z in B[i] if (z & U).bit_count() >= need}
            if cand is None or len(Z) < len(cand):
                cand = Z
            if not cand:
                return False
    for Z in sorted(cand, key=lambda z: (-z.bit_count(), z)):
        if cover(U ^ Z, k-1):
            return True
    return False

assert not cover(full ^ first, 5)
print(calls, cover.cache_info())
