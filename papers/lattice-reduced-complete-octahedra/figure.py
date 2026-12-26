"""Exact contact coordinates at t=1/4; 3D orthographic illustrations."""
from pathlib import Path
from itertools import product
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
p=Path(__file__).parent
matplotlib.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
t=1/4
A=np.array([[2-t,-1,t],[t,2-t,-1],[-1,t,2-t]],float)/3
pr=np.vstack((A.T,A.sum(axis=1),-A.T,-A.sum(axis=1)))
Y=np.linalg.inv(A).T
dual=np.stack([Y[:,i]-Y[:,(i+1)%3] for i in range(3)])
dual=np.vstack((dual,-dual))
dual/=np.max(np.abs(dual))
fig=plt.figure(figsize=(7.1,3.55),facecolor='white')
for j,(points,name) in enumerate(((pr,'Primal octahedron'),(dual,'Dual cube')),1):
    ax=fig.add_subplot(1,2,j,projection='3d',computed_zorder=False)
    ax.set_proj_type('ortho');ax.view_init(elev=25,azim=-53)
    if j==1:
        faces=[np.diag(s) for s in product((-1,1),repeat=3)]
    else:
        faces=[]
        for i in range(3):
            for s in (-1,1):
                q=np.ones((4,3))*s
                q[:,[k for k in range(3) if k!=i]]=[[-1,-1],[-1,1],[1,1],[1,-1]]
                faces.append(q)
    ax.add_collection3d(Poly3DCollection(faces,facecolor=(.84,.91,.91,.24),
          edgecolor=(.38,.49,.49,.72),linewidth=.8,zorder=1))
    # Orthographic camera vector marks near and far contacts.
    v=np.array([np.cos(np.deg2rad(25))*np.cos(np.deg2rad(-53)),
                np.cos(np.deg2rad(25))*np.sin(np.deg2rad(-53)),np.sin(np.deg2rad(25))])
    normals=np.sign(points) if j==1 else np.eye(3)[np.argmax(np.abs(points),axis=1)]*np.sign(points)
    front=(normals@v)>0
    ax.scatter(*points[~front].T,s=42,depthshade=False,facecolors='white',edgecolors='#00666b',linewidths=1.2,zorder=2)
    ax.scatter(*points[front].T,s=47,depthshade=False,facecolors='#00666b',edgecolors='white',linewidths=.6,zorder=5)
    ax.set(xlim=(-1.12,1.12),ylim=(-1.12,1.12),zlim=(-1.12,1.12))
    ax.set_box_aspect((1,1,1))
    ax.set_axis_off()
    ax.set_title(name,pad=0,color='#273536',fontsize=12)
fig.subplots_adjust(left=.01,right=.99,top=.93,bottom=.02,wspace=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Primal and dual octahedral lattice contacts'})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
