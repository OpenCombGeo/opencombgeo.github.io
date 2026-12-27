"""Generate the illustrative projected cuts (no numerical proof)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib import rcParams
rcParams.update({'font.size':10,'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','pdf.fonttype':42})
p=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(7.1,2.4),constrained_layout=True)
colors=['#d9eee8','#e3edf8','#f7e9d8']
for ax, b, mode in zip(axs,[.60,.90],['slab','tee']):
    if mode=='slab':
        boxes=[(i/3,0,1/3,b) for i in range(3)]
    else:
        r=.125 if b==1 else (1-.75*b*b)/2 # p=2 illustration; equalize costs
        boxes=[(0,0,r,b),(r,0,1-r,b/2),(r,b/2,1-r,b/2)]
    for (x,y,w,h),col in zip(boxes,colors):
        ax.add_patch(Rectangle((x,y),w,h,facecolor=col,edgecolor='#284554',lw=1.3))
    ax.annotate('',xy=(0,-.060),xytext=(1,-.060),arrowprops={'arrowstyle':'<->','lw':.95,'color':'#284554'})
    ax.text(.5,-.107,'$A$',ha='center',va='center')
    ax.annotate('',xy=(-.07,0),xytext=(-.07,b),arrowprops={'arrowstyle':'<->','lw':.95,'color':'#284554'})
    ax.text(-.115,b/2,'$B$',ha='center',va='center')
    if mode=='slab':
        for k in range(3): ax.text((k+.5)/3,b/2,'$A/3$',ha='center',va='center',fontsize=10)
        ax.set_title(r'$B\leq 2A/3$: three equal slabs',fontsize=10.5)
    else:
        ax.text(r/2,b/2,'$r$',ha='center',va='center')
        ax.text(r+(1-r)/2,b/4,'$B/2$',ha='center',va='center')
        ax.text(r+(1-r)/2,3*b/4,'$B/2$',ha='center',va='center')
        ax.set_title(r'$B\geq 2A/3$: two-direction cut',fontsize=10.5)
    ax.set_aspect('equal')
    ax.set_xlim(-.16,1.05);ax.set_ylim(-.15,b+.03);ax.axis('off')
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
