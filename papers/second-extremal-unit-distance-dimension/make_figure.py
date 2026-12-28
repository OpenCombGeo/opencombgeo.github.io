from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
import numpy as np
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42,'axes.linewidth':.6})
fig,axs=plt.subplots(1,2,figsize=(8.6,3.2),gridspec_kw={'width_ratios':[1,1.3]})
ax=axs[0]
ax.set_xlim(0,5);ax.set_ylim(-.3,4);ax.set_aspect('equal');ax.axis('off')
ax.text(2.5,3.68,'Complement of the obstruction',ha='center',weight='bold',fontsize=11)
blue='#276789';red='#b64c3c';gray='#646d70';green='#46785a'
for j,c in enumerate([(1.35,2.1),(3.65,2.1)]):
    pts=np.array(c)+.78*np.array([(0,1),(-np.sqrt(3)/2,-.5),(np.sqrt(3)/2,-.5)])
    for a,b in [(0,1),(1,2),(2,0)]:
        ax.plot(pts[[a,b],0],pts[[a,b],1],color=red,lw=2.2,zorder=1)
    ax.scatter(pts[:,0],pts[:,1],s=63,color='white',edgecolor=red,linewidth=1.6,zorder=2)
    ax.text(c[0],1.22,r'$K_3$',ha='center',color=red,fontsize=11)
ax.scatter([1.66,2.06,2.46,3.34],[.49]*4,s=28,color='white',edgecolor=gray,lw=1.3)
ax.text(2.92,.49,r'$\cdots$',ha='center',va='center',color=gray)
ax.text(2.5,.06,r'$d-3$ isolated vertices',ha='center',color=gray)
ax=axs[1]
ax.set_xlim(-.15,7);ax.set_ylim(-.3,4);ax.axis('off')
ax.text(3.43,3.68,'One triple per group',ha='center',weight='bold',fontsize=11)
for idx,(x,color,nn) in enumerate([(1.1,blue,2),(3.42,green,2),(5.74,red,1)]):
    p=FancyBboxPatch((x-.93,1.56),1.86,.8,boxstyle='round,pad=.09,rounding_size=.08',fc=color+'15',ec=color,lw=1.4)
    ax.add_patch(p)
    for k in range(3):
        ax.add_patch(Circle((x+(.52*(k-1)),1.95),.12,facecolor=color,edgecolor='none'))
    ax.text(x,2.61,r'allowed triple',ha='center',color=color,fontsize=9)
    ax.text(x,1.29,r'$Q_%d$'%(idx+1),ha='center',color=color)
    for k in range(nn):
        ax.scatter(x+(k-(nn-1)/2)*.40,.60,s=64,facecolor='white',edgecolor=color,lw=1.4)
    ax.plot([x,x],[.83,1.13],color=color,lw=1.3)
    ax.text(x,.08,('%d vertices'%nn) if nn!=1 else '1 vertex',ha='center',fontsize=9)
fig.tight_layout(pad=.5)
fig.savefig(P/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
