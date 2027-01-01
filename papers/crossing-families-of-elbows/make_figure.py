"""A four-elbow matching in two stages."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
navy='#253b54';teal='#08786e'; rust='#a74324'
fig,axes=plt.subplots(1,2,figsize=(8,3.05))
pairs=[((10,2.4),(2,0)),((9,3.55),(4,1)),((3,4.7),(8,1.45)),((1,5.85),(6,.55))]
for ax,n in zip(axes,(2,4)):
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set(xlim=(.35,10.65),ylim=(-.36,6.8))
    ax.plot([.7,10.3],[1.9,1.9],ls='--',color='#90a1b0',lw=.8)
    for i,((x,y),(u,v)) in enumerate(pairs):
        color=teal if i<2 else rust
        if i<n:ax.plot([x,u,u],[y,y,v],color=color,lw=1.7)
        ax.scatter([x,u],[y,v],s=26,color=color if i<n else 'white',edgecolors=color,lw=1.3,zorder=4)
        ax.text(x,y+.28,str(i+1),ha='center',color=navy,fontsize=11)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01,wspace=.10)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
