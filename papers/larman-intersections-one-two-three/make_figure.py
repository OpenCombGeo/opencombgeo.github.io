"""Generate and check a small example of the matching decomposition."""
from pathlib import Path
from functools import lru_cache
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from matplotlib.lines import Line2D

p=Path(__file__).resolve().parent
navy='#16314b'
teal='#087d73'
orange='#bd562c'
fig,(left,right)=plt.subplots(1,2,figsize=(10,3.55),gridspec_kw={'width_ratios':[1.35,1]})
fig.subplots_adjust(left=.01,bottom=.03,right=.99,top=.88,wspace=.02)
pos=[(x,2.4) for x in range(5)]+[(.3,.15),(1.6,.15),(.95,.86),(2.65,.15),(3.8,.15),(3.8,.86),(2.65,.86),(2,1.58)]
edges=[(5,6),(6,7),(7,5),(8,9),(9,10),(10,11),(11,8)]
cuts=[(12,i) for i in [0,1,2,3,4,7,11]]
sizes=[1]*5+[3,4]
@lru_cache(None)
def matching(U):
    if not U: return 0
    i=min(U)
    return max([matching(U-{i})]+[1+matching(U-{i,j}) for j in U if (i,j) in edges+cuts or (j,i) in edges+cuts])
assert matching(frozenset(range(13)))==1+sum(s//2 for s in sizes)==4
assert 13-4==sum((s+1)//2 for s in sizes)
for ax in (left,right):
    ax.set_aspect('equal')
    ax.axis('off')
left.set_title('Compatibility graph',fontsize=14,color=navy)
left.set_xlim(-.48,4.48);left.set_ylim(-.19,2.98)
for i,j in cuts+edges:
    left.add_line(Line2D(*zip(pos[i],pos[j]),lw=1.6,color=orange if i==12 else navy,ls='--' if i==12 else '-'))
for i,(x,y) in enumerate(pos):
    left.add_patch(Circle((x,y),.148 if i==12 else .105,ec='white',lw=1.2,fc=orange if i==12 else (teal if i<5 else navy),zorder=3))
left.text(2,1.58,'$z$',color='white',ha='center',va='center',fontsize=13,zorder=4)
left.text(2,2.78,'Five isolated vertices after deleting $z$',ha='center',color=teal,fontsize=11)
right.set_title('Support after deleting $z$',fontsize=14,color=navy)
right.set_xlim(-.4,12.4);right.set_ylim(12.4,-.4)
for i in range(12):
    for j in range(12):
        c=(teal if i<5 else navy) if i==j else ('#87bbce' if (i,j) in edges or (j,i) in edges else '#f1f5f8')
        right.add_patch(Rectangle((j,i),1,1,ec='white',lw=.8,fc=c))
for i,s in [(5,3),(8,4)]:
    right.add_patch(Rectangle((i,i),s,s,ec=navy,lw=1,fill=False))
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180)
