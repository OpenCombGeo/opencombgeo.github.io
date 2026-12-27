from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
ink='#172c30'; mist='#d7e5e3'; accent='#365957'; grid='#d7dddd'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'pdf.fonttype':42,'axes.linewidth':.8})
fig,axs=plt.subplots(1,2,figsize=(6.75,2.38),gridspec_kw={'wspace':.23})
a=axs[0]; tri=np.array([[-1,0],[1,0],[0,np.sqrt(3)]]); cent=tri.mean(axis=0); inner=cent[None,:]+.5*(tri-cent)
a.fill(*inner.T,color=mist,zorder=1); a.plot(*np.vstack((tri,tri[0])).T,color=ink,lw=1.5); a.plot(*np.vstack((inner,inner[0])).T,color=accent,lw=1.0,ls='--')
a.scatter(*tri.T,color=ink,s=18,zorder=3); a.scatter(*cent,c=ink,s=15,zorder=3)
for xy,lb,off in zip(tri,['$u_1$','$u_2$','$u_3$'],[(-8,-9),(6,-9),(6,2)]): a.annotate(lb,xy,xytext=off,textcoords='offset points')
a.set(xlim=(-1.28,1.3),ylim=(-.24,2.05),aspect='equal');a.axis('off');a.set_title('Interior projection',fontsize=10,pad=3)
b=axs[1];b.set(xlim=(.65,4.35),ylim=(.65,4.35),aspect='equal',xticks=range(1,5),yticks=range(1,5))
b.grid(color=grid,lw=.7);b.set_axisbelow(True)
b.plot([1,1],[1,2],lw=3,color=accent);b.plot([3,4],[3,3],lw=3,color=accent)
for x,y,l,offset in [(1,1,'A',(4,-9)),(1,2,'B',(4,1)),(3,3,'C',(-10,5)),(4,3,'D',(4,4))]:
 b.scatter(x,y,c=ink,s=23,zorder=5);b.annotate(l,(x,y),xytext=offset,textcoords='offset points',fontsize=8)
for side in ('top','right'): b.spines[side].set_visible(False)
for side in ('bottom','left'): b.spines[side].set_color('#899a99')
b.tick_params(length=2,labelsize=7);b.set_xlabel('First factor',fontsize=8,labelpad=1);b.set_ylabel('Second factor',fontsize=8,labelpad=2);b.set_title('Collision witnesses',fontsize=10,pad=3)
fig.subplots_adjust(left=.055,right=.97,bottom=.18,top=.9)
for ext in ('pdf','png'): fig.savefig(p/('figure-1.'+ext),dpi=185,bbox_inches='tight',pad_inches=.05,metadata={'Title':'An interior simplex and two collision witnesses','Author':'Alexander Tolmachev'})

