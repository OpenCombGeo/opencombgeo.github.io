"""Explanatory real two-coordinate slice of the projector map (not a certificate)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,
                     'mathtext.fontset':'stix','axes.linewidth':.7,
                     'pdf.fonttype':42,'ps.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(6.1,2.7),layout='constrained')
angle=np.pi/6
x=np.array([np.cos(angle),np.sin(angle)])
y=np.array([-np.sin(angle),np.cos(angle)])
teal='#176963'; gray='#666a73'; orange='#a65227'
t=np.linspace(0,2*np.pi,400)
ax=axs[0]
ax.plot(np.cos(t),np.sin(t),color='#c4cbd0',lw=1)
ax.axhline(0,color='#c4cbd0',lw=.6);ax.axvline(0,color='#c4cbd0',lw=.6)
for a,c,lab in ((x,teal,'$x$'),(y,orange,'$y$')):
    ax.plot([-a[0],a[0]],[-a[1],a[1]],color=c,lw=2.1)
    ax.scatter(*a,s=19,color=c,zorder=3)
    ax.text(*(a*1.14),lab,ha='center',va='center',color=c,fontsize=12)
p=.18*x; q=.18*y
ax.plot([p[0],p[0]+q[0],q[0]],[p[1],p[1]+q[1],q[1]],color=gray,lw=.8)
ax.set_title('Orthogonal lines',fontsize=11,pad=5)
ax.set_aspect('equal');ax.set_xlim(-1.3,1.3);ax.set_ylim(-1.23,1.23);ax.axis('off')
ax=axs[1]
radius=1/np.sqrt(2)
u=radius*np.array([np.cos(2*angle),np.sin(2*angle)])
v=-u
ax.plot(radius*np.cos(t),radius*np.sin(t),color='#c4cbd0',lw=1.2)
ax.axhline(0,color='#c4cbd0',lw=.6);ax.axvline(0,color='#c4cbd0',lw=.6)
ax.plot([u[0],v[0]],[u[1],v[1]],color=gray,lw=1.2,ls='--')
ax.scatter(*u,s=28,color=teal,zorder=3);ax.scatter(*v,s=28,color=orange,zorder=3)
ax.text(u[0]+.09,u[1]+.045,'$P_x$',color=teal,fontsize=12)
ax.text(v[0]-.09,v[1]-.055,'$P_y$',color=orange,ha='right',va='top',fontsize=12)
ax.text(.05,-.10,'$\\sqrt{2}$',color=gray,fontsize=12,ha='left')
ax.set_title('Projector section',fontsize=11,pad=5)
ax.set_aspect('equal');ax.set_xlim(-1.0,1.0);ax.set_ylim(-.9,.9);ax.axis('off')
fig.savefig(root/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
