"""Reproduce the two-panel schematic; the close-pair offsets are exaggerated."""
from pathlib import Path
from datetime import datetime, timezone
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(10.2,3.8),gridspec_kw={'width_ratios':[1,1.34]})
ax=axs[0];ax.set_title('Transport of a close pair',weight='bold',pad=8)
ax.set_aspect('equal');ax.set_xlim(-1.65,1.63);ax.set_ylim(-1.48,1.48);ax.axis('off')
blue='#385e82';red='#b55242';green='#397453'
ax.add_patch(Circle((0,0),1,facecolor='#e8f0f7',edgecolor=blue,lw=1.2,alpha=.6))
ax.add_patch(Circle((.18,0),1,facecolor='none',edgecolor='#89949e',lw=1,ls='--'))
ax.plot([0,.18],[0,0],'o-',color=red,ms=5,lw=1.4)
ax.text(-.06,.08,'$u$',ha='right',color=red);ax.text(.22,.08,'$v$',color=red)
theta=np.deg2rad([89,149.5,210.5,271]);pts=np.column_stack([np.cos(theta),np.sin(theta)])
for i,(x,y) in enumerate(pts):
 ax.plot([0,x],[0,y],color=blue,lw=.8,alpha=.6)
 ax.plot(x,y,'o',color=blue,ms=5)
 ax.text(1.11*x,1.13*y,r'$a_'+str(i)+'$',ha='center',va='center',color=blue)
for i in range(3):
 ang=(theta[i]+theta[i+1])/2
 for beta in [-.42,.42]:
  z=1.06*np.array([math.cos(ang+beta),math.sin(ang+beta)])
  ax.plot(z[0],z[1],marker='s',ms=4,color=green)
  for a in pts[i:i+2]: ax.plot([a[0],z[0]],[a[1],z[1]],color=green,alpha=.45,lw=.65)
b=pts[1]+np.array([.08,0]);ax.plot(*b,'o',color=red,ms=4);ax.text(b[0]+.13,b[1]+.03,'$b$',color=red,va='center')
ax.text(.52,-1.23,'markers',ha='center',color=green,fontsize=9)
ax.plot(.15,-1.23,'s',color=green,ms=4)
ax=axs[1];ax.set_title('Three-row target strip',weight='bold',pad=8);ax.set_aspect('equal');ax.axis('off')
N=5;e1=np.array([.866,.5]);e2=np.array([.866,-.5]);pos={(i,j):i*e1+j*e2 for i in range(N) for j in range(3)}
for (i,j),a in pos.items():
 for di,dj in [(1,0),(0,1),(1,-1)]:
  if (i+di,j+dj) in pos:
   b=pos[i+di,j+dj];ax.plot([a[0],b[0]],[a[1],b[1]],color='#7b8fa1',lw=1.05,zorder=1)
for a in pos.values():
 ax.plot(*a,'o',color=blue,ms=5,zorder=3)
 ax.plot(a[0]-.065,a[1]+.025,'o',color=red,ms=3.4,zorder=4)
path=[pos[i,0] for i in range(N)]+[pos[N-1,j] for j in (1,2)]
ax.plot([a[0] for a in path],[a[1] for a in path],color=green,lw=2,alpha=.75,zorder=2)
a,b=pos[0,0],pos[N-1,2]
ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','lw':1.3,'color':green,'ls':'--'})
ax.text(a[0]-.13,a[1]-.17,'$s$',ha='right',color=blue,fontsize=12)
ax.text(b[0]+.12,b[1]-.15,'$t$',ha='left',color=blue,fontsize=12)
ax.set_xlim(-.48,5.67);ax.set_ylim(-1.48,2.38)
ax.text(2.6,-1.26,'base vertices and their close companions',ha='center',fontsize=9,color=red)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.06,wspace=.04)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc),'Creator':'OpenCombGeo','Producer':'Matplotlib'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
