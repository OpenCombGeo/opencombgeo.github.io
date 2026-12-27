"""Draw Figure 1 (no numerical proof is required)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':11,'mathtext.fontset':'cm'})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.9),constrained_layout=True)
colors=['#66727a','#2e799a','#9867ac','#d18b3b']
points=np.array([[1,1],[1,0],[0,0],[0,1]])
labels=['$A$','$B$','$C$','$D$']
a=axs[0]; a.set_aspect('equal'); a.set_axis_off()
for i in range(4):
    start,end=points[i],points[(i+1)%4]
    a.add_patch(FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=12,color='#3a4145',linewidth=1.5,shrinkA=13,shrinkB=13))
    a.scatter(*start,s=110,color=colors[i],edgecolor='white',linewidth=1,zorder=3)
    off=np.array([.16 if start[0] else -.16,.12 if start[1] else -.12])
    a.text(*(start+off),labels[i],ha='center',va='center',fontsize=13)
a.set(xlim=(-.48,1.48),ylim=(-.37,1.42),title='Source: closed unit square')
a=axs[1]; a.set_aspect('equal'); a.set_axis_off()
angles=np.pi/2-np.arange(4)*np.pi/2
p=np.array([np.cos(angles),np.sin(angles)]).T
for i in range(4):
    a.add_patch(FancyArrowPatch(p[i],p[(i+1)%4],connectionstyle='arc3,rad=-0.42',arrowstyle='-|>',mutation_scale=12,color='#3a4145',linewidth=1.5,shrinkA=12,shrinkB=12))
    a.scatter(*p[i],s=110,color=colors[i],edgecolor='white',linewidth=1,zorder=3)
    a.text(*(p[i]*1.23),f'${i}$',ha='center',va='center',fontsize=13)
a.text(0,0,'$+1$ on every edge',ha='center',va='center',fontsize=11)
a.set(xlim=(-1.5,1.5),ylim=(-1.45,1.5),title='Target: first coordinate modulo four')
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=440,facecolor='white')
