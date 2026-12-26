"""A projection of two polar circles and the arcs in the final argument."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
normalize=lambda v: v/np.linalg.norm(v)
x0=normalize(np.array([1.,1.,1.]))
z0=normalize(np.array([1.,1.,-2.]))
u=np.cross(x0,z0)
y=normalize(u+0.12*x0)
w=normalize(u-0.13*z0)
x=normalize(x0-x0.dot(y)*y)
z=normalize(np.cross(w,x))
v=normalize(u+0.43*x0+0.55*z0)
a=normalize(x0-v.dot(x0)*v)
b=np.cross(v,a)
def proj(p):
    p=np.asarray(p)
    return np.stack((p@a,p@b),axis=-1)
def circle(p,base,t):
    return np.cos(t)[:,None]*base+np.sin(t)[:,None]*np.cross(p,base)
def path(ax,points,**kwargs):
    q=proj(points)
    ax.plot(q[:,0],q[:,1],**kwargs)
fig,ax=plt.subplots(figsize=(7.1,4.0))
t=np.linspace(0,2*np.pi,720)
tt=np.linspace(-.19,.19,80)
arc1=circle(y,x,tt)
arc2=np.array([normalize(np.cross(w,pt)) for pt in arc1])
assert np.all(arc1>0) and np.all(arc2[:,:2]>0) and np.all(arc2[:,2]<0)
path(ax,circle(y,x,t),color='#226f80',lw=1.6)
path(ax,circle(w,z,t),color='#b17b3d',lw=1.6)
path(ax,arc1,color='#76518c',lw=5,solid_capstyle='round')
path(ax,arc2,color='#76518c',lw=5,solid_capstyle='round')
for pt,lab in [(x,'$x$'),(z,'$T(x)$')]:
    p=proj(pt); ax.plot([0,p[0]],[0,p[1]],color='#606a72',lw=1.2,ls=':')
    ax.scatter(*p,s=22,color='#3a2353',zorder=5)
    ax.text(*(p*1.1),lab,fontsize=12,ha='center',va='center')
ax.annotate('$E(y)$',xy=proj(circle(y,x,np.array([3.62]))[0]),xytext=(-1.18,-.34),fontsize=12,color='#226f80',arrowprops=dict(arrowstyle='-',color='#226f80',lw=.8))
ax.annotate('$E(w)$',xy=proj(circle(w,z,np.array([2.20]))[0]),xytext=(-.72,-1.03),fontsize=12,color='#956526',arrowprops=dict(arrowstyle='-',color='#956526',lw=.8))
ax.annotate(r'$I\subset O_i$',xy=proj(arc1[12]),xytext=(1.03,.22),fontsize=12,color='#76518c',arrowprops=dict(arrowstyle='-',color='#76518c',lw=.8))
ax.annotate(r'$T(I)\subset O_j$',xy=proj(arc2[60]),xytext=(.15,1.08),fontsize=12,color='#76518c',arrowprops=dict(arrowstyle='-',color='#76518c',lw=.8))
ax.set_aspect('equal')
ax.set_xlim(-1.3,1.66);ax.set_ylim(-1.14,1.2);ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=200,facecolor='white',bbox_inches='tight',pad_inches=.05)
