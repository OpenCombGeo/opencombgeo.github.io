"""Generate the cyclic two-coordinate rounding diagram.

The four marked exterior points have one half-coordinate each.
Their consecutive midpoints are the four corners of [0,1]^2.
The arrows give the exact cyclic tie convention of the paper.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
from fractions import Fraction as F
out=Path(__file__).resolve().parent
h=F(1,2)
pts=[(-h,h),(h,-h),(3*h,h),(h,3*h)]
def R(x,y):
    return int(x>h or (x==h and y>h)), int(y>h or (y==h and x<h))
targets=[R(*p) for p in pts]
assert targets==[(0,1),(0,0),(1,0),(1,1)]
for i,p in enumerate(pts):
    q=pts[(i+1)%4]
    mid=tuple((a+b)/2 for a,b in zip(p,q))
    assert mid in {targets[i],targets[(i+1)%4]}
    assert targets[i] != targets[(i+1)%4]
fig,ax=plt.subplots(figsize=(5.1,3.8))
ax.set_aspect('equal')
ax.add_patch(Rectangle((0,0),1,1,facecolor='#e7f2ef',edgecolor='#486459',lw=1.5,zorder=1))
ax.axvline(.5,ls=':',color='#84928d',lw=.8,zorder=1)
ax.axhline(.5,ls=':',color='#84928d',lw=.8,zorder=1)
x=[float(p[0]) for p in pts+[pts[0]]];y=[float(p[1]) for p in pts+[pts[0]]]
ax.plot(x,y,'--',lw=1.25,color='#a3a9ad',zorder=2)
colors=['#236c80','#2c8066','#a75928','#705495']
labels=[r'$(-\frac{1}{2},\frac{1}{2})$',r'$(\frac{1}{2},-\frac{1}{2})$',r'$(\frac{3}{2},\frac{1}{2})$',r'$(\frac{1}{2},\frac{3}{2})$']
offsets=[(-.08,.12),(.02,-.18),(.1,.12),(.02,.12)]
corners=['$(0,1)$','$(0,0)$','$(1,0)$','$(1,1)$']
coff=[(.06,.05),(.06,-.12),(.06,-.12),(.06,.05)]
for p,c,label,off,q,cl,of in zip(pts,colors,labels,offsets,targets,corners,coff):
    a=tuple(float(i) for i in p)
    ax.scatter(*a,s=36,color=c,zorder=5)
    ax.add_patch(FancyArrowPatch(a,q,arrowstyle='-|>',mutation_scale=12,color=c,lw=2,shrinkA=5,shrinkB=8,zorder=4))
    ax.scatter(*q,s=30,color=c,zorder=5)
    ax.text(a[0]+off[0],a[1]+off[1],label,fontsize=11,color=c,ha='center',va='center')
    ax.text(q[0]+of[0],q[1]+of[1],cl,fontsize=10,color='#24343c',ha='left')
ax.set_xlim(-.87,1.88);ax.set_ylim(-.80,1.78);ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',metadata={'Software':'OpenCombGeo'})
