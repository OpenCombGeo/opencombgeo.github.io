"""A 10-disk Euclidean witness; integer arithmetic only. See README proof."""
from itertools import combinations as choose
from pathlib import Path
lines=(Path(__file__).with_name('disks.txt')).read_text().splitlines()
scale=int(lines[0])
D=[tuple(map(int,s.split())) for s in lines[1:]]
assert len(D)==10 and scale>0 and all(r>0 for x,y,r in D)
masks=set()
def le0(A,B,h):      # exactly A + B sqrt(h) <= 0, with h >= 0
    if h==0 or B==0:return A<=0
    if B>0:return A<=0 and B*B*h<=A*A
    return A<=0 or A*A<=B*B*h

for X,Y,R in D:     # rightmost points, including a one-disk boundary
    masks.add(sum(1<<l for l,(x,y,r) in enumerate(D)
                  if (X+R-x)**2+(Y-y)**2<=r*r))
for (x,y,r),(u,v,s) in choose(D,2):
    dx,dy=u-x,v-y; q=dx*dx+dy*dy
    assert (r-s)**2<q<(r+s)**2 # every pair crosses twice, strictly
    z=q+r*r-s*s;h=4*r*r*q-z*z;assert h>0
    for sign in (-1,1):
        m=0
        for l,(a,b,t) in enumerate(D):
            X,Y=x-a,y-b
            A=q*(X*X+Y*Y+r*r-t*t)+z*(X*dx+Y*dy)
            B=sign*(-X*dy+Y*dx)
            if le0(A,B,h):m|=1<<l
        masks.add(m)
maximal=sorted(m for m in masks if not any(n!=m and m&n==m for n in masks))
def ss(m):return ''.join('abcdefghij'[i] for i in range(10) if m&(1<<i))
assert len(masks)==50 and len(maximal)==20
assert max((a|b|c).bit_count() for a,b,c in choose(maximal,3))==9
assert any(a|b|c|d==1023 for a,b,c,d in choose(maximal,4))
print('45 pairs properly cross; 50 masks; maximal masks:',*(ss(m) for m in maximal))
print('largest union of three masks: 9 disks; four suffice')
