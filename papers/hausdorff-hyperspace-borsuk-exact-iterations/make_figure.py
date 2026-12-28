from pathlib import Path
import itertools, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib import rcParams
rcParams.update({'font.family':'DejaVu Serif','font.size':11,'mathtext.fontset':'dejavuserif','pdf.fonttype':42})
p=Path(__file__).parent
fig,ax=plt.subplots(figsize=(6,3.8))
# Two copies of E and three individual vertices, with all cross-group edges.
xy=np.array([[-1.28,.70],[1.28,.70],[-1.67,-.86],[0,-1.36],[1.67,-.86]])
r=[.44,.44,.28,.28,.28]
for i,j in itertools.combinations(range(5),2):
    ax.plot(xy[[i,j],0],xy[[i,j],1],color='#9a6e53',lw=1.35,zorder=1)
labels=[r'$\{A_x:x\in E\}$',r'$\{B_x:x\in E\}$',r'$P_0$',r'$P_1$',r'$P_2$']
for i,(x,y) in enumerate(xy):
    ax.add_patch(Circle((x,y),r[i],facecolor='#e5f0ec' if i<2 else '#fff4e8',edgecolor='#27665c' if i<2 else '#ad643d',lw=1.7,zorder=3))
    ax.text(x,y,labels[i],ha='center',va='center',fontsize=11.2 if i<2 else 13,zorder=4)
ax.text(-1.28,1.26,r'copy of $E$',ha='center',color='#27665c')
ax.text(1.28,1.26,r'copy of $E$',ha='center',color='#27665c')
ax.set_xlim(-2.10,2.10);ax.set_ylim(-1.78,1.46);ax.set_aspect('equal')
ax.axis('off');fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None,'Title':'The five-group complete diameter join'})
fig.savefig(p/'figure-1.png',dpi=180)
plt.close(fig)
