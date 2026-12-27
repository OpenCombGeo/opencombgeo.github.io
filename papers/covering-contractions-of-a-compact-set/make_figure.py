"""Generate both figure formats, from the coordinates printed in the paper."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42,'ps.fonttype':42})
here=Path(__file__).resolve().parent
dark='#164b4d'; warm='#a94e31'; grey='#738083'
def uv(t):
    return np.stack((np.cos(t),np.sin(t)),axis=-1)
def line(ax,pts,**kw):
    pts=np.asarray(pts);ax.plot(pts[:,0],pts[:,1],**kw)
fig,(ax,bx)=plt.subplots(1,2,figsize=(6.1,2.1),gridspec_kw={'wspace':.23})
for c in (ax,bx):c.set_aspect('equal');c.axis('off')
R=1.;r=.75;L=.5;b=np.array([L,0.]);a=np.arccos((R-r)/L)
big=R*uv(np.linspace(a,2*np.pi-a,271));small=b+r*uv(np.linspace(-a,a,161))
bd=np.vstack([big,small]);ax.fill(*bd.T,color='#e7efec')
line(ax,big,c=dark,lw=1.6);line(ax,small,c=dark,lw=1.6)
for C in [[big[0],small[-1]],[big[-1],small[0]]]:line(ax,C,c=warm,lw=2.3);ax.scatter(*np.asarray(C).T,s=10,c=warm,zorder=4)
line(ax,R*uv(np.linspace(-a,a,161)),c=grey,lw=.85,ls=(0,(3,3)),zorder=2)
line(ax,b+r*uv(np.linspace(a,2*np.pi-a,271)),c=grey,lw=.85,ls=(0,(3,3)),zorder=2)
line(ax,[np.zeros(2),b],c=grey,lw=.9)
for o,r0 in [(np.zeros(2),R),(b,r)]:line(ax,[o,o+r0*uv(a)],c=grey,lw=.75,ls=(0,(3,2)))
ax.scatter([0,L],[0,0],c=dark,s=12);ax.annotate('$0$',(0,0),xytext=(-8,-12),textcoords='offset points');ax.annotate('$b$',b,xytext=(2,-12),textcoords='offset points')
ax.set_xlim(-1.12,1.39);ax.set_ylim(-1.14,1.16)
P=np.array([[0,0],[2,1],[4,0],[6,4]])
bx.fill(*P.T,c='#e7efec');line(bx,np.vstack([P,P[:1]]),c=dark,lw=1.6);bx.scatter(*P.T,s=14,c=dark)
for j,(v,off) in enumerate(zip(P, [(-14,-4),(-4,-15),(1,-14),(4,1)])):bx.annotate(f'$v_{j}$',v,xytext=off,textcoords='offset points')
for j,(v,w) in enumerate(zip(P,np.roll(P,-1,axis=0))):
 mid=(v+w)/2; z=w-v; normal=np.array([z[1],-z[0]],float)/np.linalg.norm(z)
 bx.annotate('',xytext=mid,xy=mid+normal*.53,arrowprops=dict(arrowstyle='-|>',mutation_scale=9,lw=.85,color=warm))
bx.set_ylim(-.86,4.62);bx.set_xlim(-.60,6.65)
for ext in ('pdf','png'):fig.savefig(here/('figure-1.'+ext),bbox_inches='tight',pad_inches=.05,dpi=240)
