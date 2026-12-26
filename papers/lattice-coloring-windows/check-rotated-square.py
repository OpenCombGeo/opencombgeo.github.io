"""Exact replay of the 74-color tilted-square example; Python 3, no deps."""

def sign(a, b):
    """Sign of a + b sqrt(2) for integer a,b."""
    if a == 0:
        return (b > 0) - (b < 0)
    if b == 0 or (a > 0) == (b > 0):
        return (a > 0) - (a < 0)
    return ((a > 0) - (a < 0)) if a*a > 2*b*b else ((b > 0) - (b < 0))

def in_projection(a, b):
    # Test |a + b sqrt(2)| <= (344/5) sqrt(3), after squaring.
    return sign(25*(a*a + 2*b*b) - 3*344**2, 50*a*b) <= 0

def check():
    # 43/5-square about (0, 1/16); half the diagonal is < 7.
    pts = [(x,y) for x in range(-8,9) for y in range(-8,9)
           if in_projection(16*x,16*y-1) and in_projection(16*y-1,-16*x)]
    assert len(pts) == 74
    col = {(5*x+7*y)%74 for x,y in pts}
    assert len(col) == 74
    checks = 0
    for i, (x,y) in enumerate(pts):
        for u,v in pts[i+1:]:
            a,b = x-u,y-v
            assert sign(a-2,b-9) <= 0 and sign(-a-2,-b-9) <= 0
            assert sign(b-9,-a-4) <= 0 and sign(-b-9,a-4) <= 0
            checks += 1
    assert sign(2-9,9-4) > 0 and sign(5-2,7-9) > 0
    print(f"{len(pts)} sites, {len(col)} residue classes, {checks} exact pair checks")

if __name__ == "__main__":
    check()
