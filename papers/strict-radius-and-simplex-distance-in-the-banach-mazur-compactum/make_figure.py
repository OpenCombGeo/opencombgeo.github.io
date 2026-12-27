from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(8.1,3.35),gridspec_kw={'wspace':0.30})
dark='#30393b';green='#176661';orange='#9e5531';gray='#777777'
n=lambda t:np.array([np.cos(t),np.sin(t)])
s=np.linspace(0,2*np.pi,1201)
ax=axs[0]; eps=.012; shift=np.pi/2
u=n(s); v=n(s+np.pi/2)
h=1+eps*np.cos(6*(s-shift)); dh=-6*eps*np.sin(6*(s-shift))
curve=h[None,:]*u+dh[None,:]*v
ax.fill(*curve,color='#f4f3ed');ax.plot(*curve,color=dark,lw=1.6)
for sign,c,ls in ((1,green,'-'),(-1,orange,'--')):
 ang=shift+(0 if sign==1 else np.pi)+np.arange(3)*2*np.pi/3
 tri=(1+eps)*n(np.r_[ang,ang[0]]);ax.plot(*tri,color=c,ls=ls,lw=1.25)
 for t in ang:
  a=(1+eps)*n(t);b=(1.19)*n(t)
  ax.plot(*a,'o',color=c,ms=3);ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','color':c,'lw':1.2,'shrinkA':0,'shrinkB':0})
ax.set_title('Opposite stationary triangles',fontsize=10,color=dark,pad=1)
ax.set(xlim=(-1.28,1.28),ylim=(-1.24,1.24),aspect='equal');ax.axis('off')
ax=axs[1];t=.8;theta=shift+np.arange(3)*2*np.pi/3;verts=n(theta)
# Boundary of B+tDelta consists of three circular arcs and their common tangents.
pts=[]
for j,q in enumerate(theta):
 for a in np.linspace(q-np.pi/3,q+np.pi/3,120):pts.append(t*verts[:,j]+n(a))
pts=np.array(pts+[pts[0]]).T
ax.fill(*pts,color='#deebe5');ax.plot(*pts,color=dark,lw=1.65)
for scale,c,ls in ((1+t,green,'-'),(2+t,gray,'--')):
 xy=scale*n(np.r_[theta,theta[0]])
 ax.plot(*xy,color=c,ls=ls,lw=1.15)
ax.set_title('A rounded simplex as center',fontsize=10,color=dark,pad=1)
ax.set(xlim=(-2.62,2.62),ylim=(-1.62,2.93),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.025,right=.975,bottom=.035,top=.91)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
