from pathlib import Path
from datetime import datetime,timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif','mathtext.fontset':'stix','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.55,3.0))
# Affine perspective projection of two planes x=+-1. The two tangents
# are genuinely independent in the y,z coordinates of those planes.
def proj(v):
 v=np.asarray(v);return np.stack([v[...,0]+.37*v[...,1],v[...,2]+.42*v[...,1]],axis=-1)
for ax in axs:
 for k in (-1,1):
  corners=proj(np.array([[k,-.8,-.72],[k,.8,-.72],[k,.8,.72],[k,-.8,.72]]))
  ax.add_patch(Polygon(corners,closed=True,facecolor='#e9eff0',edgecolor='#759397',lw=1,alpha=.72))
 ax.annotate('',xy=(1.03,-1.11),xytext=(-.99,-1.11),arrowprops=dict(arrowstyle='->',lw=1.2,color='#43565d'))
 ax.text(0,-1.15,r'$n_{ij}$ increases',ha='center',va='top',fontsize=11)
 ax.set(xlim=(-1.5,1.5),ylim=(-1.45,1.28),aspect='equal');ax.axis('off')
ai=np.array([1.,0.,0.]);aj=-ai;hi=np.array([0.,0.,1.]);hj=np.array([0.,.95,0.])
for a,h,label in [(ai,hi,r'$I_i$'),(aj,hj,r'$I_j$')]:
 w=proj(np.array([a-.55*h,a+.55*h]));axs[0].plot(w[:,0],w[:,1],lw=3.0,color='#206467',solid_capstyle='round');xy=proj(a);axs[0].plot(*xy,'o',color='#206467',ms=4)
 axs[0].text(xy[0]+(.08 if a[0]<0 else -.1),.68,label,ha=('left' if a[0]<0 else 'right'),fontsize=12)
axs[0].set_title('(a) Pairwise nonparallel opposite segments',fontsize=10.6,pad=8)
t=np.linspace(-.48,.48,150)
for a,h,label in [(ai,hi,r'$\gamma_i$'),(aj,hj,r'$\gamma_j$')]:
 points=proj(a+t[:,None]*h-(t**2)[:,None]*a)
 axs[1].plot(points[:,0],points[:,1],lw=2.7,color='#c1784f',solid_capstyle='round')
 w=proj(np.array([a-.59*h,a+.59*h]));axs[1].plot(w[:,0],w[:,1],ls='--',color='#206467',lw=1.3)
 xy=proj(a);axs[1].plot(*xy,'o',color='#206467',ms=4)
 axs[1].text(xy[0]+(.1 if a[0]<0 else -.1),.69,label,ha=('left' if a[0]<0 else 'right'),fontsize=12)
axs[1].set_title('(b) Curves with the required initial jets',fontsize=10.6,pad=8)
fig.subplots_adjust(left=.025,right=.975,bottom=.02,top=.89,wspace=.10)
meta={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc),'Title':'Nonparallel antipodal segments and local arcs'}
fig.savefig(p/'figure-1.pdf',metadata=meta);fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':meta['Title']});plt.close(fig)
