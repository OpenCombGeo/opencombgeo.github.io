from datetime import datetime, timezone
from itertools import combinations
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
p=np.array([(0,3,2),(1,1,6),(2,8,0),(6,4,1)],float)
t=np.array([(9,1,1),(0,2,1),(1,0,5),(1,1,7)],float)
fig=plt.figure(figsize=(7.3,3.8))
def tetra(ax,v,labels,highlight=None):
    faces=[v[list(f)] for f in combinations(range(4),3)]
    ax.add_collection3d(Poly3DCollection(faces,facecolor='#91b6bf',edgecolor='#416b75',linewidth=.8,alpha=.16))
    for k,i in enumerate(v):
        ax.scatter(*i,s=17,c='#416b75',depthshade=False)
        if labels[k]:
            offsets=[(.15,.16,.22),(.08,-.32,.19),(.17,.18,.13),(.23,.18,.2)]
            dx,dy,dz=offsets[k]
            ax.text(*(i+np.array([dx,dy,dz])),labels[k],fontsize=10,color='#254952')
    ax.scatter(*p[1],s=43,c='#945321',edgecolor='white',linewidth=.65,depthshade=False)
    ax.text(*(p[1]+np.array([-.20,.95,-.10] if highlight else [.30,.26,.23])),r'$p_2$',color='#8c4a19',fontsize=12,weight='bold')
    ax.set(xlim=(0,10),ylim=(0,9),zlim=(0,8),xlabel='$x$',ylabel='$y$',zlabel='$z$')
    ax.set_box_aspect((10,9,8))
    ax.set_xticks([0,5,10]);ax.set_yticks([0,4,8]);ax.set_zticks([0,4,8])
    ax.view_init(elev=27,azim=-59)
    for axis in (ax.xaxis,ax.yaxis,ax.zaxis):
        axis.pane.set_alpha(.035)
    ax.grid(False)
    ax.tick_params(pad=0,labelsize=8)
    ax.xaxis.labelpad=-2;ax.yaxis.labelpad=-2;ax.zaxis.labelpad=-2

a=fig.add_subplot(121,projection='3d')
tetra(a,p,[r'$p_1$','',r'$p_3$',r'$p_4$'])
a.set_title('Lattice tetrahedron',fontsize=12,pad=0)
b=fig.add_subplot(122,projection='3d')
tetra(b,t,['$A$','$B$','$C$','$E$'],highlight=True)
b.view_init(elev=15,azim=-150)
b.set_title('Interior certificate',fontsize=12,pad=0)
fig.subplots_adjust(left=.01,right=.96,bottom=.02,top=.95,wspace=.02)
stamp=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig('figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo figure generator'})
