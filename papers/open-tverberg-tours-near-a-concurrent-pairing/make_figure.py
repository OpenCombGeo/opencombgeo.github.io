"""Generate the three-panel diagram of the two distinct local power scales."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,3,figsize=(8.8,2.95),layout='constrained')
fig.patch.set_facecolor('white')
blue='#204665';gold='#aa641e';gray='#b3bdc6'
r=1.28;s=.9;theta=.32;t=.23
for j,ax in enumerate(axes):
    ax.set_aspect('equal'); ax.set(xlim=(-1.5,1.5),ylim=(-1.16,1.35));ax.axis('off')
    o=np.array([0.,0.]); a=np.array([r,0.])
    if j==0: b=np.array([0.,s]); cen=o
    if j==1: b=np.array([s*np.sin(theta),s*np.cos(theta)]);cen=o
    if j==2: b=np.array([0.,s]);cen=np.array([0.,t])
    baseline=np.array([a,[0,s],-a,[0,-s],a]); ax.plot(baseline[:,0],baseline[:,1],ls=(0,(2,2)),lw=.9,color=gray)
    if j>0: 
        ax.plot([0,0],[-s,s],ls=(0,(2,2)),color=gray,lw=1)
        ax.scatter([0,0],[-s,s],s=26,facecolors='white',edgecolors=gray,linewidths=.8,zorder=3)
    ax.plot([-r,r],[0,0],color=blue,lw=1.35); ax.plot([cen[0]-b[0],cen[0]+b[0]],[cen[1]-b[1],cen[1]+b[1]],color=gold,lw=1.8)
    ax.scatter([-r,r],[0,0],facecolors=blue,edgecolors='white',linewidths=.6,s=37,zorder=4)
    vol=np.stack([cen-b,cen+b]);ax.scatter(vol[:,0],vol[:,1],marker='s',s=30,facecolors=gold,edgecolors='white',linewidths=.6,zorder=4)
    ax.scatter([0],[0],s=15,color='#283137',zorder=5)
    if j==1: ax.annotate(r'$\theta$',xy=(.125,.82),xytext=(.48,.9),fontsize=12,ha='center')
    if j==2: 
        ax.scatter([0],[t],s=14,color=gold,zorder=5)
        ax.annotate('',xy=(.19,t),xytext=(.19,0),arrowprops=dict(arrowstyle='<->',color=gold,lw=1,shrinkA=0,shrinkB=0))
        ax.text(.31,t/2,r'$t$',va='center',fontsize=12)
    ax.set_title(['Centered axes','Angular perturbation','Axial displacement'][j],fontsize=12,color='#202a30',pad=1)
    ax.text(.5,-.05,[r'$\Gamma=0$',r'$\Gamma\asymp |\theta|$',r'$\Gamma\asymp t^2$'][j],transform=ax.transAxes,ha='center',va='center',fontsize=12,color='#202a30')
fig.savefig(root/'figure-1.pdf',metadata={'Title':'Different orders of gain near an orthogonal frame','Author':'Alexander Tolmachev','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180)
