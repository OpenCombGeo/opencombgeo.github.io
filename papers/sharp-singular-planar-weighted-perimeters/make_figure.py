"""Generate the disk-cut and doubled-segment comparison illustration."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
plt.rcParams.update({'font.size':10,'mathtext.fontset':'cm','font.family':'DejaVu Serif'})
fig,axs=plt.subplots(1,2,figsize=(8,2.7),gridspec_kw={'width_ratios':[1.08,1]})
ax=axs[0]
# Polygon lies in x>=0 with the origin on a vertical supporting edge.
poly=np.array([[0.,-.75],[1.0,-.96],[2.0,-.35],[1.65,.91],[.54,1.05],[0.,.71]])
r=.89
ax.add_patch(Polygon(poly,closed=True,facecolor='#e5edf1',edgecolor='#263f51',lw=1.5))
disk=Circle((0,0),r,facecolor='#c4e7e2',edgecolor='none',alpha=.85)
disk.set_clip_path(plt.Polygon(poly,closed=True,transform=ax.transData))
ax.add_patch(disk)
ax.add_patch(Circle((0,0),r,facecolor='none',edgecolor='#70818a',ls=(0,(4,3)),lw=1))
# Retain exactly those points on the circle satisfying all polygon halfplanes.
t=np.linspace(-np.pi,np.pi,4001)
circle=np.vstack([r*np.cos(t),r*np.sin(t)]).T
v=np.roll(poly,-1,axis=0)-poly
inside=np.all(np.array([a[0]*(circle[:,1]-p[1])-a[1]*(circle[:,0]-p[0])>=-1e-10 for p,a in zip(poly,v)]),axis=0)
arc=circle.copy();arc[~inside]=np.nan
ax.plot(arc[:,0],arc[:,1],color='#147d6c',lw=2.6)
ax.plot([0,r],[0,0],color='#147d6c',lw=1);ax.plot(0,0,'o',color='#263f51',ms=4)
ax.text(-.1,-.12,'$0$',ha='right',va='top');ax.text(r/2,.055,'$r$',ha='center',color='#147d6c')
ax.text(1.47,.54,'$K$',color='#263f51');ax.text(.3,.34,'$K_r$',color='#147d6c')
ax.set_xlim(-1.03,2.14);ax.set_ylim(-1.1,1.17);ax.set_aspect('equal');ax.axis('off')
ax=axs[1]
R=np.linalg.norm(np.roll(poly,-1,axis=0)-poly,axis=1).sum()/4
ax.add_patch(Circle((0,0),r,facecolor='none',edgecolor='#70818a',ls=(0,(4,3)),lw=1))
ax.plot([-R,R],[0,0],color='#263f51',lw=3)
ax.plot([-r,r],[0,0],color='#147d6c',lw=4)
ax.plot([0,-R,R],[0,0,0],'o',color='#263f51',ms=3.8)
for x,s in [(-R,'$-R$'),(0,'$0$'),(R,'$R$')]:
 ax.text(x,-.18,s,ha='center',va='top')
ax.text(0,.27,'$N_L$',color='#263f51',ha='center')
ax.annotate('$r$',xy=(r,0),xytext=(r*.52,.42),ha='center',color='#147d6c',arrowprops={'arrowstyle':'-','color':'#147d6c','lw':1})
ax.set_xlim(-R-.18,R+.18);ax.set_ylim(-1.1,1.17);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.07)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
