"""Replay the numerical example using only integer arithmetic."""
from itertools import combinations, product

def twice_norm_squared(x, y):
    return max(2*x*x, 2*y*y, (x+y)**2)

def check():
    points = [(x,y) for x,y in product(range(-11,13), repeat=2)
              if -16 <= x+y <= 17]
    det = 24*24-7*7
    assert len(points) == det == 527
    residues = {((24*x+7*y) % det, (7*x+24*y) % det)
                for x,y in points}
    assert len(residues) == 527
    max_sq = max(twice_norm_squared(x-u, y-v)
                 for (x,y),(u,v) in combinations(points, 2))
    min_sq = min(twice_norm_squared(24*x-7*y, -7*x+24*y)
                 for x,y in product((-1,0,1), repeat=2) if (x,y)!=(0,0))
    assert max_sq == 1089 and min_sq == 1152
    # For |z|_infinity≥2: |Mz|_infinity≥(24−7)|z|_infinity≥34>24.
    assert 2*(24-7)>24
    print("527 distinct cosets; clique diameter 33/sqrt(2); color separation 24.")

if __name__ == "__main__":
    check()
