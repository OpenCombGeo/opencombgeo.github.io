"""Generate the illustrative, two-dimensional transport schematic."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyArrowPatch

out = Path(__file__).resolve().parent
fig, ax = plt.subplots(figsize=(6, 3.65), layout='constrained')
v = [(1., 0.), (-.5, math.sqrt(3)/2), (-.5, -math.sqrt(3)/2)]
tri = Polygon(v, closed=True, facecolor='#fafcfa', edgecolor='#2a4744', linewidth=1.5)
ax.add_patch(tri)
disk = Circle((.5,0), .5, facecolor='#b4d7ca', edgecolor='#338476', lw=1.2, alpha=.7)
disk.set_clip_path(tri)
ax.add_patch(disk)
ax.add_patch(Circle((0,0),.26,facecolor='none',edgecolor='#778783',linestyle='--',linewidth=1.2))
q=(-.15,-.11)
lam=.30
p=((1-lam)*q[0]+lam,(1-lam)*q[1])
ax.plot([q[0],1],[q[1],0], color='#93a6a0',lw=1,ls=':')
ax.add_patch(FancyArrowPatch(q,p,arrowstyle='-|>',mutation_scale=12,color='#126655',linewidth=2,shrinkA=5,shrinkB=5))
ax.scatter([0,q[0],p[0],1],[0,q[1],p[1],0],s=[15,32,32,36],color=['#667777','#223833','#126655','#223833'],zorder=4)
ax.text(-.015,.026,'$0$',fontsize=12,ha='right',va='bottom')
ax.text(q[0]-.05,q[1]-.06,'$q$',fontsize=14,ha='right',va='top')
ax.text(p[0]+.045,p[1]-.06,'$p=F(q)$',fontsize=12,ha='left',va='top',color='#126655')
ax.text(1.055,.035,'$v_i$',fontsize=14,ha='left',va='center')
ax.annotate('Sufficient cap region',xy=(.46,.22),xytext=(.52,.62),
            ha='left',va='center',fontsize=10,color='#126655',
            arrowprops=dict(arrowstyle='-',lw=.9,color='#126655'))
ax.annotate('Radial cutoff',xy=(-.14,.22),xytext=(-.57,.70),
            ha='right',va='bottom',fontsize=10,color='#536c65',
            arrowprops=dict(arrowstyle='-',lw=.85,color='#778783'))
ax.set(xlim=(-1.20,1.30),ylim=(-.93,.93),aspect='equal')
ax.axis('off')
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
