"""Illustrate a single slab direction using exact opposite support points.

On the unit sphere take h(v)=1/2+epsilon*z*x^2. The odd perturbation is
homogeneous cubic, so the support pair is m(v) +/- v/2 with
m(v)=epsilon*(grad(z*x^2)-2*z*x^2*v). Chords project onto the z-axis.
This is a diagram for a selected axis; it is not a certificate for the
generic all-axis theorem.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa:F401
out=Path(__file__).resolve().parent
eps=.10
height=.006
x2=np.array([.055,.255,.455,.655,.855])
vs=np.column_stack([np.sqrt(x2),np.sqrt(1-height**2-x2),np.full(len(x2),height)])
def support(v):
    x,y,z=np.moveaxis(v,-1,0)
    psi=z*x*x
    grad=np.stack([2*z*x,np.zeros_like(x),x*x],axis=-1)
    m=eps*(grad-2*psi[...,None]*v)
    return m+v/2,m-v/2
p,q=support(vs)
assert np.allclose(np.linalg.norm(p-q,axis=1),1)
a=np.minimum(p[:,2],q[:,2]);b=np.maximum(p[:,2],q[:,2])
assert np.all(a[1:]>b[:-1])
fig=plt.figure(figsize=(8,3.8))
ax=fig.add_subplot(121,projection='3d')
# Actual geometric coordinates; vertical displacement is small.
u=np.linspace(0,2*np.pi,73);t=np.linspace(0,np.pi,37)
U,T=np.meshgrid(u,t)
v=np.stack([np.sin(T)*np.cos(U),np.sin(T)*np.sin(U),np.cos(T)],axis=-1)
s,_=support(v)
ax.plot_wireframe(s[:,:,0],s[:,:,1],s[:,:,2],rstride=4,cstride=6,color='#c4cbd0',linewidth=.45,alpha=.5)
colors=plt.cm.viridis(np.linspace(.1,.82,len(p)))
for i,(l,r,c) in enumerate(zip(q,p,colors),1):
    ax.plot([l[0],r[0]],[l[1],r[1]],[l[2],r[2]],color=c,lw=2.1)
    ax.scatter([l[0],r[0]],[l[1],r[1]],[l[2],r[2]],color=c,s=13,depthshade=False)
    ax.plot([r[0],0],[r[1],0],[r[2],r[2]],color=c,lw=.6,ls=':',alpha=.7)
    ax.plot([l[0],0],[l[1],0],[l[2],l[2]],color=c,lw=.6,ls=':',alpha=.7)
ax.plot([0,0],[0,0],[-.53,.54],color='#4b5563',lw=1,ls='--')
ax.text(0,0,.62,'projection axis',fontsize=8)
ax.set(xlim=(-.55,.55),ylim=(-.55,.55),zlim=(-.55,.55))
ax.set_box_aspect((1,1,1))
ax.view_init(elev=20,azim=-59)
ax.set_axis_off();ax.set_title('(a) Opposite support points',fontsize=10)
ax2=fig.add_subplot(122)
ax2.axhline(0,color='#87929e',lw=.8)
for i,(l,r,c) in enumerate(zip(a,b,colors),1):
    ax2.plot([l,r],[0,0],lw=6,color=c,solid_capstyle='butt')
    ax2.scatter([l,r],[0,0],s=15,color=c,zorder=3)
    mid=(l+r)/2
    ax2.axvline(mid,ymin=.32,ymax=.70,color='#b23b26',ls='--',lw=1)
    ax2.text(mid,.10,str(i),ha='center',color=c,fontsize=9)
ax2.text(.5,.82,'Cuts inside the five intervals',transform=ax2.transAxes,ha='center',fontsize=9,color='#9e3422')
ax2.text(.5,.12,'Six strips are needed for these chords',transform=ax2.transAxes,ha='center',fontsize=9)
ax2.set_ylim(-.3,.3);ax2.set_xlim(-.004,.095)
ax2.set_xlabel('Projected coordinate (enlarged)',fontsize=9)
ax2.set_yticks([]);ax2.set_xticks(np.arange(0,.1,.02))
ax2.tick_params(axis='x',labelsize=8)
for sp in ('left','right','top'):ax2.spines[sp].set_visible(False)
ax2.set_title('(b) Disjoint projected intervals',fontsize=10)
fig.subplots_adjust(left=.03,right=.96,bottom=.15,top=.88,wspace=.10)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',metadata={'Software':'OpenCombGeo'})
