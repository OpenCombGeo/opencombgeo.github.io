"""Catalogue illustration of the projective-plane radius profile."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':12,'mathtext.fontset':'dejavuserif'})
fig, axs=plt.subplots(1,3,figsize=(8.0,3.8),sharex=True)
colors=['#226565','#41778a','#28595e']
for ax, name, y, color in zip(axs,[r'$\mathbb{C}P^2$',r'$\mathbb{H}P^2$',r'$\mathrm{O}P^2$'],[5,9,17],colors):
    ax.plot([.04,1],[y,y],lw=3,color=color,solid_capstyle='round')
    ax.scatter([0,1],[y,y],s=58,facecolors='white',edgecolors=color,linewidths=2,zorder=3)
    ax.scatter([1],[y+1],s=68,facecolors=color,edgecolors=color,zorder=4)
    ax.plot([1,1],[y+.08,y+.92],ls=(0,(3,3)),color=color,alpha=.5,lw=1.5)
    ax.set_title(name,fontsize=19,pad=12,color='#163f43')
    ax.set_xlim(-.09,1.10);ax.set_ylim(y-.65,y+1.55)
    ax.set_xticks([0,1],[r'$0$',r'$\pi/2$']);ax.set_yticks([y,y+1]); ax.tick_params(length=0,pad=6)
    ax.spines[['top','right']].set_visible(False)
    ax.spines[['left','bottom']].set_color('#aab8bc')
    ax.yaxis.grid(True,ls=':',alpha=.3)
    ax.set_xlabel(r'$r$',labelpad=3)
axs[0].set_ylabel(r'$\beta(B(p,r))$',labelpad=4)
fig.suptitle('Metric dimensions of projective open balls',fontsize=17,color='#183f43',y=.975)
fig.subplots_adjust(left=.095,right=.96,bottom=.17,top=.76,wspace=.31)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=190,bbox_inches='tight',facecolor='white')
plt.close(fig)
