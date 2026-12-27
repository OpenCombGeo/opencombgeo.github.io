"""Draw the exact example in Figure 1; numbers are rational inputs, not evidence for the proof."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Polygon
from fractions import Fraction as F
out=Path(__file__).resolve().parent
A,B,C=F(7,5),F(1),F(6,5); ell,a,t=F(29,20),F(13,20),F(4,5); p=ell+t

def clip(poly, v, b):
    g=lambda xy:v[0]*xy[0]+v[1]*xy[1]-b
    r=[]
    for i,pt in enumerate(poly):
        u=poly[i-1]; f,h=g(u),g(pt)
        if (f>0)!=(h>0):
            c=f/(f-h);r.append((u[0]+c*(pt[0]-u[0]),u[1]+c*(pt[1]-u[1])))
        if h<=0:r.append(pt)
    return r

def cut(poly,V):
    for v,b in V:poly=clip(poly,v,b)
    return poly
rect=[(F(0),F(0)),((1+a)*B,F(0)),((1+a)*B,(1+a)*C),(F(0),(1+a)*C)]
Q=cut(rect,[((1,1),p-a*A),((-1,-1),A-p)])
# Break ties by the order of the proof's boxes on this example.
bottom=cut(Q,[((0,1),a*C),((1,0),a*B)])
first=cut(Q,[((1,0),B),((0,-1),-a*C)])
second=cut(Q,[((-1,0),-a*B),((0,1),C)])
fig,axs=plt.subplots(1,2,figsize=(7.1,2.38));fig.subplots_adjust(left=.06,right=.87,wspace=.31,bottom=.15,top=.89)
for i,ax in enumerate(axs):
    ax.set_aspect('equal');ax.set(xlim=(-.05,1.56),ylim=(-.05,1.47));ax.spines[['top','right']].set_visible(False);ax.set_xticks([]);ax.set_yticks([]);ax.text(1.0,-.013,'$y$',transform=ax.transAxes);ax.text(-.06,.98,'$z$',transform=ax.transAxes)
    if i==0:ax.add_patch(Polygon(Q,closed=True,facecolor='#e0e5e5',edgecolor='none'))
    else:
        for poly,col in [(second,'#b4d2cc'),(first,'#bad0e4'),(bottom,'#e6c997')]:
            if poly:ax.add_patch(Polygon(poly,closed=True,facecolor=col,edgecolor='none'))
    ax.add_patch(Polygon(Q,closed=True,edgecolor='#1d3232',facecolor='none',lw=1.5));ax.axvline(float(a*B),color='#4f5858',lw=.8,ls='--');ax.axhline(float(a*C),color='#4f5858',lw=.8,ls='--');ax.text(float(a*B)-.03,-.12,'$aB$',ha='center',fontsize=9);ax.text(-.09,float(a*C),'$aC$',ha='right',va='center',fontsize=9)
axs[0].set_title('Thin section',fontsize=10);axs[1].set_title('Three covering translates',fontsize=10)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
