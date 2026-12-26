"""Exact checks of the example used to illustrate the analytic proof.

No finite check is needed for the proof of infinitely many valid ties.
"""
L,k,t=6,207,119
def F(k,t):
    return (L*t+1)*(L*(k+t)+1)*(2*L*(k-t)+1)
def D(k,t):
    return 2*L*(k*k-3*t*t-3*t-1)+3*k-6*t-3
assert D(k,t)==0
vals=[F(k,a) for a in range(k+1)]
assert [a for a,v in enumerate(vals) if v==max(vals)]==[119,120]
for a in range(k):
    assert F(k,a+1)-F(k,a)==L*L*D(k,a)
X,Y=4*L*k+3,4*L*t+2*L+2
C=4*L*L-3
assert X*X-3*Y*Y==C
def step(X,Y):
    return 2*X+3*Y,X+2*Y
# Matrix order modulo 4L: both basis vectors return after 12 steps.
for x0,y0 in [(1,0),(0,1)]:
    x,y=x0,y0
    for _ in range(12):
        x,y=step(x,y)
    assert (x%(4*L),y%(4*L))==(x0,y0)
for _ in range(4):
    assert X*X-3*Y*Y==C
    assert (X-3)%(4*L)==0 and (Y-2*L-2)%(4*L)==0
    k,t=(X-3)//(4*L),(Y-2*L-2)//(4*L)
    assert 0<=t<k and D(k,t)==0 and F(k,t)==F(k,t+1)
    print(f"k={k}, t={t}")
    for _ in range(12):
        X,Y=step(X,Y)
print("All exact illustrative checks pass.")
