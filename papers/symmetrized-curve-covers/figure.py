"""Draw the sharp triangle in its p-ball and the universal comparison factor."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
D='#004646'; edge='#65827e'; orange='#b16b35'
fig,axs=plt.subplots(1,2,figsize=(8.0,3.2),gridspec_kw={'width_ratios':[1,1.3]})
ax=axs[0]
c=np.array([1/3,2/3]); h=2/3*np.array([[1,0],[1,1],[0,1],[-1,0],[-1,-1],[0,-1]])+c
ax.add_patch(Polygon(h,closed=True,facecolor='#e5f0ed',edgecolor=edge,lw=1.5))
tri=np.array([[0,0],[1,1],[0,1]])
ax.add_patch(Polygon(tri,closed=True,facecolor='#f4ddc6',edgecolor=orange,lw=2,alpha=.9))
for x,y in tri: ax.plot(x,y,'o',color=orange,ms=4)
ax.plot(*c,'o',color=D,ms=4); ax.annotate(r'$c=(1/3,2/3)$',c,xytext=(.18,.48),ha='left',va='top',color=D)
for i,j,lab,off in [(0,1,'$(0,0)$',(-.05,-.10)),(1,0,'$(1,1)$',(.05,.01)),(2,0,'$(0,1)$',(-.03,.08))]:
    ax.text(tri[i,0]+off[0],tri[i,1]+off[1],lab,ha='left' if i==1 else 'right',va='center',color=orange,fontsize=9)
ax.set_aspect('equal'); ax.set_xlim(-.48,1.3); ax.set_ylim(-.19,1.40); ax.axis('off'); ax.set_title('Sharp triangle',color=D)
ax=axs[1]; t=np.linspace(-1,1,601); mu=np.minimum(1,3*(3-np.abs(t))/8)
ax.axvspan(-1/3,1/3,color='#e5f0ed'); ax.plot(t,mu,color=D,lw=2.2); ax.scatter([-1,-1/3,1/3,1],[.75,1,1,.75],color=D,s=16,zorder=3)
ax.set(xlim=(-1.035,1.035),ylim=(.7,1.07),xlabel=r'$t$',ylabel=r'$\mu(t)$',xticks=[-1,-1/3,0,1/3,1],yticks=[.75,1]);ax.set_xticklabels(['−1','−1/3','0','1/3','1']);ax.set_yticklabels(['3/4','1'])
ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#d9dfdc',lw=.8); ax.text(0,1.028,'Exact range',ha='center',color=D,fontsize=10)
fig.tight_layout(pad=.5,w_pad=1.6)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
