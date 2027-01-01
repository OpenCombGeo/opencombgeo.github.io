"""Planar six-cone example. All nondegenerate bases have the same area."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge
import math
fig,ax=plt.subplots(figsize=(7.1,3.54))
ax.set_aspect('equal')
navy='#253b54';teal='#08786e'; rust='#a74324'
for i in range(6):
    ax.add_patch(Wedge((0,0),1.04,60*i,60*(i+1),facecolor=('#d6efe9' if i%2==0 else '#edf1f4'),edgecolor='white'))
for j in range(2):
    points=[(math.cos(math.pi*i/3),math.sin(math.pi*i/3)) for i in range(j,7+j,2)]
    color=[teal,rust][j]
    ax.plot(*zip(*points),linestyle=(0,(4,3)),color=color,alpha=.69,lw=.82)
    for x,y in points[:3]:
        ax.plot([0,x],[0,y],lw=1.25,color=color)
        ax.scatter([x],[y],s=40,c=color,marker=['o','s'][j],zorder=4)
ax.scatter([0],[0],s=18,c=navy,zorder=6)
ax.text(.435,.205,r'$\pi/3$',color=navy,ha="center",va="center",fontsize=11,bbox=dict(facecolor="#d6efe9",edgecolor="none",pad=0.1))
ax.plot([1.37,1.63],[.42,.42],color=teal,linewidth=1,linestyle='--')
ax.plot([1.37,1.63],[.11,.11],color=rust,linewidth=1,linestyle='--')
ax.scatter([1.5],[.42],s=45,c=teal,zorder=4)
ax.scatter([1.5],[.11],s=45,c=rust,marker='s',zorder=4)
ax.text(1.76,.42,'First color',color=teal,fontsize=13,va='center')
ax.text(1.76,.11,'Second color',color=rust,fontsize=13,va='center')
ax.text(1.36,-.37,r'$|\det|=\sqrt{3}/2$',color=navy,fontsize=14,va='center')
ax.set(xlim=(-1.16,3.12),ylim=(-1.1,1.1)); ax.set_axis_off()
fig.subplots_adjust(left=.01,right=.99,top=.985,bottom=.015)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
