"""Generate the two possible cube positions of the extremizing triangle."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
P=Path(__file__).resolve().parent
mint='#d8e9e5'; ink='#254b49'; gray='#7c8384'; accent='#af633b'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.52))
for k,ax in enumerate(axs):
 ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.3,1.42);ax.set_ylim(-1.19,1.40)
 ax.add_patch(Rectangle((-1,-1),2,2,facecolor='white',edgecolor=gray,lw=1,linestyle=(0,(3,3))))
 if k==0:
  xy=[(-1,-1),(1,-1),(1,1)]
  ax.add_patch(Polygon(xy,facecolor=mint,edgecolor=ink,lw=1.6))
  ax.scatter(*zip(*xy),s=29,c=ink,zorder=3)
  ax.scatter([-1],[1],s=22,facecolors='white',edgecolors=gray,zorder=3)
  ax.plot(0,0,'o',color=accent,ms=5,zorder=3)
  ax.text(-.09,.12,r'$0$',ha='right',va='bottom',fontsize=11)
  ax.set_title('(a)  Center on an edge',fontsize=11.2,fontweight='semibold',pad=2)
 else:
  t=.30;xy=[(-1,-1),(1,-1),(t,1)]
  ax.add_patch(Polygon(xy,facecolor=mint,edgecolor=ink,lw=1.6))
  ax.plot([-1.12,1.16],[0,0],color=gray,ls=(0,(2,3)),lw=.8)
  a,b=(t-1)/2,(t+1)/2
  ax.plot([a,b],[0,0],color=accent,lw=2.2)
  ax.scatter([a,b],[0,0],c=accent,s=28,zorder=3)
  ax.plot(0,0,'o',color=ink,ms=3.3,zorder=4)
  ax.text(.02,-.10,r'$0$',ha='left',va='top',fontsize=10)
  ax.text(a-.06,.06,r'$m_-$',ha='right',va='bottom',fontsize=11)
  ax.text(b+.04,.07,r'$m_+$',ha='left',va='bottom',fontsize=11)
  ax.scatter([-1,1],[-1,-1],s=29,c=ink,zorder=3)
  ax.scatter([-1,1],[1,1],s=22,facecolors='white',edgecolors=gray,zorder=3)
  ax.scatter([t],[1],s=36,facecolors=accent,edgecolors='white',linewidths=.55,zorder=4)
  ax.text(t+.08,1.09,r'$(t,1)$',ha='left',va='bottom',fontsize=10)
  ax.set_title('(b)  Center in the interior',fontsize=11.2,fontweight='semibold',pad=2)
fig.subplots_adjust(left=.025,right=.98,bottom=.02,top=.89,wspace=.07)
fig.savefig(P/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Two extremal cube positions','Creator':'OpenCombGeo'})
fig.savefig(P/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
