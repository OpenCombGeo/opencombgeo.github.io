from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Serif','mathtext.fontset':'stix','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(4.5,2.95))
th=np.pi/2-np.arange(6)*np.pi/3
pts=np.c_[np.cos(th),np.sin(th)]
colors={'A':'#006c70','B':'#905837'}
edges=[(1,2,'A',False),(2,3,'B',True),(3,4,'A',False),(4,5,'B',False),(5,6,'A',True),(6,1,'B',False)]
for i,j,name,strong in edges:
    a,b=pts[i-1],pts[j-1]
    ax.plot([a[0],b[0]],[a[1],b[1]],color=colors[name],lw=4.5 if strong else 1.5,solid_capstyle='round',ls='-' if name=='A' else '--',zorder=1)
for i,(x,y) in enumerate(pts,1):
    is_s=i in (1,4)
    circ=Circle((x,y),.13,facecolor='#e4edf0' if is_s else 'white',edgecolor='#263238',lw=1.5,zorder=3)
    ax.add_patch(circ);ax.text(x,y,str(i),ha='center',va='center',fontweight='bold' if is_s else 'normal',zorder=4)
ax.text(0,.15,r'$S=\{1,4\}$',ha='center',va='center',fontsize=11,color='#263238')
ax.text(0,-.17,r'$J=\{2,3,5,6\}$',ha='center',va='center',fontsize=10,color='#263238')
# Place labels near thick vertical edges, with enough space around cycle.
ax.text(-1.04,0,r'$D_{56}$',color=colors['A'],ha='right',va='center')
ax.text(1.04,0,r'$D_{23}$',color=colors['B'],ha='left',va='center')
handles=[Line2D([0],[0],color=colors['A'],lw=2,label=r'$A$'),Line2D([0],[0],color=colors['B'],lw=2,ls='--',label=r'$B$')]
ax.legend(handles=handles,loc='lower center',bbox_to_anchor=(.5,-.05),ncol=2,frameon=False,handlelength=2.3,columnspacing=2.5)
ax.set(xlim=(-1.63,1.63),ylim=(-1.48,1.18),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fixed=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':fixed,'ModDate':fixed,'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
