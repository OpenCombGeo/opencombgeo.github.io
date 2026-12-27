"""Generate the schematic illustration. No numerical claim depends on it."""
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from pathlib import Path
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Serif'})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.85),gridspec_kw={'width_ratios':[1.1,1.]})
ax=axs[0]
r=1/math.sqrt(2)
a=np.array([r,0.])
p=np.array([0.,r])
phi=3*math.pi/4
ang=np.linspace(phi-.18,phi+.18,80)
arc=a[:,None]+np.stack([np.cos(ang),np.sin(ang)])
pnew=np.array([a+[math.cos(phi+t),math.sin(phi+t)] for t in [-.13,.13]])
ax.add_patch(Circle((0,0),r,fill=False,color='#8b949e',ls=(0,(3,3)),lw=1.1))
ax.add_patch(Circle(a,1,fill=False,color='#91a5a2',lw=.8))
ax.plot(arc[0],arc[1],color='#0b7169',lw=2.1)
for pt in pnew:
    ax.plot([a[0],pt[0]],[a[1],pt[1]],color='#446f80',lw=.9)
    ax.scatter(*pt,s=27,color='#0b7169',zorder=4)
ax.scatter(*a,s=35,color='#24384b',zorder=5)
ax.scatter(*p,s=60,facecolor='white',edgecolor='#24384b',linewidth=1.2,zorder=6)
ax.text(a[0]+.06,a[1]-.08,'$a$',color='#24384b')
ax.annotate('$p$ (repeated)',xy=p,xytext=(-.78,1.05),arrowprops={'arrowstyle':'-', 'color':'#6d747c'},ha='left')
ax.annotate('distinct positions',xy=pnew[1],xytext=(-1.0,.38),arrowprops={'arrowstyle':'-', 'color':'#0b7169'},ha='left',color='#0b7169')
ax.text(.47,-.61,'initial sphere',rotation=0,ha='center',color='#747b83',fontsize=8)
ax.set(xlim=(-1.06,1.80),ylim=(-1.07,1.22),aspect='equal')
ax.axis('off')
ax=axs[1]
t=np.arange(3,10)
ax.plot(t,t+1,marker='o',label='Maximum degree',color='#0b7169',lw=1.8)
ax.plot(t,2*t-1,marker='s',label='Degeneracy',color='#395c87',lw=1.8)
ax.plot(t,2*t+1,ls='--',color='#8c969d',lw=1.15,label='Earlier degeneracy rank bound')
ax.set_xlabel('Graph parameter ($d$ or $k$)')
ax.set_ylabel('Dimension')
ax.set_xticks(t);ax.set_yticks([4,8,12,16,20])
ax.grid(axis='y',alpha=.16)
ax.spines[['top','right']].set_visible(False)
ax.legend(frameon=False,fontsize=7.6,loc='upper left')
fig.tight_layout(pad=.4,w_pad=1.15)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
