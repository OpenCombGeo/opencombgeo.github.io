"""Regenerate the two schematic illustrations; no numerical proof is required."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

p=Path(__file__).resolve().parent
teal='#126b63'; dark='#26363f'; muted='#9baeb0'; blue='#286b9c'; orange='#d47d37'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'mathtext.fontset':'stix','pdf.fonttype':42})

def line(ax,a,b,**kw):
    ax.plot([a[0],b[0]],[a[1],b[1]],solid_capstyle='round',**kw)
def node(ax,xy,label=None,shift=(0,.08),color=dark,**kw):
    ax.scatter(*xy,s=35,c=color,zorder=4,edgecolors='white',linewidths=.65,**kw)
    if label is not None: ax.text(xy[0]+shift[0],xy[1]+shift[1],label,ha='center',va='bottom',color=dark)
def finish(fig,name):
    fig.savefig(p/(name+'.pdf'),bbox_inches='tight',pad_inches=.08,metadata={'Title':name,'Creator':'OpenCombGeo figure generator','CreationDate':None,'ModDate':None})
    fig.savefig(p/(name+'.png'),dpi=200,bbox_inches='tight',pad_inches=.08)
    plt.close(fig)

fig,ax=plt.subplots(figsize=(6.3,3.35)); ax.set_aspect('equal'); ax.axis('off')
u=(-1.8,0);v=(1.8,0);w=(0,1.35);mark=(0,2.52)
for a,b in [(u,w),(v,w),(w,mark)]:line(ax,a,b,color=teal,lw=2.5)
for a,b in [((-0.9,.675),(-1.48,1.12)),((.9,.675),(1.48,1.12)),((0,1.95),(.68,2.18)),(u,(-2.2,-.37)),(v,(2.2,-.37))]:line(ax,a,b,color=muted,lw=1.2)
for a in [(-.9,.675),(.9,.675),(0,1.95)]:node(ax,a,color=teal)
node(ax,u,r'$u$',(0,-.31),color=blue);node(ax,v,r'$v$',(0,-.31),color=orange);node(ax,w,r'$w$',(.23,.05));ax.scatter(*mark,s=160,c=teal,marker='*',edgecolors=dark,linewidths=.55,zorder=5)
ax.text(.23,mark[1]+.05,'nearest mark',ha='left',va='center',color=teal,weight='medium')
ax.add_patch(FancyArrowPatch((0,2.65),(0,3.1),arrowstyle='-|>',mutation_scale=12,color=dark,lw=1.4));ax.text(.15,3.05,'toward the end',ha='left',va='center',color=dark)
ax.text(-1.7,.98,'no earlier\nmarks',ha='center',va='center',color=muted,fontsize=10)
ax.text(1.7,.98,'no earlier\nmarks',ha='center',va='center',color=muted,fontsize=10)
ax.annotate('',xy=v,xytext=u,arrowprops=dict(arrowstyle='<->',color=dark,linestyle='--',linewidth=1.05,connectionstyle='arc3,rad=.20'))
ax.text(0,-.43,r'$\mathrm{dist}(u,v)\leq d$',ha='center',color=dark,bbox=dict(facecolor='white',edgecolor='none',pad=1.5))
ax.set_xlim(-2.7,2.7);ax.set_ylim(-.7,3.22);finish(fig,'figure-1')

fig,ax=plt.subplots(figsize=(7.1,3.5));ax.set_aspect('equal');ax.axis('off')
w=(0,2.45);pl=(-1.45,1.25);pr=(1.45,1.25);u=(-1.9,.92);v=(1.9,.92)
for a,b in [(w,(-.7,1.87)),((-.7,1.87),pl),(w,(.7,1.87)),((.7,1.87),pr),(pl,u),(pr,v)]:line(ax,a,b,color=dark,lw=1.8)
for a in [w,(-.7,1.87),(.7,1.87)]:node(ax,a,color=dark)
node(ax,u,r'$u$',(-.14,-.27),color=dark);node(ax,v,r'$v$',(.14,-.27),color=dark)
node(ax,pl,r'$p(u)$',(-.22,.13),color=teal);node(ax,pr,r'$p(v)$',(.22,.13),color=teal)
for side,p0,col in [(-1,pl,blue),(1,pr,orange)]:
    p1=(side*2.35,.8); ends=[(side*2.2,-.16),(side*2.55,-.16),(side*2.9,-.16)]
    line(ax,p0,p1,color=col,lw=2.2)
    for i,leaf in enumerate(ends):
        mid=((p1[0]+leaf[0])/2,.3)
        line(ax,p1,mid,color=col,lw=1.6);line(ax,mid,leaf,color=col,lw=1.6);node(ax,leaf,color=col)
    ax.text(side*2.55,-.43,r'$X_u$' if side<0 else r'$X_v$',ha='center',color=col,weight='medium')
    ax.text(side*2.65,.78,r'$r$',color=col,ha='center')
ax.text(0,2.73,'subdivided tree',ha='center',color=dark,weight='medium')
ax.annotate('',xy=pr,xytext=pl,arrowprops=dict(arrowstyle='<->',color=teal,linestyle='--',connectionstyle='arc3,rad=-.12',linewidth=1.4))
ax.text(0,1.01,r'$2s-2$',ha='center',color=teal)
ax.annotate('',xy=(2.18,-.16),xytext=(-2.18,-.16),arrowprops=dict(arrowstyle='<->',color=dark,linestyle='--',connectionstyle='arc3,rad=.12',linewidth=1.15))
ax.text(0,-.63,r'$2s-2+2r=d$',ha='center',color=dark,bbox=dict(facecolor='white',edgecolor='none',pad=1.5))
ax.set_xlim(-3.15,3.15);ax.set_ylim(-.83,2.9);finish(fig,'figure-2')
