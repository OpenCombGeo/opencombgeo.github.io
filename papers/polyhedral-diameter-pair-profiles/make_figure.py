"""Reproducible schematic of three unlimited face types + a singleton.
Not a geometric plot or certificate. See verify_positive_linear.py for exact data.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from itertools import combinations
import numpy as np
from datetime import datetime, timezone
d=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.titlesize':11})
fig,axs=plt.subplots(1,2,figsize=(8.9,3.8))
colors=['#2d7f91','#cd8438','#719847','#343e48']
P=np.array([[-.9,.45],[.9,.45],[0,-.85],[0,.02]])
for ax in axs:
    ax.set_aspect('equal')
    ax.set_xlim(-1.55,1.55);ax.set_ylim(-1.45,1.38);ax.axis('off')
for i,j in combinations(range(4),2):
    axs[0].plot(*P[[i,j]].T,color='#999ea4',lw=1.5,zorder=1)
axs[0].scatter(*P.T,c=colors,s=[290,290,290,180],edgecolor='white',linewidth=1,zorder=3)
for i,(x,y) in enumerate(P):
    axs[0].text(x,y,('Q'+str(i+1) if i<3 else 'z'),color='white',size=9,weight='bold',ha='center',va='center',zorder=4)
labels=['0 : 0, 5 : 1','5 : 0, 2 : 1','2 : 0, 0 : 1','0 : 0, 2 : 0, 5 : 0']
for i,(x,y) in enumerate(P):
    off=[(-.03,.22),(.03,.22),(0,-.24),(0,.2)][i]
    axs[0].text(x+off[0],y+off[1],labels[i],ha='center',va='center',fontsize=8,color=colors[i],weight='medium')
axs[0].set_title('A face template',weight='medium')
G=[P[0]+np.array([[-.24,.18],[-.18,-.17],[.17,.03]]),
   P[1]+np.array([[.24,.18],[.18,-.17],[-.17,.03]]),
   P[2]+np.array([[-.22,-.13],[.22,-.13],[0,.2]]),
   P[3][None,:]]
for i,j in combinations(range(4),2):
    for a in G[i]:
        for b in G[j]:
            axs[1].plot(*np.array([a,b]).T,color='#aeb5bc' if j<3 else '#737a83',
                        lw=.8,alpha=.72 if j<3 else .85,zorder=1)
for i,g in enumerate(G):
    axs[1].scatter(*g.T,c=colors[i],s=56 if i<3 else 78,edgecolor='white',linewidth=.75,zorder=2)
for i,g in enumerate(G[:3]):
    x,y=P[i];off=[(-.09,.43),(.09,.43),(0,-.36)][i]
    axs[1].text(x+off[0],y+off[1], 'unlimited',ha='center',fontsize=8,color=colors[i])
axs[1].text(.14,.02,'one',ha='left',va='center',fontsize=8,color=colors[3],weight='medium')
axs[1].set_title('A permitted blow-up',weight='medium')
fig.tight_layout(pad=1.1)
fig.savefig(d/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)},bbox_inches='tight',pad_inches=.08)
fig.savefig(d/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.08)
