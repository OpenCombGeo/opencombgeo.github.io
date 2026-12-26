"""Draw the planar sharpness example for both inequalities."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
p=Path(__file__).resolve().parent
r=.8
configs=[([(0,0),(1,0)],'Adjacent centers'), ([(0,0),(1,1)],'Diagonal centers')]
fig,axs=plt.subplots(1,2,figsize=(6.1,3.2))
for ax,(centers,title) in zip(axs,configs):
    ax.add_patch(Rectangle((-r,-r),1+2*r,1+2*r,fill=False,
                         ls=(0,(3,3)), lw=1.05,ec='#7c8583'))
    for x,y in centers:
        ax.add_patch(Rectangle((x-r,y-r),2*r,2*r,
                              facecolor='#87c9b9', alpha=.50,
                              edgecolor='#136f62',lw=1.5))
    lo=[max(c[i]-r for c in centers) for i in range(2)]
    hi=[min(c[i]+r for c in centers) for i in range(2)]
    ax.add_patch(Rectangle(lo,hi[0]-lo[0],hi[1]-lo[1],
                           fc='#126f62',alpha=.47,ec='none'))
    x,y=zip(*centers)
    ax.scatter(x,y,s=25,color='#004646',zorder=5)
    ax.set_aspect('equal')
    ax.set_xlim(-r-.12,1+r+.12)
    ax.set_ylim(-r-.12,1+r+.12)
    ax.set_xticks([]);ax.set_yticks([])
    for s in ax.spines.values():s.set_visible(False)
    ax.set_title(title,fontsize=11,color='#23343b',pad=6)
fig.subplots_adjust(left=.025,right=.975,bottom=.035,top=.88,wspace=.15)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
