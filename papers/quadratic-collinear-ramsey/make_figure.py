#!/usr/bin/env python3
"""Schematic for quadratic interpolation and the sparse replica pairs."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams
rcParams.update({'font.family':'serif','mathtext.fontset':'cm','pdf.fonttype':42})
dest=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(7.1,1.93),gridspec_kw={'width_ratios':[1.08,1]})
for ax in axs: ax.set_aspect('equal'); ax.axis('off')
ax=axs[0]
X=(-1.1,0);Y=(1.1,0);Z=(0,1.20)
ax.plot([X[0],Y[0]],[0,0],color='#999999',lw=.8,ls=':')
for name,(vx,vy) in [('X',X),('Y',Y)]:
    ax.plot([vx,Z[0]],[vy,Z[1]],color='#33434a',lw=1.5)
    u=.42
    cx,cy=(1-u)*vx+u*Z[0],(1-u)*vy+u*Z[1]
    ax.scatter(cx,cy,s=30,color='#33434a',zorder=4)
    ax.text(cx+(-.08 if name=='X' else .08),cy+.025,'$m_{e,'+name+'}$',ha='right' if name=='X' else 'left',va='center',fontsize=12)
    ax.scatter(vx,vy,s=40,facecolor='white',edgecolor='#33434a',lw=1.2,zorder=4)
    ax.text(vx,vy-.09,'$'+name+'$',ha='center',va='top',fontsize=13.5)
ax.scatter(*Z,s=44,facecolor='white',edgecolor='#33434a',lw=1.2,zorder=4)
ax.text(Z[0],Z[1]+.08,'$z_e$',ha='center',va='bottom',fontsize=14)
ax.set(xlim=(-1.56,1.56),ylim=(-.24,1.52))
ax=axs[1]
xy=[(math.cos(math.radians(a)),.75*math.sin(math.radians(a))) for a in [90,18,-54,-126,162]]
for i in range(5):
 for j in range(i+1,5):
    xs=[xy[i][0],xy[j][0]]; ys=[xy[i][1],xy[j][1]]
    hi=(i,j)==(0,2); ax.plot(xs,ys,lw=2.1 if hi else .7,color='#34434a' if hi else '#b3b8ba',zorder=1)
    if hi:
       cx=.56*xs[0]+.44*xs[1];cy=.56*ys[0]+.44*ys[1]
       ax.annotate('$d_{ij}$',(cx,cy),(.60,.54),fontsize=14,ha='center',va='center',arrowprops=dict(arrowstyle='-',color='#45565c',lw=.75))
for i,(x,y) in enumerate(xy):
 ax.scatter(x,y,s=54,facecolor='white',edgecolor='#34434a',lw=1.25,zorder=3)
 if i in (0,2):ax.text(x+(.06 if i==2 else 0),y+(.13 if i==0 else -.10),'$i$' if i==0 else '$j$',ha='center',va='bottom' if i==0 else 'top',fontsize=13)
ax.set(xlim=(-1.23,1.20),ylim=(-.92,1.15))
fig.subplots_adjust(left=.01,right=.99,top=.96,bottom=.05,wspace=.02)
fig.savefig(dest/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(dest/'figure-1.png',dpi=180,facecolor='white')

