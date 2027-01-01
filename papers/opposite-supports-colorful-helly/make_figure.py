"""Reproduce the two opposite supporting halfspaces of a translated rectangle."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig,ax=plt.subplots(figsize=(7.8,3.54))
ax.set_aspect('equal')
navy='#253b54';teal='#08786e'; rust='#a74324'
ax.add_patch(Rectangle((-1,-1),4,2,facecolor='#e5f3f1',edgecolor=navy,lw=1.5))
ax.axhline(0,color='#87929e',lw=.8,ls='--',xmin=.12,xmax=.88)
ax.axvline(0,color='#87929e',lw=.8,ls='--',ymin=.10,ymax=.90)
ax.scatter([0,1],[0,0],color=[navy,teal],s=22,zorder=5)
ax.text(-.09,-.22,'$0$',ha='right',color=navy,fontsize=12)
ax.text(1,-.28,'$(1,0)$',ha='center',color=teal,fontsize=12)
ax.text(1,.48,'$K$',ha='center',fontsize=17,color=teal)
for x,sign,c,txt,name in [(-1,-1,rust,r'$x_1=-1$',r'$-v$'),(3,1,teal,r'$x_1=3$',r'$v$')]:
    ax.plot([x,x],[-1.28,1.28],lw=2.1,color=c,zorder=4)
    ax.annotate('',(x+sign*.88,0),(x,0),arrowprops=dict(color=c,arrowstyle='-|>',linewidth=1.8))
    ax.text(x+.5*sign,.14,name,ha='center',fontsize=15,color=c)
    ax.text(x,1.40,txt,ha='center',color=c,fontsize=13)
ax.text(1,-1.47,r'$v=(1/2,0),\qquad b(v)=1/2$',ha='center',color=navy,fontsize=13)
ax.set(xlim=(-2.3,4.3),ylim=(-1.63,1.72))
ax.set_axis_off()
fig.subplots_adjust(left=.01,right=.99,top=.985,bottom=.015)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
