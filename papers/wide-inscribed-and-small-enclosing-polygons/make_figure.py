"""Two hexagons in the disk normalization used in the paper. No search is needed."""
from pathlib import Path
from math import pi, sin, cos, tan, sqrt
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
def closed(a):
    return np.concatenate([a,a[:1]])
fig,axes=plt.subplots(1,2,figsize=(6.55,2.50),gridspec_kw={'wspace':.23})
for ax in axes:
    ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.33,1.40); ax.set_ylim(-1.29,1.34)
    line(ax,uv(np.linspace(0,2*pi,401)),color=grey,lw=.85)
# The unique maximum solves sin(b)=5 sin(5b); elementary expression for cos(2b).
b=.5*np.arccos((sqrt(145)-5)/20); eta=pi-5*b
X=uv(2*b*np.arange(-2,3)); Z=uv(pi); poly=np.vstack([X,Z])
ax=axes[0]
ax.fill(*closed(poly).T,color='#e4efea',zorder=-1)
line(ax,X,color=dark,lw=1.8)
line(ax,[X[-1],Z,X[0]],color=warm,lw=1.25)
line(ax,uv(np.linspace(pi-(b-eta),pi+(b-eta),100)),color=warm,lw=3,solid_capstyle='round')
ax.scatter(*X.T,color=dark,s=16,zorder=5);ax.scatter(*Z,color=warm,s=19,zorder=5)
Q=X[0]; foot=Q+(cos(b)+cos(eta))*uv(b)
line(ax,[Q,foot],color=dark,lw=.95,ls=(0,(4,2)))
ax.annotate('$w$',(Q+foot)/2,xytext=(-10,5),textcoords='offset points',color=dark)
for point,txt,off in [(Z,'z',(-14,0)),(X[2],'U',(6,-1)),(X[-1],'A',(-4,7)),(X[0],'C',(-6,-13))]:
    ax.annotate('$'+txt+'$',point,xytext=off,textcoords='offset points',color=warm if txt=='z' else dark)
ax=axes[1]; a=pi/6; th=2*a*np.arange(6); s=np.cos(th)
d=(np.roll(s,-1)-s)/2;f=(np.roll(s,-1)+s)/2
Q=((1+2*tan(a)**2)*d**2-f**2)/2
c=(np.mean(Q[:3])-Q[:3])/tan(a)
bb=np.tile(np.r_[0,np.cumsum(2*c[:-1])],2);t=.18
def tangent_vertices(angles):
    nex=np.r_[angles[1:],angles[0]+2*pi]
    return uv((angles+nex)/2)/np.cos((nex-angles)/2)[:,None]
old=tangent_vertices(th);new=tangent_vertices(th+t*s+t*t*bb)
ax.fill(*closed(new).T,color='#ecf2ee',zorder=-2)
line(ax,closed(old),color=grey,lw=1,ls=(0,(4,2)))
line(ax,closed(new),color=dark,lw=1.7)
for j in range(3): line(ax,new[[j,j+3]],color=warm,lw=.8,alpha=.86)
ax.scatter(*new.T,c=dark,s=11,zorder=4)
for ext in ('pdf','png'):fig.savefig(here/('figure-1.'+ext),bbox_inches='tight',pad_inches=.05,dpi=220)

