from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D

out=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(8.6,4.0),layout='constrained')
edge='#316b63'; pale='#d7e9e3'; blue='#3f586d'; orange='#d78b55'
h=.17
oct=np.array([[-.5+h,-.5],[.5-h,-.5],[.5,-.5+h],[.5,.5-h],
 [.5-h,.5],[-.5+h,.5],[-.5,.5-h],[-.5,-.5+h]])
ax=axs[0]
for c in [(0,0),(0,1),(1,0),(1,1)]:
    p=oct+np.array(c)
    ax.add_patch(Polygon(p,closed=True,facecolor=pale,edgecolor=edge,lw=1.6))
    ax.scatter(*c,s=18,color=blue,zorder=3)
ax.plot([-.52,1.52],[.5,.5],ls=':',lw=.8,color='0.5')
ax.plot([.5,.5],[-.52,1.52],ls=':',lw=.8,color='0.5')
g=np.array([[.5-h,.5],[.5,.5-h],[.5+h,.5],[.5,.5+h]])
ax.add_patch(Polygon(g,closed=True,facecolor='#f4ddce',edgecolor=orange,lw=1.2,zorder=3))
ax.annotate('uncovered hole',(.5,.5),xytext=(.51,-.66),ha='center',va='center',
 arrowprops=dict(arrowstyle='->',color='#97562e',lw=1.1))
ax.set_title('(a) Packing deficit',fontweight='semibold',pad=8)
ax.set_xlim(-.58,1.58);ax.set_ylim(-.76,1.58);ax.set_aspect('equal');ax.axis('off')

def clip(poly,n,b):
    if not len(poly): return poly
    out=[]
    for a,c in zip(poly,np.roll(poly,-1,axis=0)):
        da=n@a-b;dc=n@c-b
        if da<=1e-10: out.append(a)
        if (da<0<dc) or (dc<0<da):
            out.append(a+(c-a)*da/(da-dc))
    return np.array(out)
G=np.eye(2)-.12*np.ones((2,2))
base=np.array([[-2,-2],[2,-2],[2,2],[-2,2]],float)
def body(deleted):
    p=base.copy()
    for i in range(-4,5):
        for j in range(-4,5):
            if (i,j)==(0,0) or (deleted and (i,j) in [(1,1),(-1,-1)]): continue
            z=np.array([i,j],float)
            p=clip(p,G@z,z@G@z/2)
    return p
V=body(False);K=body(True)
ax=axs[1]
for c in [(0,0),(1,1)]:
    ax.add_patch(Polygon(K+np.array(c),closed=True,facecolor=pale,edgecolor=edge,lw=1.6,alpha=.86))
    ax.add_patch(Polygon(V+np.array(c),closed=True,fill=False,edgecolor=blue,lw=1.2,ls='--'))
    ax.scatter(*c,s=18,color=blue,zorder=3)
P=K.copy()
for i in range(-4,5):
    for j in range(-4,5):
        if (i,j) in [(0,0),(1,1),(-1,-1)]: continue
        z=np.array([i,j],float);n=G@z
        P=clip(P,n,z@G@z/2+n@np.array([1.,1.]))
ax.add_patch(Polygon(P,closed=True,facecolor='#f4ddce',edgecolor=orange,lw=1.2,zorder=3))
ax.annotate('overlap',(.5,.5),xytext=(1.34,.12),ha='left',va='center',
 arrowprops=dict(arrowstyle='->',color='#97562e',lw=1.1))
ax.legend(handles=[Line2D([0],[0],color=blue,ls='--',label='Voronoi cell'),
 Line2D([0],[0],color=edge,label='After deletion')],loc='upper left',frameon=False,fontsize=9)
ax.set_title('(b) Covering excess',fontweight='semibold',pad=8)
ax.set_xlim(-.7,1.9);ax.set_ylim(-.64,1.7);ax.set_aspect('equal');ax.axis('off')
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
