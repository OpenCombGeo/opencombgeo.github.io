import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
fig,axs=plt.subplots(1,2,figsize=(8.8,3.8))
colors=['#2c6688','#cf9d31','#b44956','#4a936d','#8b65b2']
for M,ax in zip((4,5),axs):
    if M==4:
        u=np.array([1.,0.]); v=np.array([0.,1.])
        phase=lambda i,j:2*((i+j)%2)
        edges=[(1,0),(0,1),(1,-1)]
        ts=[np.array([0,0]),u,v]
        title=r'$A_3$ fiber: square base'
    else:
        u=np.array([np.sqrt(.8),0]); v=np.array([.2/np.sqrt(.8),np.sqrt(.8-.2**2/.8)])
        phase=lambda i,j:2*(i-j)%5
        edges=[(1,0),(0,1),(1,-1)]
        ts=[np.array([0,0]),u,v]
        title=r'$A_4$ fiber: oblique base'
    ij={(i,j):i*u+j*v for i in range(-1,4) for j in range(-1,3)}
    for (i,j),q in ij.items():
        for h,k in edges:
            if (i+h,j+k) in ij:
                r=ij[i+h,j+k]
                ax.plot([q[0],r[0]],[q[1],r[1]],color='.83',lw=.8,zorder=1)
    ax.add_patch(Polygon(ts,closed=True,facecolor='#d5e5e9',edgecolor='#2c6688',lw=2.2,zorder=2))
    for (i,j),q in ij.items():
        c=phase(i,j)
        ax.scatter(*q,s=144,facecolors='white',edgecolors=colors[c],linewidths=1.6,zorder=3)
        ax.text(*q,str(c),ha='center',va='center',color=colors[c],fontsize=9,fontweight='bold',zorder=4)
    for k in range(3):
        q,r=ts[k],ts[(k+1)%3]
        mid=(q+r)/2
        w=mid-np.mean(ts,axis=0);w=w/np.linalg.norm(w)
        d2=np.sum((q-r)**2)
        label={1:'1',2:'2',.8:'4/5',1.2:'6/5'}[round(d2,1)]
        ax.text(*(mid+w*.095),label,fontsize=9,color='#1d4054',ha='center',va='center',bbox=dict(facecolor='white',edgecolor='none',pad=.35),zorder=5)
    ax.set_aspect('equal'); ax.axis('off'); ax.set_title(title,fontsize=12,pad=7)
fig.tight_layout(pad=.4,w_pad=.65)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
