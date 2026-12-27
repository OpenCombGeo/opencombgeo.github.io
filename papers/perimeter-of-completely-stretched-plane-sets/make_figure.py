"""Reproduce the two analytic diagrams in paper.pdf; no external data."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

D=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif',
                     'font.size':10,'pdf.fonttype':42,'ps.fonttype':42})
def e(theta): return np.array([np.cos(theta),np.sin(theta)])
def ed(degrees): return e(np.deg2rad(degrees))
def cycle(a): return np.vstack([a,a[0]])
ink='#184f50'; pale='#e6efeb'; rust='#a65535'; dark='#172f31'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.52),gridspec_kw={'wspace':.23})
for ax in axs: ax.set_aspect('equal'); ax.axis('off')
ax=axs[0]
g=np.deg2rad(22); a=np.cos(g); c=1/(16*a**3); b=3*(4*a*a-1)/(16*a**3)
phi=np.linspace(-np.pi,np.pi,1801); S=.5-c*np.cos(3*phi); ds=3*c*np.sin(3*phi)
for j in range(3):
 t=2*np.pi*j/3; x=np.angle(np.exp(1j*(phi-(np.pi+t))))
 inside=np.abs(x)<=g
 S[inside]=-b*np.cos(phi[inside]-t); ds[inside]=b*np.sin(phi[inside]-t)
p=(e(phi)*S+np.array([-np.sin(phi),np.cos(phi)])*ds).T
# Each replaced normal interval parametrizes just one boundary point.
# Drop its coincident samples to avoid spurious line joins in vector viewers.
p=p[np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>1.e-9]]
ax.fill(*p.T,facecolor=pale,edgecolor=ink,lw=1.35,joinstyle='round')
V=np.vstack([[-b,0],e(-g)-[b,0],e(g)-[b,0]])
ax.fill(*V.T,color='#e9cfaf',alpha=.6); ax.plot(*cycle(V).T,color=rust,lw=1.2)
ax.scatter(*V.T,s=17,color=rust,edgecolor='white',linewidth=.45,zorder=3)
ax.annotate(r'$-b e_0$',V[0],xytext=(-3,9),textcoords='offset points',ha='right',color=dark)
ax.annotate(r'$e_{\gamma}-b e_0$',V[2],xytext=(7,4),textcoords='offset points',ha='left',color=dark)
ax.annotate(r'$e_{-\gamma}-b e_0$',V[1],xytext=(7,-9),textcoords='offset points',ha='left',color=dark)
ax.set(xlim=(-.88,.86),ylim=(-.76,.76))
ax=axs[1]
theta=np.linspace(0,2*np.pi,550)
ax.plot(*e(theta),color='#657877',lw=.95)
s,t,v,u=ed(150),ed(200),ed(160),ed(210)
V=np.vstack([-s,-t,v-t,v,u])
ax.fill(*V.T,color=pale);ax.plot(*cycle(V).T,color=ink,lw=1.35)
ax.scatter(*V.T,s=16,color=ink,edgecolor='white',linewidth=.4,zorder=4)
ax.scatter(*(v-t),s=23,color=rust,edgecolor='white',linewidth=.4,zorder=5)
for w,lab,ox,oy in [(-s,r'$-s$',9,-5),(-t,r'$-t$',8,2),(v-t,r'$v-t$',2,-14),(v,r'$v$',-9,3),(u,r'$u$',-9,-6)]:
 ax.annotate(lab,w,xytext=(ox,oy),textcoords='offset points',ha='center',color=dark)
ax.set(xlim=(-1.29,1.3),ylim=(-1.23,1.23))
for ax,label in zip(axs,('A.  The support majorant','B.  The combined polygon')):
 ax.set_title(label,fontsize=10,color=dark,pad=1)
fig.subplots_adjust(left=.025,right=.975,bottom=.01,top=.88)
for name in ['figure-1.pdf','figure-1.png']:
 fig.savefig(D/name,dpi=240,bbox_inches='tight',pad_inches=.05,metadata={'Title':'An active triangle and a polygon formed from two triples'})
