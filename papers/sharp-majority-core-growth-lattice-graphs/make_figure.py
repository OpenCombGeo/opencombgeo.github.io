
"""Illustrative planar zonotope and its Minkowski enlargement."""
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull
from pathlib import Path
out=Path(__file__).parent
def hull(x):
 x=np.unique(np.asarray(x),axis=0)
 return x[ConvexHull(x).vertices]
v=[(a,b) for a in range(3) for b in range(-2,3) if (a>0 or a==0 and b>0) and math.gcd(abs(a),abs(b))==1]
H=np.array([[0.,0.]])
for a,b in v:
 k=2//max(abs(a),abs(b)); w=k*np.array([a,b])
 H=np.vstack((H,H+w))
H=hull(H); H-=H.mean(axis=0)
Q=np.array([[-3.4,-2.5],[3.5,-1.7],[.8,3.8]])
P=hull([h+q for h in H for q in Q])
fig,axs=plt.subplots(1,2,figsize=(7,3.3),constrained_layout=True)
colors=['#16877e','#d98534','#7e67a2','#2476ac']
for ax,poly,title in [(axs[0],H,'Forced zonotope'),(axs[1],P,'Enlarged core hull')]:
 ax.fill(poly[:,0],poly[:,1],color='#e3f0ef',ec='#4c6a69',lw=1.1)
 ax.set_aspect('equal'); ax.axis('off'); ax.set_title(title,fontsize=11)
axs[1].plot(*np.vstack((H,H[0])).T,color='#93aaa6',ls='--',lw=.8)
for j,i in enumerate([1,4,8,12]):
 a,b=H[i%len(H)],H[(i+1)%len(H)]
 w=b-a; u=np.array([w[1],-w[0]])  # hull returns CCW
 q=Q[np.argmax(Q@u)]
 c=colors[j]; ax=axs[0]; ax.plot([a[0],b[0]],[a[1],b[1]],c=c,lw=3,solid_capstyle='round')
 ar,br=a+q,b+q; ax=axs[1]; ax.plot([ar[0],br[0]],[ar[1],br[1]],c=c,lw=3,solid_capstyle='round')
 ax.scatter([ar[0]],[ar[1]],s=21,c=c,edgecolor='white',linewidth=.5,zorder=3)
for ax in axs:
 ax.set_xlim(-10.2,10.2);ax.set_ylim(-10.2,10.2)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

