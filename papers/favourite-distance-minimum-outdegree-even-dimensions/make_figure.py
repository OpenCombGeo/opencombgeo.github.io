"""Illustrate full and partial quarter-turn orbits on a Lenz circle."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
R=1/np.sqrt(2);theta=np.pi/4+np.pi/2*np.arange(4);pts=np.stack([R*np.cos(theta),R*np.sin(theta)],axis=1)
fig,axs=plt.subplots(1,3,figsize=(6.1,2.4))
for ax,occ,label in zip(axs,[(0,1,2,3),(0,1),(0,1,2)],['Full orbit','Adjacent pair','Consecutive triple']):
    ax.add_patch(Circle((0,0),R,facecolor='#f4f9f8',edgecolor='#a7b9b6',lw=1))
    for i in range(4):
        j=(i+1)%4
        if i in occ and j in occ:ax.plot(pts[[i,j],0],pts[[i,j],1],color='#2a8075',lw=2,zorder=2)
    empty=[i for i in range(4) if i not in occ]
    if empty:ax.scatter(pts[empty,0],pts[empty,1],s=38,facecolors='white',edgecolors='#b5c3c0',linewidths=1.2,zorder=3)
    ax.scatter(pts[list(occ),0],pts[list(occ),1],s=37,color='#245f58',zorder=4)
    ax.set_xlim(-.86,.86);ax.set_ylim(-.86,.86);ax.set_aspect('equal');ax.axis('off');ax.set_title(label,pad=2,color='#324644',fontsize=11)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.02,wspace=.04)
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=220,metadata={'Software':'OpenCombGeo'})
