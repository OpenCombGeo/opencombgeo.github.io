"""Draw clipped and rounded square corners at two scales."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
here=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,3,figsize=(7.1,2.4),gridspec_kw={'wspace':.23})
for ax in axes:
    ax.set_aspect('equal'); ax.set_xticks([]);ax.set_yticks([])
    for spine in ax.spines.values():spine.set_visible(False)
# Original tile and two possible modifications on opposite corners for comparison.
e=.48; ax=axes[0]
ax.add_patch(mpatches.Rectangle((-1,-1),2,2,facecolor='#e4f0ed',edgecolor='#778784',linestyle='--',linewidth=1.1))
clip=np.array([[-1,-1],[1,-1],[1,1-e],[1-e,1],[-1,1]])
ax.add_patch(mpatches.Polygon(clip,closed=True,facecolor='#a9d1c8',edgecolor='none'))
arc=np.column_stack((-1+e+e*np.cos(np.linspace(np.pi,1.5*np.pi,80)), -1+e+e*np.sin(np.linspace(np.pi,1.5*np.pi,80))))
# White removed rounded corner patch from lower-left.
ax.add_patch(mpatches.Polygon(np.vstack([[-1,-1],arc,[-1,-1]]),closed=True,facecolor='white',edgecolor='none'))
ax.plot([1-e,1],[1,1-e],color='#125f56',lw=2);ax.plot(arc[:,0],arc[:,1],color='#125f56',lw=2)
ax.plot([-1,1,1], [1,1,-1], ls='--',color='#778784',lw=1,alpha=.7)
ax.annotate('clipped',xy=(.78,.78),xytext=(-.2,1.21),fontsize=9,arrowprops=dict(arrowstyle='-',color='#4b5553',lw=.8))
ax.annotate('rounded',xy=(-.86,-.86),xytext=(-1.12,-1.34),fontsize=9,arrowprops=dict(arrowstyle='-',color='#4b5553',lw=.8))
ax.set_xlim(-1.4,1.4);ax.set_ylim(-1.45,1.45);ax.set_title('Original square',fontsize=10)
# Scaled square corner at origin: both modifications are inscribed in Q=(-∞,0]^2.
ax=axes[1];xmin=-2.2;ymin=-2.2;hi=.38
clip=np.array([[xmin,ymin],[0,ymin],[0,-1],[-1,0],[xmin,0]])
ax.add_patch(mpatches.Polygon(clip,closed=True,facecolor='#a9d1c8',edgecolor='none'))
ax.plot([xmin,-1,0,0],[0,0,-1,ymin],color='#125f56',lw=2)
ax.plot([-1,0,0],[0,0,-1],ls='--',color='#778784',lw=1.1)
ax.plot([0,-1],[ -1,0],color='#125f56',lw=2)
ax.plot([0],[0],'o',ms=3,color='#778784')
ax.annotate('135°',xy=(0,-1),xytext=(-.88,-1.73),fontsize=10,arrowprops=dict(arrowstyle='-',color='#526865',lw=.7))
ax.text(-.5,.1,'1',ha='center',fontsize=9)
ax.set_xlim(xmin,hi);ax.set_ylim(ymin,hi);ax.set_title('Clipped limit',fontsize=10)
ax=axes[2];theta=np.linspace(0,np.pi/2,120); arc=np.column_stack((-1+np.cos(theta),-1+np.sin(theta)))
# right/lower -> top/left boundary
poly=np.vstack([[xmin,ymin],[0,ymin],arc,[xmin,0]])
ax.add_patch(mpatches.Polygon(poly,closed=True,facecolor='#a9d1c8',edgecolor='none'))
ax.plot([0,0],[ymin,-1],color='#125f56',lw=2);ax.plot(arc[:,0],arc[:,1],color='#125f56',lw=2);ax.plot([-1,xmin],[0,0],color='#125f56',lw=2)
ax.plot([-1,0,0],[0,0,-1],ls='--',color='#778784',lw=1.1)
ax.plot([0],[0],'o',ms=3,color='#778784');ax.plot([-1],[-1],'o',ms=3,color='#125f56')
ax.plot([-1,-1+2**-.5],[-1,-1+2**-.5],color='#526865',lw=1,ls=':');ax.text(-.85,-.56,'1',fontsize=9)
ax.set_xlim(xmin,hi);ax.set_ylim(ymin,hi);ax.set_title('Rounded limit',fontsize=10)
fig.subplots_adjust(left=.01,right=.99,top=.89,bottom=.01)
fig.savefig(here/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(here/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
