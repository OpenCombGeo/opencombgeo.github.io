from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
import datetime

p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'mathtext.fontset':'cm','axes.linewidth':.8,'pdf.fonttype':42})
fig,axs=plt.subplots(1,3,figsize=(7.1,2.52),gridspec_kw={'width_ratios':[1,1,1.35]})
c='#d8e6e9'
def setup(ax):
    ax.set_aspect('equal')
    ax.set_xlim(-.12,1.12)
    ax.set_ylim(-.19,1.12)
    ax.axis('off')
def box(ax,x,y,w,h,fc=c,ec='#374952',alpha=1,lw=.8):
    ax.add_patch(Rectangle((x,y),w,h,facecolor=fc,edgecolor=ec,alpha=alpha,linewidth=lw))
for ax in axs: setup(ax)
ax=axs[0]
for x in [0,.5]:
    for y in [0,.5]: box(ax,x,y,.5,.5)
ax.text(.5,-.11,r'all $a_v=1/2$',ha='center',va='center')
ax.set_title('(a) Half boxes',fontsize=10,pad=2)
ax=axs[1]
box(ax,0,0,1,1)
ax.plot([0,1,1,0],[0,0,1,1],'o',ms=3.0,color='#273942')
ax.text(.08,.08,'1',ha='left',va='bottom',fontsize=10)
for x,y,t,ha,va in [(1,0,'0','right','bottom'),(1,1,'0','right','top'),(0,1,'0','left','top')]:
    ax.text(x+(.06 if x==0 else -.06),y+(.06 if y==0 else -.06),t,ha=ha,va=va,fontsize=10)
ax.text(.5,-.11,'one unit box',ha='center',va='center')
ax.set_title('Unit/zero pattern',fontsize=10,pad=2)
ax=axs[2]
# Two-coordinate schematic: side sizes less than 3/4, one gap along bottom edge.
a,b=.46,.38
box(ax,0,0,a,a);box(ax,1-b,0,b,b)
box(ax,0,.42,.58,.58,fc='#e9e9e9',ec='#929292')
box(ax,.56,.56,.44,.44,fc='#e9e9e9',ec='#929292')
# The upper boxes may overlap; only the gap slice matters.
box(ax,0,0,1,1,fc='none',ec='#222222',lw=1)
xg=(a+1-b)/2
ax.plot([xg,xg],[0,.25],color='#af5d32',lw=2.8,solid_capstyle='butt')
ax.plot([0,1],[.25,.25],color='#888888',lw=.8,ls=':')
ax.text(-.06,.25,r'$1/4$',ha='right',va='center',fontsize=8)
ax.annotate('',xy=(1-b,.07),xytext=(a,.07),arrowprops={'arrowstyle':'<->','lw':.75,'color':'#6c4a34','shrinkA':0,'shrinkB':0})
ax.annotate('slice',xy=(xg,.21),xytext=(.72,.35),ha='left',va='center',fontsize=8,color='#8f4927',arrowprops={'arrowstyle':'-','color':'#8f4927','lw':.7})
ax.text(.08,.28,r'$a_v$',ha='left',va='center',fontsize=9)
ax.text(.91,.18,r'$a_w$',ha='right',va='center',fontsize=9)
ax.text(0,-.055,r'$v$',ha='left',va='top')
ax.text(1,-.055,r'$w$',ha='right',va='top')
ax.text(.5,-.145,r'$a_v+a_w<1$',ha='center',va='center')
ax.set_title('(b) A transverse gap',fontsize=10,pad=2)
fig.subplots_adjust(left=.025,right=.985,top=.89,bottom=.03,wspace=.18)
date=datetime.datetime(2026,12,26,tzinfo=datetime.timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date,'Title':'Limiting face patterns and a transverse gap','Author':'Alexander Tolmachev'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Limiting face patterns and a transverse gap'})
plt.close(fig)
