"""Draw two orthogonal planar simplex blocks for the catalogue illustration."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

fig, ax = plt.subplots(figsize=(7.1,3.8),dpi=170)
fig.patch.set_facecolor('#ffffff');ax.set_facecolor('#ffffff')
ax.set_aspect('equal');ax.axis('off')
ink='#25477a';teal='#126259';muted='#a3bab5';text='#223b37'
ang=np.arange(3)*2*np.pi/3
p=np.column_stack((np.cos(ang),np.sin(ang)))
for cx, col, name in [(-1.65,teal,'$V_1$'),(1.65,ink,'$V_2$')]:
    center=np.array([cx,0.12])
    ax.add_patch(Circle(center,1,fill=False,lw=1.35,ec=muted))
    for q in p:
        tips=np.stack((center-q,center+q))
        ax.plot(tips[:,0],tips[:,1],ls=(0,(3,3)),lw=1,alpha=.64,color=col)
    t=np.concatenate((p,p[:1]))+center
    ax.plot(t[:,0],t[:,1],lw=2.2,color=col)
    ax.scatter(*(p+center).T,s=44,color=col,zorder=3)
    ax.scatter(*(-p+center).T,s=23,facecolors='white',edgecolors=col,lw=1,zorder=3)
    ax.text(cx,-1.13,name,color=col,ha='center',va='center',fontsize=14)
ax.text(0,.12,r'$\perp$',fontsize=24,ha='center',va='center',color=text)
ax.text(0,1.52,r'$\mathbb{R}^{4}=V_1\oplus V_2$',fontsize=17,ha='center',va='center',color=text)
ax.text(0,-1.51,'Two simplex blocks, six projective centers',fontsize=11.2,ha='center',va='center',color=text)
ax.set_xlim(-2.87,2.87);ax.set_ylim(-1.8,1.78)
fig.subplots_adjust(left=.025,right=.975,bottom=.02,top=.98)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=170)
