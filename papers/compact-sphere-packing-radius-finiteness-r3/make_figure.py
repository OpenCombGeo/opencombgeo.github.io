"""Reproduce the two orthographic spherical triangle diagrams in Figure 1."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from pathlib import Path
out=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(7.1,3.0))
fig.subplots_adjust(wspace=.16,left=.03,right=.97,top=.97,bottom=.07)
colors=['#2d6c68','#894e38']
for ax,R,col in zip(axes,[1,5],colors):
    ax.add_patch(Circle((0,0),1,facecolor='#f4f3ef',edgecolor='#68726f',lw=1.1))
    s=2/np.sqrt(3)/(R+1); z=np.sqrt(1-s*s)
    ang=np.radians([90,210,330])
    v=np.c_[s*np.cos(ang),s*np.sin(ang),np.full(3,z)]
    boundary=[]
    for i in range(3):
        a,b=v[i],v[(i+1)%3]
        p=(1-np.linspace(0,1,100)[:,None])*a+np.linspace(0,1,100)[:,None]*b
        p/=np.linalg.norm(p,axis=1)[:,None]
        boundary.append(p)
    p=np.concatenate(boundary)
    ax.fill(p[:,0],p[:,1],color=col,alpha=.25)
    ax.plot(p[:,0],p[:,1],color=col,lw=2)
    ax.scatter(v[:,0],v[:,1],s=22,color=col,zorder=3)
    offsets=[(0,.085),(-.08,-.075),(.08,-.075)]
    for i,(dx,dy) in enumerate(offsets):
        ax.text(v[i,0]+dx,v[i,1]+dy,rf"$u_{i+1}$",fontsize=10,color='#222c2b',
                va='bottom' if i==0 else 'top',ha='center')
    ax.text(0,-1.16,f"Central radius {R}",ha='center',va='center',fontsize=11,color='#263432')
    ax.set_aspect('equal'); ax.set_xlim(-1.1,1.1); ax.set_ylim(-1.27,1.08); ax.axis('off')
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
