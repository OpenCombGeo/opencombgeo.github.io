"""Illustrative Euclidean schematic; not an example of a global coloring."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse,Circle, FancyArrowPatch
from datetime import datetime,timezone
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.titlesize':11})
fig,axs=plt.subplots(1,2,figsize=(8.5,3.8),layout='constrained')
ax=axs[0]; ax.set_aspect('equal'); ax.axis('off');ax.set_title('(a) Transverse unit neighbors')
t=np.linspace(0,2*np.pi,400);x=1.37*np.cos(t);y=np.sin(t)
ax.plot(x,y,color='#80868a',lw=1.35); ax.text(-1.48,-.79,'$x+S$',color='#6b7278')
angles=[.39,1.67]; cols=['#2474a8','#d28330']
for j,(th,col) in enumerate(zip(angles,cols),1):
 z=np.array([1.37*np.cos(th),np.sin(th)]); a=z+np.array([.055*np.cos(th),.065*np.sin(th)])
 ax.add_patch(Circle(z,.17,color=col,alpha=.16,lw=0));ax.plot([0,z[0]],[0,z[1]],'--',color=col,lw=.9)
 ax.scatter(*z,s=33,facecolor='white',edgecolor=col,zorder=3);ax.scatter(*a,s=17,color=col,zorder=4)
 label=z*1.17; ax.text(*label,f'$V_{j}$',color=col,ha='center',va='center')
ax.add_patch(Circle((0,0),.19,color='#b5c8d8',alpha=.4,lw=0));ax.scatter(0,0,s=22,color='#3e525f');ax.text(.11,-.18,'$x$',color='#293942');ax.text(-.05,-1.34,'The common neighbor persists\nnear the target.',ha='center',va='top',fontsize=9)
ax.set_xlim(-1.8,1.8);ax.set_ylim(-1.75,1.45)
ax=axs[1];ax.set_aspect('equal');ax.axis('off');ax.set_title('(b) A bounded safe component')
ax.add_patch(Ellipse((.26,.12),1.12,.72,color='#74b7da',alpha=.22));ax.text(-.11,.45,'$U_i$',color='#2474a8')
u=(-.15,.02); p0=(.08,.12);q=(.49,.18)
ax.add_patch(Circle(u,1.1,fill=False,ls='--',lw=1.35,edgecolor='#a26829')); ax.text(-.45,-1.25,'$N(z-u)=1$',color='#926126',ha='center')
theta=np.linspace(0,2*np.pi,200);blobx=.29+.26*np.cos(theta)+.025*np.cos(2*theta);bloby=.13+.17*np.sin(theta)-.022*np.sin(2*theta)
ax.fill(blobx,bloby,alpha=.25,color='#518463');ax.plot(blobx,bloby,color='#39774e',lw=1.3);ax.text(.34,-.16,'$K\\subset F_i$',color='#39774e',ha='center');
for pt,lab,off,c in [(u,'$u$',(-.09,-.13),'#2474a8'),(p0,'$p$',(.00,-.12),'#293942'),(q,'$q$',(.06,.08),'#293942')]:
 ax.scatter(*pt,s=25,color=c,zorder=3);ax.text(pt[0]+off[0],pt[1]+off[1],lab,color=c)
ax.text(.12,-1.54,'A unit sphere centered at $u$\nmisses the safe component.',ha='center',va='top',fontsize=9)
ax.set_xlim(-1.55,1.65);ax.set_ylim(-1.86,1.35)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'Matplotlib'})
plt.close(fig)
