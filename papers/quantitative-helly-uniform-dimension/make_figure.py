"""Planar schematic of the local cylinder and the outer parallel boundary."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, Circle
import numpy as np
from datetime import datetime, timezone
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif'})
tau,r=2.2,1.0
v=np.array([.65,0.])
p=np.array([0.,0.]); x=p+[0,tau]
n=np.array([np.sin(.12),np.cos(.12)]); y=v+tau*n
assert np.linalg.norm(y-x)<r
P=np.array([(-2.3,-1.7),(1.85,-1.7),(1.65,-.75),tuple(v),(-2.1,0.)])
offset=[]
for i,w in enumerate(P):
    a=w-P[i-1]; b=P[(i+1)%len(P)]-w
    start=np.arctan2(-a[0],a[1]); stop=np.arctan2(-b[0],b[1])
    ang=np.linspace(start,start+(stop-start)%(2*np.pi),100)
    offset.extend(w+tau*np.column_stack((np.cos(ang),np.sin(ang))))
offset=np.array(offset); offset=np.vstack((offset,offset[0])); P=np.vstack((P,P[0]))
fig,ax=plt.subplots(figsize=(7.1,3.8))
ax.fill(*P.T,color='#edf1f3',zorder=0)
ax.plot(*P.T,color='#23394b',lw=1.55)
ax.plot(*offset.T,color='#53728b',lw=1.8)
ax.add_patch(Circle(x,r,edgecolor='#8799a6',lw=1,linestyle='--',fill=False))
h=r*r/tau
ax.add_patch(Rectangle((-r,-h),2*r,2*h,facecolor='#e7b66b',alpha=.24,edgecolor='#aa641e',lw=1.5))
ax.add_patch(Ellipse(p,2*r,2*h,edgecolor='#ad681c',facecolor='none',lw=1.5))
ax.plot([0,0],[0,tau],ls=':',color='#555',lw=1.25)
ax.plot([v[0],y[0]],[v[1],y[1]],ls=':',color='#555',lw=1.25)
for point,label,dx,dy in [(v,'$v$',.09,.09),(p,'$p_x$',-.37,-.17),(x,'$x$',-.22,.13),(y,'$y$',.12,.13)]:
    ax.plot(*point,'o',color='#192e40',ms=4,zorder=6)
    ax.text(point[0]+dx,point[1]+dy,label,zorder=7)
ax.text(-1.9,-1.15,'$P$',color='#23394b',fontsize=15)
ax.text(-1.95,2.38,'$M$',color='#53728b',fontsize=15)
ax.text(-.2,1.02,'$\\tau$',ha='right',color='#555')
ax.annotate('$D_x$',xy=(-1.,-.3),xytext=(-1.8,-.63),arrowprops={'arrowstyle':'-','color':'#aa641e'},color='#aa641e')
ax.annotate('$E_x(r)$',xy=(.82,-.26),xytext=(1.03,-.87),arrowprops={'arrowstyle':'-','color':'#aa641e'},color='#aa641e')
ax.annotate('',xy=(-r,-.56),xytext=(0,-.56),arrowprops={'arrowstyle':'<->','color':'#333'})
ax.text(-.5,-.65,'$r$',va='top',ha='center')
ax.annotate('',xy=(1.16,h),xytext=(1.16,0),arrowprops={'arrowstyle':'<->','color':'#333'})
ax.text(1.25,h/2,'$r^2/\\tau$',va='center')
ax.set(xlim=(-2.45,2.55),ylim=(-1.42,3.38),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
