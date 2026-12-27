"""Illustrate the two exact lower constructions in the upper-bound theorem."""
from pathlib import Path
import itertools
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(__file__).with_name('figure-1.png')
fig,axs=plt.subplots(1,2,figsize=(10,3.8),dpi=220,layout='constrained')
ax=axs[0];starts=np.array([0.,.10,.20]);apex=np.array([.36,.50,.64,.78]);colors=['#255b8d','#2d806d','#b06c3d']
ax.plot([-.1,1.3],[0,0],color='#b0b8b8',lw=1);ax.plot([-.1,1.3],[1,1],color='#b0b8b8',lw=1)
for i,a in enumerate(starts):
 ax.plot([a,a+1],[0,0],color=colors[i],lw=3,alpha=.72,zorder=3)
 b=apex[i+1];ax.plot([a,b,a+1],[0,1,0],color=colors[i],ls='--',lw=1.2,alpha=.88)
 ax.scatter([a,a+1],[0,0],c=colors[i],s=28,zorder=10)
ax.scatter(apex,np.ones(len(apex)),s=29,c='#303f49',zorder=10)
assert all(max(abs(a-b),1)==1 and max(abs(a+1-b),1)==1 for a,b in itertools.product(starts,apex))
ax.set_aspect('equal');ax.set_xlim(-.12,1.32);ax.set_ylim(-.19,1.19);ax.set_title('Long-facet construction',fontsize=12,color='#253b3a');ax.set_xlabel('10 points, 12 indicated-family triangles',fontsize=10,color='#394b50',labelpad=7)
ax=axs[1]; eps=np.array([-.052,0,.052]); aa=eps; bb=-.6+eps; cc=-1+eps
X=lambda a,c:np.array([a+c+1,-c-1]);Y=lambda a,b:np.array([-b,a+b+1]);Z=lambda b,c:np.array([-b-1,-c]);A=np.array([X(a,c) for a,c in itertools.product(aa,cc)]);B=np.array([Y(a,b) for a,b in itertools.product(aa,bb)]);C=np.array([Z(b,c) for b,c in itertools.product(bb,cc)])
norm=lambda v:max(abs(v[0]),abs(v[1]),abs(v[0]+v[1]))
for a,b,c in itertools.product(aa,bb,cc):
 pts=[X(a,c),Y(a,b),Z(b,c)];assert all(np.isclose(norm(p-q),1) for p,q in itertools.combinations(pts,2))
for P,col in zip([A,B,C],colors):ax.scatter(P[:,0],P[:,1],s=24,c=col,zorder=10)
T=np.array([X(aa[1],cc[1]),Y(aa[1],bb[1]),Z(bb[1],cc[1]),X(aa[1],cc[1])]);ax.plot(T[:,0],T[:,1],color='#536974',ls='--',lw=1.2)
for p,name in zip(T[:3],['$x(a,c)$','$y(a,b)$','$z(b,c)$']):ax.annotate(name,p,xytext=(0,12 if name[1]=='z' else -24),textcoords='offset points',ha='center',fontsize=10,color='#263d44')
ax.set_aspect('equal');ax.set_xlim(-.63,.88);ax.set_ylim(-.24,1.27);ax.set_title('Three-coordinate construction',fontsize=12,color='#253b3a');ax.set_xlabel('27 points, 27 parameter triples',fontsize=10,color='#394b50',labelpad=7)
for ax in axs:
 ax.set_xticks([]);ax.set_yticks([])
 for spine in ax.spines.values():spine.set_visible(False)
fig.savefig(out,dpi=220,bbox_inches='tight',pad_inches=.08,facecolor='white')
