"""Draw exact schematic support coordinates and cube-minus-one graph."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
from itertools import product
from pathlib import Path
from datetime import datetime,timezone
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'pdf.fonttype':42,'font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(8.0,3.8),layout='constrained')
ax=axs[0]; V=[v for v in product((0,1), repeat=3) if v!=(1,1,1)]
def xy(v):
 return np.array([v[0]+.43*v[2],v[1]+.35*v[2]])
for i,v in enumerate(V):
 for w in V[i+1:]:
  if sum(a!=b for a,b in zip(v,w))==1:
   points=np.stack((xy(v),xy(w))); ax.plot(*points.T,color='#475569',lw=1.5,zorder=1)
for v in V:
 x,y=xy(v); weight=sum(v); col=['#1b5776','#eab787','#82b3a5'][weight]
 ax.scatter([x],[y],s=185,c=[col],edgecolor='#253641',zorder=3)
 ax.annotate(''.join(map(str,v)),(x,y),xytext=(0,-16 if v[1]==0 else 10),textcoords='offset points',ha='center',fontsize=8)
ax.scatter(*xy((1,1,1)),s=170,facecolor='white',edgecolor='#888',linestyle='--',zorder=2);ax.annotate('missing',xy((1,1,1)),xytext=(2,12),textcoords='offset points',ha='center',fontsize=8,color='#555')
ax.set_title('Seven occupied sign cells',fontsize=10);ax.set_aspect('equal');ax.set_xlim(-.16,1.64);ax.set_ylim(-.19,1.54);ax.axis('off')
ax=axs[1]; verts=np.array([[0,0],[1,0],[.5,np.sqrt(3)/2]])
def bary(t):return np.array(t)@verts
A=[];B=[]
for i in range(3):
 a=np.full(3,.5);a[i]=0;A.append(bary(a))
 b=np.full(3,.2);b[i]=.6;B.append(bary(b))
center=verts.mean(axis=0); poly=np.array(A+B);order=np.argsort(np.arctan2(poly[:,1]-center[1],poly[:,0]-center[0]))
ax.add_patch(Polygon(verts,closed=True,fill=False,edgecolor='#475569',lw=1.2))
ax.add_patch(Polygon(poly[order],closed=True,facecolor='#e8f2ef',edgecolor='#4b887d',lw=1.2))
for i in range(3):
 others=[j for j in range(3) if j!=i];d=verts[others[1]]-verts[others[0]];p=B[i];seg=np.array([p-.26*d,p+.26*d]);ax.plot(*seg.T,ls='--',color='#8a795f',lw=1)
 ax.scatter(*A[i],c='#1b5776',s=30,zorder=4);ax.scatter(*B[i],c='#b57240',s=30,zorder=4)
 # labels toward the outside of the anchor from center
 for p,label in [(A[i],rf'$a_{i+1}$'),(B[i],rf'$b_{i+1}$')]:
  off=(p-center)/np.linalg.norm(p-center)*.062;ax.text(*(p+off),label,ha='center',va='center',fontsize=9)
 for j,pt in enumerate(verts):
  if i==j:
   off=(pt-center)/np.linalg.norm(pt-center)*.05;ax.text(*(pt+off),rf'$e_{i+1}$',ha='center',va='center',fontsize=9)
ax.set_title('Six tangent support points',fontsize=10);ax.set_aspect('equal');ax.set_xlim(-.09,1.09);ax.set_ylim(-.12,.99);ax.axis('off')
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,30,tzinfo=timezone.utc),'ModDate':datetime(2026,12,30,tzinfo=timezone.utc)})
fig.savefig(root/'figure-1.png',dpi=180)
