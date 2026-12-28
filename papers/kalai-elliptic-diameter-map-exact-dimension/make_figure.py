"""Reproduce the geometry of the n=3 rank-one projector example (orthographic view)."""
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from datetime import datetime, timezone
from pathlib import Path
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'mathtext.fontset':'dejavusans','pdf.fonttype':42,'axes.unicode_minus':False})
R=1/math.sqrt(3); rc=-R/2; r=0.5
# A rotation followed by orthographic projection of the 3-dimensional model slice.
a=np.deg2rad(28); b=np.deg2rad(13)
def P(x,y,z):
    return np.array([np.cos(a)*x+np.sin(a)*y, -np.sin(b)*(-np.sin(a)*x+np.cos(a)*y)+np.cos(b)*z])
fig,ax=plt.subplots(figsize=(7.1,2.52))
teal='#087d80'; red='#b64426'; gray='#687782'; dark='#203b48'
t=np.linspace(0,2*np.pi,400)
ring=np.array([P(rc,r*np.cos(th),r*np.sin(th)) for th in t])
p=P(R,0,0); c=P(rc,0,0); o=P(0,0,0); z=P(rc,0,r)
# Faint section of the sphere in the plane through the axis and z
u=np.linspace(0,2*np.pi,300)
sphere=np.array([P(R*np.cos(th),0,R*np.sin(th)) for th in u])
ax.plot(sphere[:,0],sphere[:,1],ls=(0,(3,3)),color='#aab8bf',lw=1.0,alpha=.8)
ax.fill(ring[:,0],ring[:,1],color='#e4f4f4',alpha=.82)
ax.plot(ring[:,0],ring[:,1],color=teal,lw=2.1)
ax.plot([c[0],p[0]],[c[1],p[1]],color=gray,lw=1,ls=':')
ax.plot([c[0],z[0]],[c[1],z[1]],color=teal,lw=1.1,ls='--')
ax.plot([p[0],z[0]],[p[1],z[1]],color=red,lw=1.6,ls=(0,(4,2)))
ax.scatter([c[0],o[0]],[c[1],o[1]],s=18,color=dark,zorder=5)
ax.scatter([p[0]],[p[1]],s=46,color=red,zorder=6)
ax.scatter([z[0]],[z[1]],s=32,color=teal,zorder=6)
ax.annotate(r'$S=f_0(E_{x^\perp})$',xy=ring[150],xytext=(-1.17,.42),ha='left',va='center',color=teal,fontsize=12,arrowprops=dict(arrowstyle='-',lw=.9,color=teal))
ax.annotate(r'$z$',z,xytext=(-13,8),textcoords='offset points',color=teal,fontsize=11)
ax.annotate(r'$c_S$',c,xytext=(-22,-17),textcoords='offset points',fontsize=11,color=dark)
ax.annotate(r'$0$',o,xytext=(-4,-16),textcoords='offset points',color=dark)
ax.annotate(r'$p$',p,xytext=(0,-18),textcoords='offset points',color=red,fontsize=12)
ax.annotate(r'$R_{2}=1/2$',xy=(c+z)/2,xytext=(-1.17,-.15),color=teal,fontsize=11,arrowprops=dict(arrowstyle='-',lw=.8,color=teal))
mid=(p+z)/2
ax.annotate(r'$\|p-z\|=1$',mid,xytext=(6,11),textcoords='offset points',color=red,fontsize=11,rotation=-33)
end=P(.83,0,0)
ax.add_patch(FancyArrowPatch(p,end,arrowstyle='-|>',mutation_scale=12,color=red,lw=1.6,zorder=4))
ax.annotate('radial normal',xy=end,xytext=(.92,.17),color=red,fontsize=10,ha='left',va='center')
ax.text(.93,-.025,r'$\dim W=2$',fontsize=11,color=dark)
ax.text(.93,-.17,r'$\dim N_K(p)=3$',fontsize=11,color=dark)
ax.text(.93,-.31,r'$R_3=1/\sqrt{3}$',fontsize=11,color=dark)
ax.text(-1.16,-.60,'Orthographic view of the projector-model subspace',fontsize=8.5,color=gray)
ax.set_xlim(-1.23,1.58);ax.set_ylim(-.65,.63);ax.set_aspect('equal');ax.axis('off');fig.subplots_adjust(left=.01,right=.99,top=.985,bottom=.01)
meta={'Title':'Orthogonal restriction of the rank-one projector map','Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(out/'figure-1.pdf',metadata=meta)
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Title':meta['Title'],'Software':'OpenCombGeo'},facecolor='white')
