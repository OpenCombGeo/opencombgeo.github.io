import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
# Unit-diameter disks; the circle radius is exactly one half.
theta=np.arange(6)*np.pi/3
hexpts=np.column_stack((np.cos(theta),np.sin(theta)))
fig,axs=plt.subplots(1,2,figsize=(7.1,3.04),constrained_layout=True)
for ax,n in zip(axs,[6,7]):
    pts=np.vstack(([0.,0.],hexpts[:n-1]))
    poly=pts[1:]
    edges=np.roll(poly,-1,axis=0)-poly
    lens=np.linalg.norm(edges,axis=1)
    normals=np.column_stack((edges[:,1],-edges[:,0]))/lens[:,None]
    for j,c in enumerate(pts):
        ax.add_patch(Circle(c,.5,facecolor='#e7f1f0' if j else '#b3d3ce',edgecolor='#5d7777',lw=.72,zorder=1))
    # Offset polygon consists of offset side segments and radius-1/2
    # circular arcs at the vertices, all drawn from exact centers.
    for j,x in enumerate(poly):
        y=poly[(j+1)%len(poly)]
        norm=normals[j]
        ax.plot([x[0]+.5*norm[0],y[0]+.5*norm[0]],[x[1]+.5*norm[1],y[1]+.5*norm[1]],color='#808080',lw=1.5,zorder=3)
        a=np.arctan2(normals[j-1,1],normals[j-1,0])
        b=np.arctan2(norm[1],norm[0])
        tt=np.linspace(a,a+(b-a)%(2*np.pi),80)
        ax.plot(x[0]+.5*np.cos(tt),x[1]+.5*np.sin(tt),color='#808080',lw=1.5,zorder=3)
    closed=np.vstack((poly,poly[0]))
    ax.plot(closed[:,0],closed[:,1],color='#125f67',lw=1.9,zorder=4)
    ax.scatter(pts[:,0],pts[:,1],s=13,color='#125f67',zorder=5)
    ax.set_aspect('equal')
    ax.set_xlim(-1.6,1.6); ax.set_ylim(-1.53,1.53)
    ax.axis('off')
    ax.set_title(r'$n=6$'+'    '+r'$p_6=4+\sqrt{3}$' if n==6 else r'$n=7$'+'    '+r'$p_7=6$',fontsize=12)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
