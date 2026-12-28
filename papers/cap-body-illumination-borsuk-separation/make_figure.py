"""Analytic schematic: two tangent cap components and their antipodal collapsed images."""
from pathlib import Path
import math,datetime
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Circle
P=Path(__file__).parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'mathtext.fontset':'cm'})
blue='#287d78'; rust='#ab694d'; ink='#31485a'
beta=math.radians(20); a0=math.radians(20); a1=math.radians(60)
D=1/math.cos(beta)
pts=lambda angles: np.stack([np.cos(angles),np.sin(angles)],axis=-1)
fig,ax=plt.subplots(1,2,figsize=(8,3.8))
fig.subplots_adjust(left=.06,right=.94,top=.88,bottom=.07,wspace=.34)
for a,title in zip(ax,['(a) Cap body and base caps','(b) Odd collapse on radial sphere']):
 a.set_aspect('equal');a.set(xlim=(-1.23,1.23),ylim=(-1.22,1.26));a.axis('off');a.set_title(title,fontsize=11.4,fontweight='bold',color=ink,pad=8)
 ax[0].add_patch(Circle((0,0),1,facecolor='#f4f7f8',edgecolor='#8597a3',linewidth=1,zorder=1)) if a is ax[0] else a.add_patch(Circle((0,0),1,facecolor='white',edgecolor='#8597a3',linewidth=1))
for offs,col,bg in [(0,blue,'#d7e9e6'),(math.pi,rust,'#f1dfd5')]:
 for base in [a0,a1]:
  ang=base+offs
  v=D*pts(ang);qL=pts(ang-beta);qR=pts(ang+beta)
  ax[0].add_patch(Polygon([qL,v,qR],closed=True,facecolor=bg,edgecolor='none',zorder=2))
  ax[0].plot([qL[0],v[0],qR[0]],[qL[1],v[1],qR[1]],c=col,lw=1.6,zorder=4)
  ax[0].scatter(*v,s=22,c=col,zorder=5)
 t=np.linspace(a0-beta+offs,a1+beta+offs,180);xy=pts(t)
 ax[0].plot(xy[:,0],xy[:,1],lw=2.8,c=col,zorder=4)
 ax[1].plot(xy[:,0],xy[:,1],lw=3,c=col,zorder=4)
 target=pts((a0+a1)/2+offs)
 ax[0].scatter(*target,s=15,c=ink,zorder=6)
 ax[1].scatter(*target,s=38,c=col,zorder=6)
 # Arrowheads from two arc segments toward the cluster's representative.
 for xang in [a0-beta+offs+.10,a1+beta+offs-.10]:
  start=pts(xang)*.89;end=target*.92
  ax[1].annotate('',xy=end,xytext=start,arrowprops=dict(arrowstyle='-|>',color=col,lw=1.25,connectionstyle='arc3,rad=.15' if xang<(a0+a1)/2+offs else 'arc3,rad=-.15'))
ax[0].text(-.15,.03,'$B$',ha='center',color=ink,fontsize=12)
for offs,col,neg in [(0,blue,''),(math.pi,rust,'-')]:
 for base,idx in [(a0,1),(a1,2)]:
  v=D*pts(base+offs)
  ax[0].annotate(f'${neg}p_{idx}$', v,xytext=(7 if offs==0 else -7,5 if offs==0 else -5),textcoords='offset points',ha='left' if offs==0 else 'right',va='bottom' if offs==0 else 'top',color=col)
ax[1].annotate('$f(E)$',pts((a0+a1)/2),xytext=(7,8),textcoords='offset points',color=blue,ha='left')
ax[1].annotate('$-f(E)$',-pts((a0+a1)/2),xytext=(-6,-12),textcoords='offset points',color=rust,ha='right')
ax[1].text(0,0,'$S^1$',ha='center',va='center',color=ink,fontsize=12)
epoch=datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)
fig.savefig(P/'figure-1.pdf',metadata={'CreationDate':epoch,'ModDate':epoch})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'Matplotlib'})
