from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7.1,2.4))
xs=[.5,1.8,3.1,4.4,5.7]
ys={'p':1.4,'q':.45}
for i,x in enumerate(xs):
    ax.plot([x,x],[ys['q'],ys['p']],lw=3,color='#25745f',solid_capstyle='round',zorder=1)
# An illustrative bipartite cross-edge pattern; no geometric realization is asserted.
for i,j in [(0,2),(2,0),(2,4),(1,3),(4,1),(3,2)]:
    ax.plot([xs[i],xs[j]],[ys['p'],ys['q']],lw=.9,color='#9aa9ad',ls=(0,(3,3)),zorder=0)
complete={0,2,4}
keep={(i,'p') for i in range(5)}|{(i,'q') for i in complete}
for i,x in enumerate(xs):
    for side,y in ys.items():
        yes=(i,side) in keep
        ax.scatter([x],[y],s=90,facecolors='#326b8d' if yes else 'white',edgecolors='#326b8d' if yes else '#a7b3b6',linewidths=1.6,zorder=3)
        ax.text(x,y+(.18 if side=='p' else -.18),rf'${side}_{i+1}$',ha='center',va='center',fontsize=10,color='#263238' if yes else '#819096')
    if i in complete:
        arrow=FancyArrowPatch((x+.21,ys['q']+.08),(x+.21,ys['p']-.08),arrowstyle='-|>',mutation_scale=12,lw=1.15,color='#a35d2c')
        ax.add_patch(arrow)
        ax.text(x+.29,.91,rf'$u_{i+1}$',fontsize=9,color='#955323',va='center')
ax.text(.5,1.93,'Complete pairs: both endpoints retained',fontsize=10,color='#326b8d',ha='left')
ax.text(.5,.04,'Other pairs: one endpoint retained',fontsize=10,color='#52656a',ha='left')
handles=[Line2D([0],[0],color='#25745f',lw=3,label='Heavy pair'),Line2D([0],[0],color='#9aa9ad',lw=.9,ls='--',label='Cross short edge'),Line2D([0],[0],marker='o',ls='',color='#326b8d',markersize=7,label='Retained endpoint'),Line2D([0],[0],marker='o',ls='',markerfacecolor='white',markeredgecolor='#a7b3b6',markersize=7,label='Discarded endpoint')]
fig.legend(handles=handles,ncol=4,loc='lower center',bbox_to_anchor=(.5,.035),frameon=False,fontsize=8,handlelength=1.6,columnspacing=1.5)
ax.set_xlim(.08,6.2); ax.set_ylim(-.12,2.08); ax.axis('off')
fig.subplots_adjust(left=.025,right=.985,top=.98,bottom=.225)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180)
