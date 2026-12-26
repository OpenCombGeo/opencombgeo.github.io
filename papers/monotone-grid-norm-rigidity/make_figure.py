from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

p = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif', 'mathtext.fontset':'stix',
                     'font.size':10, 'pdf.fonttype':42, 'savefig.dpi':180})
fig, axes = plt.subplots(1,2,figsize=(6.1,2.05),gridspec_kw={'width_ratios':[1.25,1]})
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.93,wspace=.22)
blue='#31596b'; orange='#a96338'; ink='#33424a'; pale='#a8b2b7'
ax=axes[0]
k=5
for x in range(k+1):
    ax.plot([x,x],[0,1],color=pale,lw=.75,zorder=1)
ax.plot([0,k,k],[0,0,1],color=blue,lw=2.1,zorder=2)
ax.plot([0,0,k],[0,1,1],color=orange,lw=2.1,zorder=2)
for y in [0,1]:
    ax.scatter(range(k+1),[y]*(k+1),s=12,color=ink,zorder=3)
ax.scatter([0,k],[0,1],s=35,color=ink,zorder=4)
ax.text(-.04,-.20,r'$0$',ha='right',va='top',fontsize=11)
ax.text(k+.08,1.16,r'$ke_h+e_i$',ha='right',va='bottom',fontsize=11)
ax.text(k/2,.50,'two independent costs',ha='center',va='center',fontsize=9,
        bbox={'facecolor':'white','edgecolor':'none','pad':2})
ax.set(xlim=(-.48,5.48),ylim=(-.55,1.65),aspect='equal'); ax.axis('off')
ax=axes[1]
# Displacements only: the diagram does not depict a specific limit shape.
O=(0,0); A=(2.7,.76); B=(2.7,-.76); C=(2.7,0)
ax.annotate('',xy=(3.35,0),xytext=O,arrowprops={'arrowstyle':'->','color':pale,'lw':1.1})
ax.plot([O[0],A[0]],[O[1],A[1]],color=blue,lw=1.6)
ax.plot([O[0],B[0]],[O[1],B[1]],color=blue,lw=1.6)
ax.plot([A[0],B[0]],[A[1],B[1]],color=orange,lw=1.4,ls=(0,(4,2)))
ax.scatter([A[0],B[0]],[A[1],B[1]],s=33,color=blue,zorder=4)
ax.scatter(*C,s=40,facecolor='white',edgecolor=orange,lw=1.7,zorder=4)
ax.scatter(*O,s=20,color=ink,zorder=4)
ax.text(-.03,-.12,r'$0$',ha='right',va='top')
ax.text(A[0]+.02,A[1]+.13,r'$\lambda(ke_h+e_i)$',ha='center',va='bottom')
ax.text(B[0]+.02,B[1]-.13,r'$\lambda(ke_h-e_i)$',ha='center',va='top')
ax.text(C[0]+.08,C[1]+.12,r'$\lambda ke_h$',ha='left',va='bottom')
ax.text(.93,.73,r'$\tau(\mathrm{endpoints})\leq1$',ha='center',va='bottom',fontsize=9,color=blue)
ax.text(1.05,-.84,r'$\tau(\mathrm{midpoint})>1$',ha='center',va='top',fontsize=9,color=orange)
ax.set(xlim=(-.28,3.98),ylim=(-1.12,1.12),aspect='equal'); ax.axis('off')
stamp=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,
                                      'Title':'A thin-strip gain and the midpoint obstruction'})
fig.savefig(p/'figure-1.png',metadata={'Software':'OpenCombGeo'})
plt.close(fig)
