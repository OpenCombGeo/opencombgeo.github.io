"""The sign pentagon and the equal-weight circle in a four-simplex boundary."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
navy='#253b54';teal='#08786e'; rust='#a74324'
fig,axes=plt.subplots(1,2,figsize=(7.1,2.65))
ang=np.pi/2-np.arange(5)*2*np.pi/5
P=np.column_stack([np.cos(ang),np.sin(ang)])
for k,ax in enumerate(axes):
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set(xlim=(-1.51,1.51),ylim=(-1.14,1.32))
    for i,(x,y) in enumerate(P):
        if not k:ax.plot(*P[[i,(i+2)%5]].T,color=rust,lw=1.1,ls='--')
        ax.plot(*P[[i,(i+1)%5]].T,color=teal if k else navy,lw=1.8)
        ax.scatter([x],[y],s=26,color=teal if k else navy,zorder=4)
        label=''.join(str((i+j)%5) for j in range(3)) if k else str(i)
        ax.text(x*(1.26 if k else 1.17),y*1.19,label,ha='center',va='center',color=navy,fontsize=12)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01,wspace=.04)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=205)
