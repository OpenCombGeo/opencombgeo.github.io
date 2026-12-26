"""Illustrate a sharp complete-graph partition and exact covering minima."""
from pathlib import Path
import itertools
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none'})
teal='#004646'; rust='#a55723'; gray='#9aa8a8'; navy='#314f75'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.7),layout='constrained')
ax=axs[0]
# K_6 split into block sizes 4,1,1. Every interblock edge is shown.
pos=np.array([[-.95,-.35],[-.95,.35],[-.35,.35],[-.35,-.35],[.72,.53],[.72,-.53]])
block=[0,0,0,0,1,2]
for j,(center,width,height) in enumerate([((-.65,0),1.08,1.14),((.72,.53),.52,.52),((.72,-.53),.52,.52)]):
    ax.add_patch(Ellipse(center,width,height,facecolor='#e7efef',edgecolor=teal,lw=1,alpha=.60,zorder=0))
for i,j in itertools.combinations(range(6),2):
    same=block[i]==block[j]
    ax.plot(pos[[i,j],0],pos[[i,j],1],color=gray if same else teal,
            alpha=.65 if same else .78,lw=.8 if same else 1.15,zorder=1)
ax.scatter(pos[:,0],pos[:,1],s=68,color=teal,edgecolor='white',linewidth=.6,zorder=3)
for i,(x,y) in enumerate(pos):
    ax.text(x,y+.13,str(i+1),ha='center',va='center',fontsize=8,color='#213333',zorder=4)
ax.text(-.65,-.79,'4 vertices',ha='center',fontsize=9)
ax.text(.72,-.92,'1 + 1 vertices',ha='center',fontsize=9)
ax.set(xlim=(-1.32,1.11),ylim=(-1.03,1.05),aspect='equal')
ax.axis('off');ax.set_title(r'$K_6$: three blocks, nine crossing edges',fontsize=10)
ax=axs[1]
k=np.arange(1,6,dtype=float)
ax.plot(k,2/(12-k-1),'-o',color=teal,lw=2,ms=4,label=r'Complete graph $K_6$')
ax.plot(k,k/(k+1),'-s',color=rust,lw=2,ms=4,label=r'Cycle $C_6$')
ax.plot(k,np.ones_like(k),'-^',color=navy,lw=2,ms=4,label='Tree')
ax.set(xlim=(.8,5.2),ylim=(.1,1.07),xticks=[1,2,3,4,5],xlabel=r'Covering minimum index $k$',ylabel=r'$\mu_k$')
ax.grid(axis='y',color='#dce5e5',linewidth=.65)
ax.spines[['top','right']].set_visible(False)
ax.legend(frameon=False,loc='center right',fontsize=8)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)

