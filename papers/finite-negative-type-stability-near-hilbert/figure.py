from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
p=Path(__file__).parent
fig,axs=plt.subplots(1,2,figsize=(8,2.4),gridspec_kw={'width_ratios':[1.05,1]})
ax=axs[0]
A=np.array([[.2,.35],[.35,.93],[.88,1.08],[1.04,.52]])
B=np.array([[1.83,.60],[2.25,1.03],[2.58,.65],[2.35,.17]])
for points,edges,col in [(A,[(0,1),(1,2),(2,3)],'#276b78'),(B,[(0,1),(1,2),(2,3)],'#985845')]:
    for u,v in edges: ax.plot(*points[[u,v]].T,color=col,lw=1.6)
    ax.scatter(*points.T,c=col,s=25,zorder=3)
ax.plot(*np.vstack([A[3],B[0]]).T,color='#263238',lw=2)
ax.axvline(1.43,ymin=.13,ymax=.84,color='#8d989a',ls='--',lw=1)
ax.text(1.40,.63,r'$e$',ha='center',va='bottom',fontsize=10)
ax.text(.63,.08,r'$C_e$: mass $b_e$',ha='center',color='#276b78',fontsize=10)
ax.text(2.23,-.04,'opposite side',ha='center',color='#985845',fontsize=10)
ax.set(xlim=(0,2.8),ylim=(-.2,1.3),aspect='equal');ax.axis('off');ax.set_title('A separated tree cut',fontsize=10.5)
ax=axs[1]
ax.add_patch(Rectangle((0,0),1.1,1,fc='#d8ebef',ec='#276b78',lw=1.4))
ax.add_patch(Rectangle((1.8,0),1.1,1,fc='#f2e5df',ec='#985845',lw=1.4))
for j,t in enumerate(['$+$','$-$','$+$','$-$']):ax.text(.18+.24*j,.55,t,ha='center',va='center',color='#276b78',fontsize=13)
for j,t in enumerate(['$-$','$+$','$+$','$-$']):ax.text(1.98+.24*j,.55,t,ha='center',va='center',color='#985845',fontsize=13)
ax.annotate('',xy=(1.77,.5),xytext=(1.13,.5),arrowprops={'arrowstyle':'<->','color':'#263238','lw':1.2})
ax.text(1.45,.64,'$B$',ha='center',fontsize=10)
ax.text(.55,-.15,'first block',ha='center',fontsize=9)
ax.text(2.35,-.15,'second block',ha='center',fontsize=9)
ax.text(1.45,1.14,'within each block: $A>B$',ha='center',fontsize=10)
ax.set(xlim=(-.1,3),ylim=(-.3,1.45),aspect='equal');ax.axis('off');ax.set_title('Hadamard groups',fontsize=10.5)
fig.tight_layout(pad=.6)
fig.savefig(p/'figure-1.png',dpi=220,bbox_inches='tight',facecolor='white')
