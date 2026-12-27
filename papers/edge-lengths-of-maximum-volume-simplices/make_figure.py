"""Reproduce the two determinant graphs in Figure 1 (Matplotlib, no data inputs)."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','pdf.fonttype':42,'font.size':11})
fig,axs=plt.subplots(1,2,figsize=(8,2.52),gridspec_kw={'wspace':0.18})
ink='#202a2a'; green='#005655'; fill='#d5e7e4'
def draw(ax,coords,edges,marked,heavy):
    for i,j in edges:
        p,q=coords[i],coords[j]
        ax.plot((p[0],q[0]),(p[1],q[1]),lw=2 if (i,j) in heavy else 1.3,
                color=green if (i,j) in heavy else ink,zorder=1,
                ls='--' if 0 in (i,j) else '-')
    for i,(x,y) in coords.items():
        color=ink if i==0 else (fill if i in marked else 'white')
        ax.add_patch(Circle((x,y),.116,facecolor=color,edgecolor=ink,lw=1.05,zorder=3))
        ax.text(x,y-.002,str(i),ha='center',va='center',color='white' if i==0 else ink,fontsize=9.6,zorder=4)
    ax.set_aspect('equal'); ax.set_xlim(-1.85,1.9); ax.set_ylim(-1.05,1.15); ax.axis('off')
xy={i+1:(-.52+.92*math.cos(math.radians(90-i*60)),.00+.91*math.sin(math.radians(90-i*60))) for i in range(6)}
xy.update({0:(1.13,.53),7:(1.13,-.51)})
draw(axs[0],xy,[(i,i%6+1) for i in range(1,7)]+[(0,7)],set(range(1,7)),set())
xy={0:(-1.6,.02),1:(-.9,.43),2:(-.17,.43),3:(.52,.43),4:(1.36,.91),5:(1.36,-.03),6:(-.8,-.25),7:(-1.3,-.84)}
draw(axs[1],xy,[(0,1),(0,6),(0,7),(1,2),(2,3),(3,4),(3,5)],{3,4,5},{(2,3)})
axs[0].set_title('A cycle witness',fontsize=11.2);axs[1].set_title('A rooted tree',fontsize=11.2)
fig.subplots_adjust(left=.025,right=.975,bottom=.025,top=.88)
for ext in ('pdf','png'):fig.savefig(out/('figure-1.'+ext),dpi=210,facecolor='white',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Cycle and tree minors'})
