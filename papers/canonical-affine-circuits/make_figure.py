"""Draw the example and the projection of its orthogonal double, without randomness."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'stix','svg.hashsalt':'ocg-quad'})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1,1.52]})
o=(0.,0.)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def wing(ax,u,v,mark=False):
    w=add(u,v)
    ax.fill([0,u[0],w[0],v[0]], [0,u[1],w[1],v[1]],color='#f1f3f2',zorder=0)
    ax.plot([u[0],w[0],v[0]],[u[1],w[1],v[1]],lw=1.5,color='#1e3437')
    for s in [u,v]:
        ax.plot([0,s[0]],[0,s[1]],ls='--' if mark else '-',lw=1.1,color='#707d80')
    ax.scatter(*zip(u,v,w),s=29,c='#16494a',zorder=3)
    return w
def label(ax,p,name,offset):
    ax.annotate(name,p,xytext=offset,textcoords='offset points',ha='center',va='center',fontsize=11)
def origin(ax,offset):
    ax.scatter([0],[0],s=35,color='white',edgecolors='#1e3437',linewidth=1,zorder=4)
    label(ax,o,'$o$',offset)
l,r=axs; u=(2,0);v=(.78,.99)
w=wing(l,u,v);origin(l,(-9,-7));label(l,u,'$u$',(0,-11));label(l,v,'$v$',(-5,9));label(l,w,'$u+v$',(7,8))
ua=(-1.55,-.24);va=(-.72,.79);ub=(1.12,-.38);vb=(1.0,.62)
wa=wing(r,ua,va,True);wb=wing(r,ub,vb,True);origin(r,(0,-10))
for point,txt,off in [(ua,'$u_1$',(0,-10)),(va,'$v_1$',(0,8)),(wa,'$u_1+v_1$',(-1,9)),(ub,'$u_2$',(0,-10)),(vb,'$v_2$',(0,9)),(wb,'$u_2+v_2$',(4,9))]:label(r,point,txt,off)
l.set(xlim=(-.48,3.35),ylim=(-.52,1.48));r.set(xlim=(-2.97,2.86),ylim=(-1.00,1.37))
for ax in axs:ax.set_aspect('equal'); ax.axis('off')
fig.subplots_adjust(left=.025,right=.975,bottom=.03,top=.97,wspace=.10)
fig.savefig(P/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'An oblique parallelogram and its orthogonal double','CreationDate':None,'ModDate':None})
fig.savefig(P/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
