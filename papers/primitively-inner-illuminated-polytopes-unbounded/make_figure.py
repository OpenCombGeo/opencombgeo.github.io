"""Incidence schematic. Not a low-dimensional realization of the theorem."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

fig,ax=plt.subplots(1,2,figsize=(8.4,3.8))
# Project the moment curve onto (t,t^2).
t=np.linspace(-2.2,2.2,300)
ax[0].plot(t,t*t,color='#c5ccd3',lw=1.4)
ts=np.array([-2.0,-1.62,-.83,-.45,.45,.83,1.62,2.0])
for j in range(4):
    T=ts[2*j:2*j+2]; p=np.vstack([T,T*T]).T
    color='#2b756c' if j in [0,2] else '#8b959f'
    ax[0].plot(*p.T,color=color,lw=2.2,zorder=2)
    ax[0].scatter(*p.T,c=color,s=32,zorder=3)
    mid=p.mean(axis=0)
    ax[0].scatter(*mid,c=color,s=18,marker='x',zorder=4)
    ax[0].annotate('$c_'+str(j+1)+'$',mid+np.array([0,.27]),ha='center',fontsize=10,color=color)
ax[0].text(-2.1,4.7,'Two selected pairs',color='#2b756c',fontsize=11)
ax[0].set_xlim(-2.35,2.35);ax[0].set_ylim(-.3,5.1)
ax[0].set_xlabel('$t$');ax[0].set_ylabel('$t^2$',rotation=0,labelpad=13)
for sp in ['top','right']:ax[0].spines[sp].set_visible(False)
ax[0].set_xticks([]);ax[0].set_yticks([])
ax[0].set_title('Projected base moment curve',fontsize=11)

theta=np.arange(8)*np.pi/4+np.pi/8
p=np.column_stack([np.cos(theta),np.sin(theta)])
for i in range(8):
    for j in range(i+1,8):
        if j-i==4:
            ax[1].plot(*p[[i,j]].T,color='#c57626',ls='--',lw=1.6,zorder=3)
        else:
            ax[1].plot(*p[[i,j]].T,color='#4c8792',lw=.8,alpha=.72,zorder=1)
ax[1].scatter(*p.T,color='#273d4c',s=34,zorder=4)
ax[1].set_aspect('equal');ax[1].set_xlim(-1.15,1.15);ax[1].set_ylim(-1.15,1.15)
ax[1].axis('off');ax[1].set_title('Required incidence (schematic)',fontsize=11)
ax[1].legend(handles=[Line2D([0],[0],color='#4c8792',label='Exposed edge'),
                      Line2D([0],[0],color='#c57626',ls='--',label='Inner diagonal')],
             loc='lower center',bbox_to_anchor=(.5,-.13),frameon=False,ncol=2,fontsize=9)
fig.subplots_adjust(left=.09,right=.98,bottom=.18,top=.9,wspace=.25)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
