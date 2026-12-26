from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch
import numpy as np

ROOT = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,
                     'pdf.fonttype':42,'savefig.facecolor':'white'})
fig,(ax,bx)=plt.subplots(1,2,figsize=(8.0,2.7),gridspec_kw={'width_ratios':[1.28,1]})
ink='#25343a'
blue='#275c87'
orange='#b5652b'
gray='#a8b1b8'
a=np.array([math.cos(math.radians(20)),math.sin(math.radians(20))])
b=np.array([math.cos(math.radians(10)),-math.sin(math.radians(10))])

def corners(L):
    L=np.array(L)
    return L,L+b,L+a+b,L+a

def arrow(ax,p,q,color=ink,lw=1.1):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=9,
                                 linewidth=lw,color=color,shrinkA=0,shrinkB=0,zorder=4))

def hit(u,v,y):
    return u+(v-u)*((y-u[1])/(v[1]-u[1]))

L,B,R,A=corners((.15,1.0))
L2,B2,R2,A2=corners((2.85,.94))
for poly in ((L,B,R,A),(L2,B2,R2,A2)):
    ax.add_patch(Polygon(poly,closed=True,facecolor='#f4f6f7',edgecolor=ink,lw=1.3))
    for p in poly: ax.plot(*p,'o',color=ink,ms=3,zorder=5)
p=hit(L2,A2,R[1]);q=hit(B,R,L2[1])
# First-hit segments have distinct heights.
arrow(ax,R,p,blue,1.5)
arrow(ax,q,L2,orange,1.5)
ax.plot(*p,'o',ms=5,mfc='white',mec=blue,mew=1.3,zorder=6)
ax.plot(*q,'o',ms=5,mfc='white',mec=orange,mew=1.3,zorder=6)
ax.annotate('sink',R,xytext=(R[0]-.03,R[1]+.5),ha='right',va='center',
            arrowprops=dict(arrowstyle='-',color=gray,lw=.8),color=blue)
ax.annotate('source',L2,xytext=(L2[0]+.08,L2[1]-.46),ha='left',va='center',
            arrowprops=dict(arrowstyle='-',color=gray,lw=.8),color=orange)
ax.annotate('new vertex',p,xytext=(p[0]+.35,p[1]+.5),ha='left',va='center',
            arrowprops=dict(arrowstyle='-',color=gray,lw=.8),color=ink)
ax.plot([q[0],q[0]-.3],[q[1],q[1]-.45],color=gray,lw=.8)
ax.text(q[0]-.33,q[1]-.47,'new vertex',ha='right',va='center',color=ink)
ax.set(xlim=(-.05,4.95),ylim=(.25,1.98),aspect='equal')
ax.set_title('(a) First-hit augmentation',fontsize=10,pad=3,color=ink)
ax.axis('off')

l,c,r,d=corners((.15,1.0))
scale=1.45
l,c,r,d=(scale*np.array(v) for v in (l,c,r,d))
bx.add_patch(Polygon((l,c,r,d),closed=True,facecolor='#f5f7f8',edgecolor='none'))
for u,v,cl in [(l,c,orange),(c,r,blue),(l,d,blue),(d,r,orange)]:
    bx.plot([u[0],v[0]],[u[1],v[1]],color=cl,lw=2.6,solid_capstyle='round')
    arrow(bx,.47*u+.53*v,.23*u+.77*v,cl,1.25)
cen=(l+r)/2
for x,y,cl in [((c+r)/2,(l+d)/2,blue),((l+c)/2,(d+r)/2,orange)]:
    bx.plot([x[0],y[0]],[x[1],y[1]],color=cl,lw=1.4,ls='--',zorder=3)
    bx.plot(x[0],x[1],'o',color=cl,ms=4,zorder=5)
    bx.plot(y[0],y[1],'o',color=cl,ms=4,zorder=5)
for u in (l,c,r,d): bx.plot(*u,'o',color=ink,ms=3,zorder=5)
bx.text((c[0]+l[0])/2,c[1]-.43,'lower path',ha='center',color=ink)
bx.text((d[0]+r[0])/2,d[1]+.27,'upper path',ha='center',color=ink)
bx.set(xlim=(-.08,3.35),ylim=(.6,2.55),aspect='equal')
bx.set_title('(b) One sweep step',fontsize=10,pad=3,color=ink)
bx.axis('off')
fig.subplots_adjust(left=.025,right=.985,bottom=.02,top=.88,wspace=.10)
fig.savefig(ROOT/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(ROOT/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
