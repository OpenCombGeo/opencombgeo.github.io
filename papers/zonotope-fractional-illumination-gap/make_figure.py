"""Illustrate the integer-generator zonotope and its certified vertex weights."""
from pathlib import Path
from datetime import datetime, timezone
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from scipy.spatial import ConvexHull
# The exact fan routine is shared with the proof certificate.
from verify import fan
P=Path(__file__).parent
C=json.loads((P/'certificate.json').read_text())
N=[tuple(v) for v in C['normals']]
S,_=fan(N); V=np.asarray(S)@np.asarray(N)
hull=ConvexHull(V)
fig=plt.figure(figsize=(7.1,3.8))
axes=[fig.add_subplot(1,2,j+1,projection='3d') for j in range(2)]
W=np.asarray(C['illumination_dual_weights'])/C['illumination_dual_denominator']
nm=Normalize(vmin=0,vmax=W.max()); cmap=plt.get_cmap('viridis')
for j,ax in enumerate(axes):
    ax.add_collection3d(Poly3DCollection(V[hull.simplices],facecolor='#dce6ec',edgecolor='none',alpha=.14))
    for i in range(len(V)):
        for l in range(i):
            if sum(a!=b for a,b in zip(S[i],S[l]))==1:
                ax.plot(*V[[i,l]].T,color='#647483',lw=.65,alpha=.72)
    ax.scatter(*V.T,s=10 if j==0 else 20,c='#3974a2' if j==0 else cmap(nm(W)),depthshade=False,edgecolors='none')
    a=np.max(np.abs(V));ax.set(xlim=(-a,a),ylim=(-a,a),zlim=(-a,a))
    ax.set_box_aspect((1,1,1),zoom=1.35);ax.view_init(elev=22,azim=32);ax.set_axis_off()
    ax.set_title('58-vertex zonotope' if j==0 else 'Illumination dual weights',pad=1,fontsize=11)
fig.subplots_adjust(left=.01,right=.99,top=.95,bottom=.15,wspace=.02)
cax=fig.add_axes([.57,.08,.33,.045])
bar=fig.colorbar(ScalarMappable(norm=nm,cmap=cmap),cax=cax,orientation='horizontal')
bar.set_label('Normalized vertex weight',fontsize=9,labelpad=1);bar.ax.tick_params(labelsize=8)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(P/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'Matplotlib'})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
