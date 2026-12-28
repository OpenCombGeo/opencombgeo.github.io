from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from datetime import datetime, timezone
p=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(8,3.55))
colors=['#2563a6','#a85a36','#4b8b59','#7b5ca1','#b58c28']
for ax in axs:
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_xlim(-1.28,1.28);ax.set_ylim(-1.28,1.28)
    ax.add_artist(plt.Circle((0,0),1,fill=False,color='#c8c8c8',lw=0.8))
ax=axs[0]
angs=np.arange(15)*2*np.pi/15+np.pi/2
pos=np.c_[np.cos(angs),np.sin(angs)]
for i,j in [(0,5),(2,9),(3,7),(4,11),(6,13),(8,14),(1,12)]:
    ax.plot(*np.array([pos[i],pos[j]]).T,color='#999999',lw=.8,zorder=1)
for j in range(5):
    q=np.arange(3*j,3*j+3)
    ax.scatter(*pos[q].T,color=colors[j],s=22,zorder=3)
    t=np.degrees(angs[q[0]])-6;u=np.degrees(angs[q[-1]])+6
    ax.add_patch(Arc((0,0),2.16,2.16,theta1=t,theta2=u,color=colors[j],lw=3))
    th=np.mean(angs[q]); ax.text(1.19*np.cos(th),1.19*np.sin(th),f'$V_{j+1}$',ha='center',va='center',fontsize=11,color=colors[j])
ax.set_title('(a) Independent interval blocks',fontsize=11)
ax=axs[1]
g=np.array([.15,.22,.11,.31,.21])
t=np.pi/2+2*np.pi*np.r_[0,np.cumsum(g[:-1])]
q=np.c_[np.cos(t),np.sin(t)]
ax.scatter(*q.T,c=colors,s=32,zorder=4)
for i in range(5):
    t1=t[i];t2=t[i]+2*np.pi*g[i];tm=(t1+t2)/2
    ax.add_patch(Arc((0,0),2.03,2.03,theta1=np.degrees(t1)+2,theta2=np.degrees(t2)-2,color=colors[i],lw=2))
    ax.text(1.15*np.cos(tm),1.15*np.sin(tm),f'$g_{i+1}$',ha='center',va='center',fontsize=11)
ax.plot(*q[[0,2]].T,color='#222222',ls='--',lw=1)
ax.add_patch(Arc((0,0),1.65,1.65,theta1=np.degrees(t[0]),theta2=np.degrees(t[2]),color='#222222',lw=1.6))
ax.text(-.45,.42,'$d_{13}$',ha='center',fontsize=12)
ax.set_title('(b) Cyclic gaps and folded length',fontsize=11)
fig.subplots_adjust(left=.025,right=.975,bottom=.035,top=.9,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
