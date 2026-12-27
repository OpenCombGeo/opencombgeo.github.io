from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).parent
fig,axs=plt.subplots(1,2,figsize=(8,3.2))
src=np.array([[-1.2,-1.0],[.5,1.3],[1.8,-.4],[-1.4,1.6]])
ax=axs[0]
for q in src:
    ax.axhline(q[1],color='#aab7bf',lw=.8,ls=':')
    ax.axvline(q[0],color='#aab7bf',lw=.8,ls=':')
for i,q in enumerate(src):
    for r in src[:i]:
        vec=r-q
        t=np.array([-15,15])
        xy=q+t[:,None]*vec
        ax.plot(xy[:,0],xy[:,1],color='#aab7bf',lw=.8)
ax.scatter(src[:,0],src[:,1],c='#233e50',s=30,zorder=4)
for i,(x,y) in enumerate(src):
    ax.annotate(f'$p_{i+1}$',(x,y),xytext=(4,4),textcoords='offset points',fontsize=10)
target=np.array([2.35,2.1])
ax.plot([src[0,0],target[0]],[src[0,1],target[1]],color='#b23f3d',lw=2,zorder=3)
ax.annotate('source ray',(.7,.75),xytext=(-52,6),textcoords='offset points',fontsize=9,color='#b23f3d')
ax.set(xlim=(-2.2,2.7),ylim=(-1.8,2.6),aspect='equal',title='Chamber lines')
ax.set_xticks([]);ax.set_yticks([])
ax=axs[1]
F=np.array([[0,0],[1.8,0],[2.25,2.3],[.2,2.4]])
FF=np.array([[1.8,0],[3.6,.15],[3.65,2.35],[2.25,2.3]])
ax.add_patch(Polygon(F,closed=True,facecolor='#e6f0f3',edgecolor='#8399a2'))
ax.add_patch(Polygon(FF,closed=True,facecolor='#f4ede3',edgecolor='#9b8c76'))
c=np.array([.92,1.13]);d=np.array([2.94,1.32]);q=.53*F[1]+.47*F[2]
A=np.stack([c,q,d])
ax.plot(A[:,0],A[:,1],color='#246386',lw=1.8)
for center,leaves in [(c,[(.45,.42),(.55,1.92),(1.5,1.7)]),(d,[(2.7,.58),(3.35,1.85)])]:
    for pt in leaves:
        ax.plot([center[0],pt[0]],[center[1],pt[1]],color='#53606a',lw=1.25)
        ax.scatter(*pt,c='#53606a',s=24,zorder=4)
ax.scatter([c[0],d[0]],[c[1],d[1]],c='#246386',s=48,zorder=4)
ax.scatter(*q,s=33,facecolors='white',edgecolors='#b23f3d',zorder=5)
ax.annotate('port',q,xytext=(-7,12),textcoords='offset points',fontsize=9,color='#b23f3d')
ax.annotate('face center',c,xytext=(-10,-17),textcoords='offset points',fontsize=9)
for t in [.37,.69]:
    x=(1-t)*c+t*q
    ax.scatter(*x,c='#246386',s=17,zorder=5)
ax.set(xlim=(-.25,3.9),ylim=(-.24,2.6),aspect='equal',title='Local dual and net leaves')
ax.axis('off')
for a in axs:a.title.set_fontsize(11)
fig.tight_layout(pad=.7)
for ext in ('pdf','png'):fig.savefig(p/f'figure-1.{ext}',dpi=180,bbox_inches='tight',facecolor='white')

