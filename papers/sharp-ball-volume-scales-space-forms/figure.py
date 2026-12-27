"""Illustrate the exact three-center metric obstruction on the unit flat torus."""
from pathlib import Path
import itertools
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

out=Path(__file__).with_name('figure-1.png')
r=0.21
triples=[np.array([[1/6,0.5],[1/2,0.5],[5/6,0.5]]),np.array([[1/3,1/3],[2/3,1/3],[1/2,1/3+np.sqrt(3)/6]])]
colors=['#2d6c5a','#245ba1','#b26c35']
fig,axs=plt.subplots(1,2,figsize=(8.4,4.35),dpi=210,layout='constrained')
for j,(ax,P) in enumerate(zip(axs,triples)):
    ax.set_xlim(0,1);ax.set_ylim(0,1);ax.set_aspect('equal')
    ax.set_xticks([]);ax.set_yticks([])
    for i,(x,y) in enumerate(P):
        for dx,dy in itertools.product([-1,0,1],repeat=2):
            c=Circle((x+dx,y+dy),r,facecolor=colors[i],edgecolor=colors[i],alpha=.20,lw=1.6)
            ax.add_patch(c)
            c=Circle((x+dx,y+dy),r,facecolor='none',edgecolor=colors[i],alpha=.90,lw=1.15)
            ax.add_patch(c)
        ax.plot(x,y,'o',color=colors[i],ms=5,zorder=6)
    if j==0:
        ax.plot([0,1],[.5,.5],':',color='#374151',lw=1,alpha=.7,zorder=3)
    else:
        A=np.vstack((P,P[0]));ax.plot(A[:,0],A[:,1],':',color='#374151',lw=1.05,zorder=4)
        C=P.mean(axis=0);ax.plot(*C,'+',color='#222222',ms=10,mew=1.5,zorder=8)
    for spine in ax.spines.values():spine.set_color('#334155');spine.set_linewidth(1.05)
    ax.set_title(('Wrapping triple','Coherent triangle')[j],fontsize=12,weight='medium',color='#232f32',pad=8)
    ax.set_xlabel(('Empty common intersection','Positive common intersection')[j],fontsize=10,color='#394b50',labelpad=8)
fig.savefig(out,dpi=210,bbox_inches='tight',pad_inches=.09,facecolor='white')
