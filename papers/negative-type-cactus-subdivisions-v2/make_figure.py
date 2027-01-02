#!/usr/bin/env python3
"""A schematic of the aligned positions on a subdivided theta."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':11})
fig,ax=plt.subplots(figsize=(6,2.95),dpi=210)
for A,sign,col in [(4,0,'#21618c'),(8,1,'#943126'),(8,-1,'#117864')]:
    t=np.linspace(0,1,400)
    ax.plot(t,sign*.55*np.sin(np.pi*t),color='#65727c',lw=1.5,zorder=1)
    p=np.arange(A+1)/A
    ax.scatter(p,sign*.55*np.sin(np.pi*p),s=16,color='#65727c',zorder=2)
    orig=np.arange(0,A+1,4)/A
    ax.scatter(orig,sign*.55*np.sin(np.pi*orig),s=45,marker='s',edgecolors='#263238',facecolors='white',linewidth=1,zorder=3)
    inds=np.array([0,1,2]) if sign==0 else np.array([6,5,4])
    coords=inds/A
    ys=sign*.55*np.sin(np.pi*coords)
    ax.scatter(coords,ys,s=46,color=col,edgecolors='white',linewidth=.65,zorder=4)
    symbol='x' if sign==0 else ('y' if sign==1 else 'z')
    for j,(xx,yy) in enumerate(zip(coords,ys)):
        ax.annotate(f'${symbol}_{j}$',(xx,yy),xytext=(0,12 if sign==1 else -17),textcoords='offset points',ha='center',color=col,fontsize=11)
ax.annotate('$u$',(0,0),xytext=(-13,6),textcoords='offset points',ha='center')
ax.annotate('$v$',(1,0),xytext=(12,6),textcoords='offset points',ha='center')
ax.set_xlim(-.12,1.12);ax.set_ylim(-.76,.76);ax.set_axis_off()
fig.subplots_adjust(left=.01,right=.99,top=.995,bottom=.005)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=210,facecolor='white',metadata={'Software':'OpenCombGeo: matplotlib'})
plt.close(fig)
