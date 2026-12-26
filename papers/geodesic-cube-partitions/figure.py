"""Exact illustrative example, then vector/PDF and raster preview."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from collections import Counter

n,k=6,3
L=n-k
labels=[0,0,1,2,2,2]
gray=[i^(i>>1) for i in range(1<<k)]
def bit(j):return (j&-j).bit_length()-1
def image(x):
    y=0
    for i,lab in enumerate(labels):
        if (x>>i)&1:y^=1<<lab
    return y
ker=[x for x in range(1<<n) if image(x)==0]
seen=set()
representatives=[]
for start in range(0,len(gray),L+1):
    block=gray[start:start+L+1]
    path=[next(x for x in range(1<<n) if image(x)==block[0])]
    used=set()
    for a,b in zip(block,block[1:]):
        lab=bit(a^b)
        j=next(j for j,v in enumerate(labels) if v==lab and j not in used)
        used.add(j)
        path.append(path[-1]^(1<<j))
    assert [image(x) for x in path]==block
    representatives.append(path)
    for z in ker:
        lifted=[x^z for x in path]
        assert all((lifted[i]^lifted[j]).bit_count()==j-i for i in range(len(lifted)) for j in range(i+1,len(lifted)))
        assert not seen.intersection(lifted)
        seen.update(lifted)
assert len(seen)==1<<n and len(ker)==8

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,2.85))
fig.patch.set_facecolor('white')
ax.set_xlim(-.48,7.48);ax.set_ylim(-.9,2.7);ax.axis('off')
colors=['#176b68','#a46327']
def box(x,y,label,edge,fill,width=.82):
    ax.add_patch(FancyBboxPatch((x-width/2,y-.2),width,.4,boxstyle='round,pad=.02,rounding_size=.065',edgecolor=edge,facecolor=fill,linewidth=1.2,zorder=3))
    ax.text(x,y,label,ha='center',va='center',fontsize=10,color='#14343b',fontfamily='DejaVu Sans Mono',zorder=4)
ax.text(-.43,2.48,'Gray ordering in the quotient cube',fontsize=11,fontweight='bold',color='#183e45',ha='left')
for i,g in enumerate(gray):
    c=colors[i//4]
    box(i,1.97,f'{g:03b}',c,'#edf6f3' if i<4 else '#fcf2e8',.8)
    if i%4!=3:
        ax.plot([i+.41,i+.59],[1.97,1.97],color=c,lw=2.2)
ax.text(1.5,1.5,'block 1',ha='center',color=colors[0])
ax.text(5.5,1.5,'block 2',ha='center',color=colors[1])
ax.plot([3.5,3.5],[1.59,2.25],linestyle=':',color='#849897')
ax.text(-.43,1.03,'One lift in the six-dimensional cube',fontsize=11,fontweight='bold',color='#183e45',ha='left')
path=representatives[0]
xs=[0.35,2.05,3.75,5.45]
for i,(x,pos) in enumerate(zip(path,xs)):
    box(pos,.46,f'{x:06b}',colors[0],'#edf6f3',1.18)
    if i<3:
        ch=bit(path[i]^path[i+1])
        ax.annotate('',xy=(xs[i+1]-.65,.46),xytext=(pos+.65,.46),arrowprops=dict(arrowstyle='->',color=colors[0],lw=1.4))
        ax.text((pos+xs[i+1])/2,.8,f'label {labels[ch]}',fontsize=8,ha='center',color=colors[0])
ax.text(-.43,-.29,'Each quotient block lifts to 8 disjoint paths by kernel translations.',ha='left',va='center',fontsize=10.4,color='#253a42')
fig.subplots_adjust(left=.045,right=.985,top=.95,bottom=.02)
p=Path(__file__).resolve().parent
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Gray-code blocks and an isometric lift','Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)
print('Verified all 64 vertices, 16 pairwise disjoint paths and every pairwise distance along each path.')
