"""Illustrate the exact chamber-to-vertex identification for four central lines."""
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Polygon
P=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.titlesize':11,'pdf.fonttype':42})
angles=np.deg2rad([18,65,112,148])
rays=np.sort(np.r_[angles,angles+np.pi])
rays=np.r_[rays,rays[0]+2*np.pi]
generators=np.c_[-np.sin(angles),np.cos(angles)]
ell=np.array([1.,0.])
vertices=[];good=[]
fig,axes=plt.subplots(1,2,figsize=(7.1,3.2))
blue='#2b70a8'; pale='#d4e8f4'; gray='#444d54'
for a,b in zip(rays[:-1],rays[1:]):
    mid=(a+b)/2
    u=np.array([np.cos(mid),np.sin(mid)])
    v=np.sign(generators@u)@generators
    vertices.append(v)
    # Strictly ell-positive on both extreme rays.
    selected=(np.cos(a)>1e-8 and np.cos(b)>1e-8)
    good.append(selected)
    if selected:
        axes[0].add_patch(Wedge((0,0),1.0,np.rad2deg(a),np.rad2deg(b),facecolor=pale,edgecolor='none'))
for a in angles:
    z=np.array([np.cos(a),np.sin(a)])
    axes[0].plot([-z[0],z[0]],[-z[1],z[1]],color=gray,lw=1.1,zorder=3)
axes[0].plot([0,0],[-1.12,1.12],ls='--',lw=1.4,color='#b64b4b',zorder=4)
axes[0].annotate(r'$\ell>0$',xy=(.55,-1.16),color='#b64b4b',ha='center',va='center')
axes[0].plot(0,0,'o',color=gray,ms=3,zorder=5)
axes[0].set_title('Normal arrangement')
vertices=np.asarray(vertices)
axes[1].add_patch(Polygon(vertices,closed=True,facecolor='#f6f7f8',edgecolor=gray,lw=1.2))
for v,b in zip(vertices,good):
    axes[1].plot(*v,'o',color=blue if b else gray,ms=7 if b else 4,zorder=3)
axes[1].annotate(r'$\alpha=3$',xy=(0,0),ha='center',va='center',fontsize=12,color=blue)
axes[1].set_title('Zonotope vertex graph')
assert sum(good)==3 and len(set(tuple(np.round(v,8)) for v in vertices))==8
# For the schematic only, connect exactly antipodal-contact pairs via
# existence of opposite overlap of the two closed angular intervals.
def adj(a,b,c,d):
    for k in (-2,-1,0,1,2):
        if max(a,c+np.pi+2*k*np.pi)<=min(b,d+np.pi+2*k*np.pi)+1e-10:
            return True
    return False
for i in range(8):
    for j in range(i):
        if adj(rays[i],rays[i+1],rays[j],rays[j+1]):
            assert not (good[i] and good[j])
            axes[1].plot(vertices[[i,j],0],vertices[[i,j],1],color='#c4ccd2',lw=.8,zorder=1)
for ax in axes:
    ax.set_aspect('equal'); ax.axis('off')
axes[0].set(xlim=(-1.19,1.19),ylim=(-1.25,1.15))
a=max(np.abs(vertices).max(),1);axes[1].set(xlim=(-a-.25,a+.25),ylim=(-a-.25,a+.25))
fig.subplots_adjust(left=.025,right=.975,bottom=.035,top=.88,wspace=.10)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(P/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'Matplotlib'})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
