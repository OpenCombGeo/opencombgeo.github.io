from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib import rcParams
rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','pdf.fonttype':42,'axes.linewidth':.8})
d=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,3,figsize=(7.1,2.52))
teal='#166669';dark='#253f46';neutral='#eef0ed';a='#e7efec';b='#bfd8d1'
def poly(ax,xy,fc): ax.add_patch(Polygon(xy,closed=True,facecolor=fc,edgecolor='none'))
for j,ax in enumerate(axs):
 ax.set_aspect('equal');ax.set_xlim(-.19,1.11);ax.set_ylim(-.19,1.13);ax.axis('off')
 if j==0:
  poly(ax,[(0,0),(1,0),(1,1),(0,1)],neutral)
 elif j==1:
  poly(ax,[(0,0),(1,0),(0,1)],a);poly(ax,[(1,0),(1,1),(0,1)],b)
  ax.plot([0,1],[1,0],lw=1.6,color=teal)
 else:
  poly(ax,[(0,0),(1,0),(1,1)],a);poly(ax,[(0,0),(1,1),(0,1)],b)
  ax.plot([0,1],[0,1],lw=1.6,color=teal)
 ax.plot([0,1,1,0,0],[0,0,1,1,0],color=dark,lw=1.1)
 ax.scatter([0,1,0],[0,0,1],s=13,color=dark,zorder=3)
 ax.scatter([1],[1],s=34 if j else 13,color=teal if j else dark,zorder=4)
 ax.text(.52,-.115,r'$x$',ha='center',va='center',fontsize=12,color=dark)
 ax.text(-.11,.5,r'$y$',ha='center',va='center',fontsize=12,color=dark)
 ax.text(-.025,-.03,'0',ha='right',va='top',fontsize=8,color=dark)
 ax.text(.99,-.036,'1',ha='center',va='top',fontsize=8,color=dark)
 ax.text(-.039,1.,'1',ha='right',va='center',fontsize=8,color=dark)
 ax.set_title(['Unchanged costs','One cost raised','One cost lowered'][j],color=dark,fontsize=11,pad=2)
fig.subplots_adjust(left=.025,right=.99,top=.89,bottom=.01,wspace=.10)
fig.savefig(d/'figure-1.pdf',metadata={'Title':'A transportation face before and after a cost change','CreationDate':None,'ModDate':None})
fig.savefig(d/'figure-1.png',dpi=180,facecolor='white')
