import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Arc
plt.rcParams.update({'font.family':'DejaVu Serif', 'font.size':10.2, 'mathtext.fontset':'cm'})
fig,axes=plt.subplots(1,2,figsize=(7.1,2.4))
for ax in axes:
    ax.set_aspect('equal')
    ax.set_xlim(-.12,2.42);ax.set_ylim(-.12,1.56)
    ax.axis('off')
    ax.add_patch(Polygon([[0,0],[2.3,0],[2.3,1.4],[0,1.4]],fc='#f0f5f3',ec='#344844',lw=1.15))
def mark(ax,xy,r,t1,t2,label,color='#176555',pos=None):
    if t2<t1: t2+=360
    ax.add_patch(Arc(xy,2*r,2*r,theta1=t1,theta2=t2,color=color,lw=1.15))
    phi=np.radians((t1+t2)/2)
    if pos is None: pos=np.array(xy)+(r+.13)*np.array([np.cos(phi),np.sin(phi)])
    ax.text(*pos,label,ha='center',va='center',color=color)
ax=axes[0]
p,q=np.array([.62,0.]),np.array([1.54,1.4])
angle=np.degrees(np.arctan2(*(q-p)[::-1]))
ax.plot([p[0],q[0]],[p[1],q[1]],color='#176555',lw=1.7)
ax.scatter([p[0],q[0]],[p[1],q[1]],color='#176555',s=12,zorder=3)
mark(ax,p,.24,0,angle,r'$\theta$',pos=[.88,.18])
mark(ax,p,.33,angle,180,r'$\pi-\theta$',pos=[.4,.46])
mark(ax,q,.24,180,180+angle,r'$\theta$',pos=[1.28,1.2])
mark(ax,q,.33,180+angle,360,r'$\pi-\theta$',pos=[1.8,.93])
ax=axes[1]
p,q=np.array([0.,0.]),np.array([2.3,1.05])
angle=np.degrees(np.arctan2(*(q-p)[::-1]))
ax.plot([p[0],q[0]],[p[1],q[1]],color='#176555',lw=1.7)
ax.scatter([p[0],q[0]],[p[1],q[1]],color='#176555',s=12,zorder=3)
mark(ax,p,.31,0,angle,r'$\beta$',pos=[.49,.12])
mark(ax,p,.31,angle,90,r'$\alpha-\beta$',pos=[.50,.52])
ax.add_patch(Arc(p,.93,.93,theta1=0,theta2=90,color='#7e817d',lw=.8,ls='--'))
ax.text(.10,.62,r'$\alpha$',color='#535552',ha='center')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.04)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.08)
