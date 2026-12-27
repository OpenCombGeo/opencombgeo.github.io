from pathlib import Path
from itertools import product,combinations
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(6.55,2.1))
for ax in axs: ax.set_aspect('equal'); ax.axis('off')
blue='#245f71'; grey='#738088'; orange='#a65227'; pale='#e6eceb'
# Oblique projections, deliberately chosen to separate projected vertices.
p1=lambda v: np.dot(np.array([[.95,-.54,.02],[-.12,.28,.97]]),v)
ax=axs[0]
V=[np.array(s,float) for s in product((0,1),repeat=3)]
for u,v in combinations(V,2):
 if np.sum(abs(u-v))==1:
  w=np.array([p1(u),p1(v)]); ax.plot(w[:,0],w[:,1],color='#8c979b',lw=1,zorder=1)
tri=np.array([p1(z) for z in np.eye(3)]);ax.add_patch(Polygon(tri,facecolor='#d9e8e8',edgecolor=blue,lw=1.1,zorder=1.5))
o=p1(np.zeros(3));m=p1(np.ones(3)/3)
for u in np.eye(3):
 w=np.array([o,p1(u)]);ax.plot(w[:,0],w[:,1],color=blue,lw=1.4,zorder=2)
ax.plot(*np.stack([o,m]).T,ls='--',color=orange,lw=1.25,zorder=3)
ax.scatter(*tri.T,s=14,color=blue,zorder=4);ax.scatter(*o,s=17,color='#202a2d',zorder=4);ax.scatter(*m,s=22,color=orange,zorder=5)
ax.text(o[0]-.08,o[1]-.055,'v',ha='right',va='top',fontstyle='italic');ax.annotate('mean',m,xytext=(m[0]+.25,m[1]+.19),ha='left',va='center',color=orange,arrowprops=dict(arrowstyle='-',color=orange,lw=.7))
ax.set(xlim=(-.71,1.14),ylim=(-.31,1.34));ax.set_title('A cube corner',fontsize=10,color='#283638',pad=1.5)
ax=axs[1]
p2=lambda v: np.dot(np.array([[1.,.1,0.],[.08,.38,.96]]),v)
xy=[(np.cos(a)/np.sqrt(3),np.sin(a)/np.sqrt(3),0.) for a in (.28,.28+2*np.pi/3,.28+4*np.pi/3)]
base=np.array([p2(v) for v in xy]);top=p2([0,0,.5]);bottom=p2([0,0,-.5])
for b in base:
 for a in (top,bottom):
  xx=np.array([a,b]);ax.plot(xx[:,0],xx[:,1],color='#6d929e',lw=1.05,zorder=1)
ax.add_patch(Polygon(base,facecolor='#e5eeee',edgecolor=blue,lw=1,zorder=2))
ax.plot([0,0],[bottom[1],top[1]],linestyle=(0,(3,3)),color=orange,lw=1.2,zorder=3)
ax.scatter(*base.T,s=15,color=blue,zorder=4)
ax.scatter([0,0],[top[1],bottom[1]],s=18,color=orange,zorder=4)
ax.set(xlim=(-.77,.77),ylim=(-.62,.65));ax.set_title('Orthogonal simplices',fontsize=10,color='#283638',pad=1.5)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.02,wspace=.18)
p=Path(__file__).resolve().parent
fig.savefig(p/'figure-1.pdf',metadata={'Title':'A cube corner and two orthogonal simplices','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180)

