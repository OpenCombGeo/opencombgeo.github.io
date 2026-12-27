"""Illustrative diagram of a tree cut and matched ports, not an optimal-tree certificate."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
import numpy as np
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
blue='#174e75';green='#168065';orange='#cc7233';dark='#23303a'
# An abstract embedded tree, with three crossings of a rectangle.
P={'A':(-1.3,-.25),'B':(-.8,1.02),'C':(.12,.95),'D':(.66,-.95),'E':(2.35,.90),'F':(2.35,.11),'G':(1.95,-1.02),
   'u':(-.55,.18),'v':(.28,.28),'w':(.20,-.35),'x':(1.5,.4),'y':(.51,.02)}
edges=[('A','u'),('B','u'),('u','v'),('C','v'),('v','y'),('D','w'),('y','x'),('E','x'),('F','x'),('w','y'),('G','w')]
# Schematic only; purely shows matching.
# Use two crossings of right face plus a terminal edge crossing at the left face.
# Compute each crossing with the vertical rectangle sides.
xl=-1.05; xr=1.02; yt=1.18;yb=-1.18
ports={}; cut_edges=[]
for i,j in edges:
    a,b=np.array(P[i]),np.array(P[j]); ts=[]
    if b[0]!=a[0]:
        for c in (xl,xr):
            t=(c-a[0])/(b[0]-a[0])
            if 0<t<1 and yb < (a+t*(b-a))[1] < yt:ts.append(t)
    arr=[(0,a)]+[(t,a+t*(b-a)) for t in sorted(ts)]+[(1,b)]
    for t,z in arr[1:-1]:
        key=tuple(z); ports[key]=len(ports)+1
    for (_,z),(_,zz) in zip(arr[:-1],arr[1:]):
        mid=(z+zz)/2; ins=xl<mid[0]<xr and yb<mid[1]<yt
        cut_edges.append((z,zz,ins))
fig,axs=plt.subplots(1,2,figsize=(10.2,3.8),gridspec_kw={'width_ratios':[1.05,1]},layout='constrained')
ax=axs[0]; ax.add_patch(Polygon([(xl,yb),(xr,yb),(xr,yt),(xl,yt)],closed=True,facecolor='#e7f3ed',edgecolor=green,linewidth=1.5,linestyle='--'))
for i,j in edges:
    a,b=P[i],P[j];ax.plot([a[0],b[0]],[a[1],b[1]],color=dark,lw=1.8,zorder=2)
for name,z in P.items():
    if name.isupper(): ax.scatter(*z,s=44,color=blue,zorder=3)
    else: ax.scatter(*z,s=12,color=dark,zorder=3)
for (x,y),j in ports.items():
    ax.scatter(x,y,s=47,marker='D',color=orange,edgecolor='white',linewidth=.5,zorder=5)
    ax.annotate(str(j),(x,y),xytext=(0,12 if j!=3 else -17),textcoords='offset points',ha='center',color=orange,weight='bold',zorder=6)
ax.text(.0,1.27,'auxiliary ball',ha='center',color=green,weight='bold');ax.set_title('(a) Terminal split and crossings',fontsize=12,weight='medium')
ax.set_xlim(-1.7,2.7);ax.set_ylim(-1.5,1.52);ax.set_aspect('equal');ax.axis('off')
# Show separate pieces with inner child on left, outside forest on right, abstract translations.
ax=axs[1]
# Renormalize inside portion coordinates to left of dividing line; exterior left sliver placed above exterior right tree.
shift_in=np.array([-2.05,0]);shift_right=np.array([.50,0]);shift_left=np.array([2.35,1.15])
def trans(z,ins):
    if ins:return z+shift_in
    return z+(shift_left if z[0] < -1.02 else shift_right)
for z,zz,ins in cut_edges:
    # choose entire edge shift by midpoint, including a port exactly on boundary
    mid=(z+zz)/2;shift=shift_in if ins else shift_left if mid[0]<xl else shift_right
    a=z+shift;b=zz+shift
    ax.plot([a[0],b[0]],[a[1],b[1]],color=green if ins else dark,lw=1.9,zorder=2)
for name,z in P.items():
    z=np.array(z);ins=xl<z[0]<xr
    t=trans(z,ins)
    ax.scatter(*t,s=44 if name.isupper() else 12,color=blue if name.isupper() else dark,zorder=3)
for (x,y),j in ports.items():
    v=np.array([x,y]);shifts=[shift_in,shift_left if x==xl else shift_right]
    for shift in shifts:
        t=v+shift;ax.scatter(*t,s=47,marker='D',color=orange,edgecolor='white',linewidth=.5,zorder=5)
        ax.annotate(str(j),t,xytext=(0,-17 if j==3 or (j==1 and np.array_equal(shift,shift_left)) else 12),textcoords='offset points',ha='center',color=orange,weight='bold')
ax.axvline(-.35,color='#a3a8aa',lw=1,ls=':');ax.text(-2.2,1.33,'inside child',ha='center',color=green,weight='bold');ax.text(1.65,1.33,'outside child',ha='center',color=dark,weight='bold')
ax.set_xlim(-3.5,3.1);ax.set_ylim(-1.5,1.52);ax.set_aspect('equal');ax.axis('off');ax.set_title('(b) Two forests with matched ports',fontsize=12,weight='medium')
legend=[Line2D([0],[0],marker='o',color='none',markerfacecolor=blue,markeredgecolor=blue,label='original terminal',markersize=7),Line2D([0],[0],marker='D',color='none',markerfacecolor=orange,markeredgecolor=orange,label='new port',markersize=7)]
fig.legend(handles=legend,loc='outside lower center',ncols=2,frameon=False)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
