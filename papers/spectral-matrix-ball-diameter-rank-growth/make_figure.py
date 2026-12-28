"""Generate the block-support illustration; all matrix sizes schematic."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from datetime import datetime, timezone
p=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans',
                     'pdf.fonttype':42,'axes.linewidth':.8})
fig,ax=plt.subplots(1,2,figsize=(8.0,2.4),gridspec_kw={'wspace':.32})
def layout(a, rows, cols, blocks):
    a.set_aspect('equal')
    for x,y,w,h,fc,txt in blocks:
        a.add_patch(Rectangle((x,y),w,h,facecolor=fc,edgecolor='#2a4153',lw=1.1))
        a.text(x+w/2,y+h/2,txt,ha='center',va='center',color='#142e42',fontsize=10)
    for x in range(cols+1):
        a.plot([x,x],[0,rows],color='#bac4cb',lw=.45,zorder=0)
    for y in range(rows+1):
        a.plot([0,cols],[y,y],color='#bac4cb',lw=.45,zorder=0)
    a.add_patch(Rectangle((0,0),cols,rows,fill=False,edgecolor='#253f52',lw=1.1))
    a.set_xlim(-.15,cols+.15);a.set_ylim(rows+.16,-.16);a.axis('off')
layout(ax[0],4,8,[(0,0,1,1,'#e3edf8',r'$\pm1$'),
                  (1,1,1,1,'#e3edf8',r'$\pm1$'),
                  (2,2,1,1,'#e3edf8',r'$\pm1$'),
                  (3,3,5,1,'#d9eee3',r'$\|v\|_2\leq 1$')])
ax[0].set_title('Ordinary-cover lower bound',fontsize=11,fontweight='semibold',pad=8)
layout(ax[1],5,8,[(0,0,3,2,'#d6e8f4',r'$2\times3$'),
                  (3,2,3,2,'#d6e8f4',r'$2\times3$'),
                  (6,4,1,1,'#d9eee3',r'$\pm1$')])
ax[1].set_title('Fractional-cover lower bound',fontsize=11,fontweight='semibold',pad=8)
fig.text(.25,.04,r'$r-1$ signs and one Euclidean row',ha='center',color='#34495e')
fig.text(.75,.04,r'$l$ rotation-row blocks and $e$ signs',ha='center',color='#34495e')
fig.subplots_adjust(left=.03,right=.97,top=.88,bottom=.18)
meta={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(p/'figure-1.pdf',metadata=meta)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo block diagram'})
