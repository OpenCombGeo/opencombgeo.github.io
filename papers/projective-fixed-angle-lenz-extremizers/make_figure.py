"""Reproducible schematic of dimensions and exact odd-dimensional coefficients."""
import math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig=plt.figure(figsize=(8.1,3.0),facecolor='white')
ax=fig.add_axes([.035,.13,.47,.77]); ax.set_xlim(0,7); ax.set_ylim(0,3.6); ax.axis('off')
ax.text(3.35,3.45,'Orthogonal decomposition (example $r=3$)',ha='center',fontsize=10)
colors=['#2c7a80','#7e9bc1','#b66e47']
for y,sizes,label in [(2.3,[2,2,2],'$N=2r+1$'),(.95,[3,2,2],'$N=2r+2$')]:
    ax.text(0,y+.87,label,fontsize=10)
    x=0
    for i,k in enumerate(sizes):
        width=k*.75
        ax.add_patch(Rectangle((x,y),width,.65,facecolor=colors[i],alpha=.85,edgecolor='white',linewidth=1.5))
        ax.text(x+width/2,y+.325,f'$U_{{{i+1}}}$\n{k}',ha='center',va='center',color='white',fontsize=9)
        x+=width
    ax.add_patch(Rectangle((x,y),.75,.65,facecolor='#4a4a4a',edgecolor='white',linewidth=1.5))
    ax.text(x+.375,y+.325,'$W$\n1',ha='center',va='center',color='white',fontsize=9)
    ax.text(0,y-.18,'circle, circle, circle' if sizes[0]==2 else '2-sphere, circle, circle',fontsize=9,color='#343434')
ax2=fig.add_axes([.58,.2,.39,.66]); ax2.set_xlim(0,1.02);ax2.set_ylim(.85,2.18);ax2.set_yticks([1,1.5,2]);ax2.set_xticks([0,1/3,1/math.sqrt(5),1],['0','$1/3$','$1/\\sqrt{5}$','1'])
ax2.set_xlabel('$\\alpha$');ax2.set_ylabel('$\\lambda_{r,\\alpha}$')
ax2.grid(axis='y',color='#d9d9d9',linewidth=.6)
a=1/3;b=1/math.sqrt(5)
# plot open endpoints explicitly, dots mark included boundaries
blue='#225b80'; red='#b75d35'
for x0,x1,y in [(0,a,2),(a,1,1)]:ax2.plot([x0,x1],[y,y],color=blue,lw=2.1,solid_capstyle='butt')
ax2.plot([a],[1.5],'o',color=blue,ms=5,zorder=6)
for x,y in [(a,2),(a,1)]:ax2.plot([x],[y],'o',mfc='white',mec=blue,ms=5,zorder=6)
# slightly transparent dashes separate coincident segments (not shifted)
for x0,x1,y in [(0,a,2),(a,b,1.5),(b,1,1)]:ax2.plot([x0,x1],[y,y],color=red,lw=2.1,linestyle=(0,(3,3)),solid_capstyle='butt')
ax2.plot([a,b],[1.5,1],'s',mfc=red,mec=red,ms=4,zorder=7)
ax2.plot([b],[1.5],'s',mfc='white',mec=red,ms=4,zorder=7)
# legend handles independent of hidden coincident segments
ax2.plot([],[],color=blue,lw=2,label='$r\\geq3$')
ax2.plot([],[],color=red,lw=2,ls='--',label='$r=2$')
ax2.legend(loc='upper right',frameon=False,fontsize=9)
for k in ['top','right']:ax2.spines[k].set_visible(False)
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=180)
