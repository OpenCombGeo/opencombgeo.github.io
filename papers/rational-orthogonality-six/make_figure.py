from itertools import combinations
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

p=Path(__file__).resolve().parent
teal='#004646'; gray='#a5a9ae'; dark='#263745'; light='#f2f5f4'
fig,axs=plt.subplots(1,2,figsize=(7.6,3.55))
for ax,axis in zip(axs,[False,True]):
    active=range(5 if axis else 6)
    # Adjacent highlighted vertices at upper left and upper right.
    th=np.linspace(np.pi/2+np.pi/len(active),np.pi/2+np.pi/len(active)-2*np.pi,len(active),endpoint=False)
    pts={i:np.array([np.cos(t),np.sin(t)]) for i,t in zip(active,th)}
    for i,j in combinations(active,2):
        hit=(i in (0,1) or j in (0,1))
        a,b=pts[i],pts[j]
        ax.plot([a[0],b[0]],[a[1],b[1]],color=teal if hit else gray,
                lw=1.65 if hit else 1.0,ls='-' if hit else '--',
                alpha=.86 if hit else .75,zorder=1)
    for i,xy in pts.items():
        center=i in (0,1)
        ax.scatter(*xy,s=325,facecolors=teal if center else 'white',edgecolors=teal if center else gray,
                   linewidths=1.6,zorder=3)
        ax.text(*xy,str(i+1),ha='center',va='center',fontsize=10,color='white' if center else dark,zorder=4)
    if axis:
        ax.scatter(0,-1.47,s=300,facecolors=light,edgecolors=dark,linewidths=1.4,zorder=3)
        ax.text(0,-1.47,'$v$',ha='center',va='center',fontsize=12,color=dark,zorder=4)
    ax.set_title('One axis' if axis else 'No axis',fontweight='semibold',fontsize=12,color=dark,pad=8)
    ax.set_xlim(-1.35,1.35);ax.set_ylim(-1.75,1.35);ax.set_aspect('equal');ax.axis('off')
    ax.text(0,-1.82,'7 double pairs + axis' if axis else '9 double pairs',
            fontsize=10,ha='center',va='top',color=dark)
fig.subplots_adjust(left=.06,right=.94,top=.9,bottom=.18,wspace=.25)
fig.legend(handles=[Line2D([0],[0],color=teal,lw=2,label='Double omitted pair'),
                    Line2D([0],[0],color=gray,lw=1.2,ls='--',label='Missing pair')],
           loc='lower center',ncol=2,frameon=False,fontsize=9,bbox_to_anchor=(.5,.015))
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.09)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.09)
