"""Explanatory schematic of the witness used in the operator proof."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from matplotlib.patches import FancyArrowPatch

p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','pdf.fonttype':42})
ink='#25343b';teal='#126b62';muted='#557b76';pale='#dbece8'
fig,ax=plt.subplots(figsize=(7.1,2.7),dpi=220)
fig.patch.set_facecolor('white'); ax.set(xlim=(0,7.1),ylim=(0,2.7),aspect='equal');ax.axis('off')
# Orthogonal frame in perspective: projected spanning plane x,y and its normal z.
o=np.array([1.50,1.15]); vx=np.array([.89,-.42]); vy=np.array([-.86,-.42]); vz=np.array([0.,1.20])
plane=np.array([o-.40*vx-.40*vy,o+1.05*vx-.40*vy,o+1.05*vx+1.05*vy,o-.40*vx+1.05*vy])
ax.add_patch(mpatches.Polygon(plane,facecolor=pale,edgecolor=muted,linewidth=1.0,alpha=.84))
for v,lab,offs in [(vx,r'$x$',(.11,-.04)),(vy,r'$y$',(-.17,-.04)),(vz,r'$z$',(.12,.06))]:
 ax.add_patch(FancyArrowPatch(o,o+v,arrowstyle='-|>',mutation_scale=12,linewidth=1.6,color=ink if lab!=r'$z$' else teal,zorder=4))
 ax.text(*(o+v+np.array(offs)),lab,fontsize=15,color=ink if lab!=r'$z$' else teal,ha='center',va='center')
ax.plot(*o,'o',ms=3,color=ink,zorder=5)
ax.text(1.50,.08,r'$z^\perp=\operatorname{span}(x,y)$',ha='center',fontsize=11.4,color=muted)
# Two representations of the same witness, with enough spacing for labels.
ax.plot([3.05,3.05],[.20,2.48],color='#b4c6c2',lw=.8)
for cy,heading,l1,l2 in [(1.98,'Projection witness (coordinate in J)',r'$f(x,y)=\operatorname{span}(z)$',r'$f(z,v)\subseteq z^\perp$'),(.83,'Quaternion witness (coordinate in I)',r'$q_{xy}=\pm(0,z)$',r'$q_{zv}\in\mathbb{R}\oplus z^\perp$')]:
 ax.text(3.28,cy+.43,heading,fontsize=10.4,fontweight='semibold',color=ink,va='top')
 ax.plot([3.30,3.52],[cy,cy],color=teal,lw=3.0,solid_capstyle='round');ax.text(3.62,cy,l1,color=teal,fontsize=13,va='center')
 ax.plot([3.30,3.52],[cy-.40,cy-.40],color=muted,lw=3.0,solid_capstyle='round');ax.text(3.62,cy-.40,l2,color=ink,fontsize=13,va='center')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Orthogonal projection and quaternion witness','Creator':'OpenCombGeo figure generator','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180)
plt.close(fig)
