"""One sign jump per incident colour, shown on a five-edge star."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
navy='#253b54';teal='#08786e'; rust='#a74324'
fig,axes=plt.subplots(1,2,figsize=(8,2.7))
for j,ax in enumerate(axes):
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set(xlim=(-2,2),ylim=(-.50,2.15))
    for k,c in enumerate([teal,teal,rust,rust,navy]):
        t=np.deg2rad(162-36*k)
        x,y=np.cos(t)*1.6,np.sin(t)*1.6
        forced=k%2==0
        if j==1 and not forced:c='#778493'
        ax.plot([0,x],[0,y],color=c,lw=2,ls='-' if not j or forced else '--')
        ax.scatter([x],[y],s=40,color=c,zorder=3)
        ax.text(x*1.21,y*1.21,'$w_'+str(k+1)+'$',ha='center',va='center',color=navy,fontsize=12)
        ax.text(.60*x,.60*y,'?' if j and not forced else str(1+k//2),ha='center',va='center',color=c,fontsize=11,bbox=dict(facecolor='white',edgecolor='none',pad=1))
    ax.scatter([0],[0],s=50,color=navy,zorder=4)
    ax.text(0,-.27,'$v$',color=navy,ha='center',fontsize=12)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01,wspace=.10)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
