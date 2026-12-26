import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/ocg-rational-dimension-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Ellipse
from itertools import combinations
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
teal='#17665f'; orange='#c07543'; navy='#243b46'
fig,axs=plt.subplots(1,2,figsize=(8.8,3.8),gridspec_kw={'width_ratios':[1.2,1]})
ax=axs[0]
ax.set_aspect('equal')
ax.set_xlim(-2.2,2.4);ax.set_ylim(-2.04,2.4);ax.axis('off')
ax.set_title('Orthogonal decomposition',weight='bold',color=navy,pad=6)
ax.annotate('',(2.16,-.65),(-2.05,-.65),arrowprops=dict(arrowstyle='->',color=navy,lw=1.6))
ax.text(2.10,-.99,r'$L$',ha='right',color=navy)
for c,col,lab,circ in [((-1.15,-.65),teal,'1','U'),((1.12,-.65),orange,'2','V')]:
    cx,cy=c
    e=Ellipse((cx,cy),1.25,2.6,angle=0,facecolor=col,alpha=.065,edgecolor=col,lw=1.4)
    ax.add_patch(e)
    ax.scatter([cx],[cy],color=col,s=22,zorder=4)
    ax.text(cx,cy-.34,r'$c_'+lab+'$',color=col,ha='center')
    ax.annotate('',(cx,cy+1.25),(cx,cy),arrowprops=dict(arrowstyle='->',color=col,lw=1.1))
    # Three points in a short arc; chart is schematic, not a simultaneous plane projection.
    theta=np.array([np.pi/2-.38,np.pi/2,np.pi/2+.38])
    xx=cx+.625*np.cos(theta); yy=cy+1.3*np.sin(theta)
    ax.scatter(xx,yy,s=27,facecolor=col,edgecolor='white',linewidth=.65,zorder=5)
    ax.text(cx,cy+1.56,('first triple' if lab=='1' else 'second triple'),ha='center',color=col,fontsize=9)
    ax.text(cx+.41,cy+.43,'$'+('u' if lab=='1' else 'v')+'$',color=col)
    ax.text(cx,cy-0.75,r'$'+circ+'$',ha='center',color=col)
ax.text(0,1.98,r'$T=L\oplus U\oplus V$',ha='center',fontsize=12,color=navy)
ax.text(0,1.50,r'$B(c_1,c_2)=C$',ha='center',color=navy)
ax=axs[1];ax.set_title('An eight-vertex witness in dimension six',weight='bold',color=navy,fontsize=10,pad=6);ax.set_aspect('equal');ax.axis('off')
ax.set_xlim(-1.85,1.85);ax.set_ylim(-1.7,1.75)
# Layout emphasizes the independent triples versus singleton anchors.
points=np.array([[-.48,1.16],[.48,1.16],
                 [-1.25,.25],[-1.40,-.48],[-.87,-1.07],
                 [1.25,.25],[1.40,-.48],[.87,-1.07]])
parts=[0,1,2,2,2,3,3,3];cols=[navy,navy,teal,teal,teal,orange,orange,orange]
for i,j in combinations(range(8),2):
    if parts[i]!=parts[j]:
        ax.plot(points[[i,j],0],points[[i,j],1],color='#a4b7b9',lw=.8,alpha=.80,zorder=1)
ax.scatter(points[:,0],points[:,1],s=90,c=cols,edgecolor='white',linewidth=1,zorder=3)
ax.text(0,1.48,'two singleton vertices',ha='center',color=navy,fontsize=9)
ax.text(-1.07,-1.43,'first triple',ha='center',color=teal,fontsize=9)
ax.text(1.07,-1.43,'second triple',ha='center',color=orange,fontsize=9)
ax.text(0,-1.68,r'$K_{1,1,3,3}$',ha='center',color=navy,fontsize=11)
fig.tight_layout(pad=1.1,w_pad=1.6)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
