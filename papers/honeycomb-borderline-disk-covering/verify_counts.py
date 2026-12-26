from itertools import combinations
def N(x, y):
    return x*x - x*y + y*y
P = [(a,b) for a in range(-5,6) for b in range(-5,6)
     if (a+b)%3 and N(a,b)<=17]
max_closed = max_strict = nc = ns = 0
def test(p, x, y, den):
    global max_closed, max_strict, nc, ns
    if den < 0:
        x,y,den = -x,-y,-den
    r = N(x,y) # true squared radius r/den²; center p+(x,y)/den
    if 4*r > 39*den*den:
        return
    count = sum(N(den*(a-p[0])-x,den*(b-p[1])-y)<=r for a,b in P)
    nc += 1
    max_closed = max(max_closed,count)
    if 4*r < 39*den*den:
        ns += 1
        max_strict = max(max_strict,count)
for p,q in combinations(P,2):
    test(p,q[0]-p[0],q[1]-p[1],2)
for p,q,r in combinations(P,3):
    a,b=q[0]-p[0],q[1]-p[1]
    c,d=r[0]-p[0],r[1]-p[1]
    A,B=2*a-b,2*b-a
    C,D=2*c-d,2*d-c
    den=A*D-B*C
    if not den:
        continue
    u,v=N(a,b),N(c,d)
    test(p,u*D-B*v,A*v-u*C,den)
result = (len(P), nc, ns, max_closed, max_strict)
print(result)
assert result == (42, 6686, 6602, 26, 25)

