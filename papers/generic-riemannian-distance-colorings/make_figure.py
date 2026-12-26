"""Generate the length-variation schematic and the planar spindle."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
import math
H=Path(__file__).resolve().parent
dark='#2d645e'; orange='#a35126'; grey='#73878a'; ink='#23343b'
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':11,
                     'pdf.fonttype':42,'axes.edgecolor':ink})
def save(fig,n):
    fig.savefig(H/f'figure-{n}.pdf',bbox_inches='tight',pad_inches=.08)
    fig.savefig(H/f'figure-{n}.png',bbox_inches='tight',pad_inches=.08,dpi=240)
    plt.close(fig)
# The through-going segment and two incident segments share a geodesic germ.
fig,ax=plt.subplots(figsize=(6.1,2.1))
t=np.linspace(-2.2,2.2,300)
f=lambda x:.11*x*x
ax.plot(t,f(t),color=grey,lw=2,ls='--',label='')
for a,b,c in [(-1.5,0,dark),(0,1.5,orange)]:
    z=np.linspace(a,b,100);ax.plot(z,f(z),color=c,lw=3.5,solid_capstyle='round')
for z,s in [(-1.5,'$u$'),(0,'$x$'),(1.5,'$v$')]:
    ax.scatter(z,f(z),s=35,color=ink,zorder=6)
    ax.text(z,f(z)+.19,s,ha='center',va='bottom',fontsize=12)
ax.annotate('$c_-$',xy=(-.8,f(-.8)),xytext=(-.8,-.25),ha='center',color=dark,arrowprops={'arrowstyle':'-','color':dark})
ax.annotate('$c_+$',xy=(.8,f(.8)),xytext=(.8,-.25),ha='center',color=orange,arrowprops={'arrowstyle':'-','color':orange})
ax.annotate('through-going segment',xy=(1.95,f(1.95)),xytext=(.65,.83),ha='left',color=grey,arrowprops={'arrowstyle':'-','color':grey})
ax.set(xlim=(-2.35,2.35),ylim=(-.4,1.05),aspect='equal');ax.axis('off'); save(fig,1)
# Planar generalized spindle: two K4 minus opposite-tip edge.
R=math.sqrt(3);theta=2*math.asin(1/(2*R))
origin=np.array([0.,0.]); rot=lambda angle:np.array([math.cos(angle),math.sin(angle)])
P=R*rot(-theta/2);Q=R*rot(theta/2)
coords=[origin,P,Q,rot(-theta/2-math.pi/6),rot(-theta/2+math.pi/6),
        rot(theta/2-math.pi/6),rot(theta/2+math.pi/6)]
fig,ax=plt.subplots(figsize=(4.8,3.8))
for tip,a,b,c in [(1,3,4,dark),(2,5,6,orange)]:
    for u,v in [(0,a),(0,b),(a,b),(tip,a),(tip,b)]:
        xy=np.array([coords[u],coords[v]])
        assert abs(np.linalg.norm(xy[0]-xy[1])-1)<1e-10
        ax.plot(xy[:,0],xy[:,1],lw=2.3,color=c,zorder=2)
ax.plot([P[0],Q[0]],[P[1],Q[1]],color=ink,lw=3,zorder=2)
ax.scatter(*np.array(coords).T,s=48,color=ink,zorder=5,edgecolor='white',linewidth=.6)
ax.text(-.06,0,'$O$',ha='right',va='center',fontsize=13)
ax.text(P[0]+.10,P[1]-.02,'$P$',ha='left',va='top',fontsize=13)
ax.text(Q[0]+.10,Q[1]+.02,'$Q$',ha='left',va='bottom',fontsize=13)
ax.text((P[0]+Q[0])/2+.10,0,'$1$',ha='left',va='center',fontsize=12)
ax.set(xlim=(-.28,1.99),ylim=(-.89,.89),aspect='equal');ax.axis('off');save(fig,2)
