"""Reproduce the two trace patterns in Figure 1. Units are the cropped side length."""
from pathlib import Path
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from fractions import Fraction as F

P=[(F(x,1000),F(y,1000)) for x,y in [(260,415),(280,650),(300,110),(160,400),(860,380)]]
V={i:(16*x-4,y) for i,(x,y) in enumerate(P) if 4<=16*x<5}
H={i:(x,16*y-6) for i,(x,y) in enumerate(P) if 6<=16*y<7}
assert V.keys() & H.keys()=={0}
for trace in (V,H):
    assert [int(4*y)+1 for x,y in sorted(trace.values())]==[2,3,1]
fig,axes=plt.subplots(1,3,figsize=(10,3.54))
fig.subplots_adjust(left=.013,right=.987,bottom=.035,top=.88,wspace=.115)
ink,teal,blue,accent='#14304B','#03746E','#365EAC','#D6530F'
for k,(ax,label,color,points) in enumerate(zip(axes,['Grid detail','Vertical box','Horizontal box'],[ink,teal,blue],[dict(enumerate(P)),V,H])):
    ax.set(xlim=(0,1),ylim=(0,1),aspect='equal',xticks=[],yticks=[])
    ax.set_title(label,color=color,fontsize=13,pad=8,weight='medium')
    for s in ax.spines.values():s.set(color=color,linewidth=1.3)
    if k==0:
        for i in range(1,16):
            ax.axvline(i/16,color='#d1dce4',lw=.6);ax.axhline(i/16,color='#d1dce4',lw=.6)
        for corner,w,h,c in [((4/16,0),1/16,1,teal),((0,6/16),1,1/16,blue)]:
            ax.add_patch(Rectangle(corner,w,h,fc=c+'30',ec=c,lw=1.0,zorder=3))
    else:
        for j in range(4):
            ax.axhspan(j/4,(j+1)/4,color=color,alpha=.05 if j%2 else .12,lw=0)
            if j:ax.axhline(j/4,color=color,lw=.8,alpha=.55)
            ax.text(.95,(j+.5)/4,str(j+1),va='center',ha='center',color=color,fontsize=11)
    for i,(x,y) in points.items():
        ax.scatter(float(x),float(y),s=(48 if k==0 else 110) if i==0 else (34 if k==0 else 72),zorder=6,facecolor=accent if i==0 else ink,edgecolor='white',linewidth=.8)
for ext in ('png','pdf'):fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=210,facecolor='white')
