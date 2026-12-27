from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle
p=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(6.1,2.50))
fig.subplots_adjust(left=.025,right=.975,bottom=.01,top=.89,wspace=.10)
red='#a34132'; blue='#286f91'; edge='#254e4c'; axis='#9bb0aa'
for ax,title in zip(axs,('Euclidean cross','Hyperbolic cross')):
    ax.set(aspect='equal',xlim=(-1.12,1.12),ylim=(-1.12,1.12));ax.axis('off')
    ax.set_title(title,fontsize=11,fontfamily='DejaVu Serif',color='#263f3f',pad=1.5)
for ax,a,hyperbolic in zip(axs,(.86,.75),(False,True)):
    if hyperbolic:
        ax.add_patch(Circle((0,0),1,fill=False,edgecolor='#81918c',lw=0.9))
    ax.plot([-a,a],[0,0],lw=.95,ls=(0,(2,2)),color=axis,zorder=1)
    ax.plot([0,0],[-a,a],lw=.95,ls=(0,(2,2)),color=axis,zorder=1)
    for sign in (-1,1):
        if not hyperbolic:
            ax.plot([sign*a,0],[0,sign*a],lw=2.3,color=edge,zorder=2)
        else:
            c=(1+a*a)/(2*a);rad=math.sqrt(2*c*c-1)
            t=np.linspace(math.atan2(-c,a-c),math.atan2(a-c,-c),120)
            ax.plot(sign*(c+rad*np.cos(t)),sign*(c+rad*np.sin(t)),lw=2.3,color=edge,zorder=2)
            m=c-rad/math.sqrt(2)
            ax.plot([0,m*sign],[0,m*sign],lw=1.15,color='#b27c25',zorder=2)
            ax.scatter([m*sign],[m*sign],s=11,facecolor='white',edgecolor='#9a6d25',zorder=4)
        ax.scatter([sign*a],[0],s=52,marker='o',facecolor=red,edgecolor='white',lw=.8,zorder=4)
        ax.scatter([0],[sign*a],s=50,marker='s',facecolor=blue,edgecolor='white',lw=.8,zorder=4)
    ax.scatter([0],[0],s=11,color='#202a2b',zorder=4)
    ax.text(.05,-.13,'o',fontsize=11,fontfamily='DejaVu Serif',style='italic',ha='left',va='center')
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.045)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.045)
plt.close(fig)
