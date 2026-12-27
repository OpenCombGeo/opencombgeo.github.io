import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from matplotlib.path import Path
from matplotlib.patches import PathPatch
fig,axs=plt.subplots(1,2,figsize=(8,3.0),layout='constrained')
ax=axs[0]
L=.97; H=.67
for cx,color in [(-.56,'#24577b'),(.56,'#27786e')]:
    ax.add_patch(Ellipse((cx,0),2*L,2*H,facecolor=color,edgecolor=color,alpha=.16,lw=1.6))
    ax.add_patch(Ellipse((cx,0),2*L,2*H,fill=False,edgecolor=color,lw=1.6))
x=np.linspace(-L+.56,L-.56,250)
y=H*np.sqrt(np.maximum(0,1-((np.abs(x)+.56)/L)**2))
ax.fill_between(x,-y,y,color='#647e89',alpha=.38)
ax.scatter([-.56,.56],[0,0],s=16,color='#1f2c38',zorder=4)
ax.annotate('',xy=(.56,-.88),xytext=(-.56,-.88),arrowprops=dict(arrowstyle='<->',color='#374151',lw=1))
ax.text(0,-1.02,'$h$',ha='center',va='center',fontsize=11)
ax.text(-1.07,.72,'$-K$',ha='center',color='#24577b',fontsize=11)
ax.text(1.07,.72,'$h-K$',ha='center',color='#27786e',fontsize=11)
ax.text(0,.15,'overlap',ha='center',fontsize=9)
ax.set(xlim=(-1.65,1.65),ylim=(-1.18,1.08),aspect='equal');ax.axis('off')
ax=axs[1]
a=1.30;b=.88
ax.add_patch(Ellipse((0,0),2*a,2*b,facecolor='#e9f1f3',edgecolor='#24577b',lw=1.5))
angles=np.array([.25,2.38,4.27]); points=np.column_stack([a*np.cos(angles),b*np.sin(angles)])
ax.scatter(points[:,0],points[:,1],s=34,c='#146d65',zorder=5,label='Boundary contacts')
for x,y in points:
    v=np.array([x/a**2,y/b**2]);v=.35*v/np.linalg.norm(v)
    ax.annotate('',xy=(x+v[0],y+v[1]),xytext=(x,y),arrowprops=dict(arrowstyle='->',color='#146d65',lw=1.1))
ax.scatter([-.3,.38],[.28,-.35],s=27,c='#9a6223',zorder=5,label='Interior centers')
ax.scatter([0],[0],s=22,c='#202935',marker='+',zorder=5)
ax.text(.05,.09,'$z$',fontsize=10)
ax.text(.62,.42,'$z+rL$',fontsize=10,color='#24577b')
ax.set(xlim=(-1.75,1.75),ylim=(-1.3,1.15),aspect='equal');ax.axis('off')
ax.legend(loc='lower center',ncols=2,fontsize=8,frameon=False,bbox_to_anchor=(.5,-.05))
for ax,l in zip(axs,['(a)','(b)']):ax.text(.01,.96,l,transform=ax.transAxes,ha='left',va='top',fontsize=11)
fig.savefig('figure-1.pdf',bbox_inches='tight')
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight')
