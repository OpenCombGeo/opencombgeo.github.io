from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Wedge

p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
ink='#294a4a'; teal='#5c9291'; pale='#cae3e1'; edge='#7c9a9b'
fig,axs=plt.subplots(1,2,figsize=(7.1,3.0))
a,b=axs
th=np.linspace(0,2*np.pi,401)
rho=.86+.085*np.cos(3*th+.35)+.035*np.sin(5*th-.4)
x,y=rho*np.cos(th),rho*np.sin(th)
a.fill(x,y,color='#e7efef',zorder=1)
# Draw clipped shell arcs and sector boundaries in schematic polar coordinates.
for rr in [.25,.5,.75]:
    a.plot(rr*np.cos(th),rr*np.sin(th),'--',color=edge,lw=.8,zorder=2)
angles=np.array([0,.66,1.3,1.95,2.52,3.12,3.8,4.55,5.25,2*np.pi])
for i,(l,r) in enumerate(zip(angles[:-1],angles[1:])):
    t=np.linspace(l,r,70)
    rr=.86+.085*np.cos(3*t+.35)+.035*np.sin(5*t-.4)
    if i%2==0:
        a.fill(np.r_[rr*np.cos(t),.75*np.cos(t[::-1])],
               np.r_[rr*np.sin(t),.75*np.sin(t[::-1])],color=pale,zorder=3)
    a.plot([.75*np.cos(l),rr[0]*np.cos(l)],[.75*np.sin(l),rr[0]*np.sin(l)],color=teal,lw=1.1,zorder=4)
a.plot(x,y,color=ink,lw=1.5,zorder=5)
a.plot(0,0,'o',color=ink,ms=3); a.text(.03,-.11,r'$o$',color=ink)
a.annotate('outer shell',xy=(-.7,.45),xytext=(-1.12,1.05),arrowprops={'arrowstyle':'->','color':ink,'lw':.8},color=ink,fontsize=9)
a.set_title('Radial shells',fontweight='normal',color=ink)
# centrally symmetric ellipse, triangle within wedge; purely illustrative exact convex model
t=th; q=np.vstack((1.02*np.cos(t),.70*np.sin(t)))
rot=.28; mat=np.array([[np.cos(rot),-np.sin(rot)],[np.sin(rot),np.cos(rot)]])
q=mat@q
b.fill(q[0],q[1],color='#e7efef',zorder=1)
# wedge endpoints chosen on ellipse, intermediate curved sector
t0,t1=.25,1.18
ts=np.linspace(t0,t1,80); arc=mat@np.vstack((1.02*np.cos(ts),.70*np.sin(ts)))
vv,ww=arc[:,0],arc[:,-1]
b.fill(np.r_[0,arc[0],0],np.r_[0,arc[1],0],color=pale,zorder=2)
b.add_patch(Polygon([np.zeros(2),vv,ww],closed=True,facecolor='#90b9b7',edgecolor=teal,lw=1.1,zorder=3))
b.plot(q[0],q[1],color=ink,lw=1.5,zorder=4)
for pt,lbl,offset in [(vv,r'$v$',(.055,.02)),(ww,r'$w$',(.015,.065)),(np.zeros(2),r'$0$',(-.09,-.13))]:
    b.plot(*pt,'o',color=ink,ms=3,zorder=5);b.text(pt[0]+offset[0],pt[1]+offset[1],lbl,color=ink)
b.text(-.66,-.41,r'$L$',fontsize=13,color=ink)
b.set_title('Determinant sector',fontweight='normal',color=ink)
for ax in axs:
    ax.set_aspect('equal'); ax.set_xlim(-1.28,1.28);ax.set_ylim(-1.12,1.19);ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.9,bottom=.03,wspace=.07)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')
