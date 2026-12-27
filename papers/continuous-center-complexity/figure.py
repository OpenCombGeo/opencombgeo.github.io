from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig,(ax,bx)=plt.subplots(1,2,figsize=(10.5,4.4),gridspec_kw={'width_ratios':[1.0,1.15]})
ax.set_aspect('equal'); ax.axis('off')
ax.set_xlim(-2.35,2.35); ax.set_ylim(-2.35,2.45)
theta=np.linspace(np.pi/2,np.pi/2-2*np.pi,5,endpoint=False)
cent=np.column_stack((1.45*np.cos(theta),1.45*np.sin(theta)))
for i,(x,y) in enumerate(cent):
    ax.add_patch(Circle((x,y),.30,facecolor='#e8f3f0',edgecolor='#2a7564',lw=1.4,zorder=3))
    t=np.array([-math.sin(theta[i]),math.cos(theta[i])])
    for sign,label in [(-1,'0'),(1,'1')]:
        u=np.array([x,y])+sign*.12*t
        ax.plot(*u,'o',color='#1c5d53',markersize=4,zorder=5)
        ax.text(*(u+.13*np.array([math.cos(theta[i]),math.sin(theta[i])])),label,ha='center',va='center',fontsize=8,zorder=6)
    ax.text(1.42*x,1.42*y,r'$B_{'+str(i)+'}$',ha='center',va='center',fontsize=10)
for i in range(1,5):
    u=cent[i];v=cent[(i+1)%5]
    ax.add_patch(FancyArrowPatch(u,v,arrowstyle='-|>',mutation_scale=12,
               shrinkA=23,shrinkB=23,linestyle='--',color='#789b92',lw=1.3,zorder=1))
p0=cent[0];p1=cent[1]
t0=np.array([-math.sin(theta[0]),math.cos(theta[0])])
t1=np.array([-math.sin(theta[1]),math.cos(theta[1])])
for a,b,col in [(0,0,'#2d6eae'),(1,1,'#2d6eae'),(0,1,'#ce7050'),(1,0,'#ce7050')]:
    u=p0+(2*a-1)*.12*t0;v=p1+(2*b-1)*.12*t1
    ax.plot([u[0],v[0]],[u[1],v[1]],color=col,lw=1.3,alpha=.72,zorder=4)
ax.text(0,.15,r'$p=5,\quad m=2$',ha='center',va='center',fontsize=13)
ax.text(0,-.08,'block shift',ha='center',va='center',fontsize=9,color='#627d75')
ax.plot([-.84,-.63],[-.37,-.37],color='#2d6eae',lw=1.8)
ax.text(-.58,-.37,r'$(d,g)=(1,0)$',ha='left',va='center',fontsize=9)
ax.plot([-.84,-.63],[-.56,-.56],color='#ce7050',lw=1.8)
ax.text(-.58,-.56,r'$(d,g)=(1,1)$',ha='left',va='center',fontsize=9)
ns=np.arange(2,31)
lo=np.array([1 if n<=4 else (n//2-1 if n&(n-1)==0 else n//2) for n in ns])
hi=(3*ns)//2-2
bx.plot(ns,hi,color='#8b7b68',lw=2,label='Upper bound')
bx.plot(ns,lo,color='#27816e',lw=2,marker='o',ms=2.7,label='Lower bound')
bx.fill_between(ns,lo,hi,color='#e7efec',alpha=.8)
bx.scatter([2,3,4],[1,1,1],marker='o',s=30,color='#1f5a4f',zorder=4,label='Exact cases')
bx.set(xlim=(2,30),ylim=(0,46),xlabel=r'$n$ (number of vertices)',ylabel='Number of centers')
bx.grid(alpha=.21)
bx.legend(loc='upper left',frameon=False,fontsize=9)
bx.set_xticks(np.arange(5,31,5))
fig.tight_layout(pad=1.3)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=200,bbox_inches='tight',facecolor='white')

