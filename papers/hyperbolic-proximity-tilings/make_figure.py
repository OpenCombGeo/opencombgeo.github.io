from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from math import cosh, sinh
p=Path(__file__).resolve().parent
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.95),gridspec_kw={'width_ratios':[1.18,1]})
dark='#263236'; teal='#17645f'; soft='#e4f0ef'; gold='#b08047'
# Panel A: a compressed schematic of two horospherical bands.
ax.set_xlim(0,8); ax.set_ylim(-.35,3.8);ax.axis('off')
ax.add_patch(Rectangle((0,0),8,1.25,fc='#f7f9f9',ec='none'))
ax.add_patch(Rectangle((0,1.25),8,1.75,fc='#f3f5f8',ec='none'))
ax.add_patch(Rectangle((1.5,0),1,1.25,fc=soft,ec='none'))
for y in [0,1.25,3]:
    ax.plot([0,8],[y,y],color=dark,lw=1)
for x in [.5+i for i in range(8)]:
    ax.plot([x,x],[0,1.25],color=dark,lw=1)
for x in [2,6]:
    ax.plot([x,x],[1.25,3],color=dark,lw=1)
ax.plot([2],[1.25],marker='o',ms=5,color=teal,zorder=6)
ax.annotate('triple junction',xy=(2,1.25),xytext=(3.25,.78),
            arrowprops=dict(arrowstyle='->',color=teal,lw=1.1),
            ha='left',va='center',fontsize=9,color=teal)
ax.plot([1.5,2.5],[-.16,-.16],color=dark,lw=.8)
for x in [1.5,2.5]:ax.plot([x,x],[-.24,-.08],color=dark,lw=.8)
ax.text(2,-.25,r'$Wa_j$',ha='center',va='top',fontsize=9,color=dark)
ax.text(4,3.28,'Staggered bands',ha='center',va='center',fontsize=11,color=dark)
ax.text(7.85,.19,r'$j$',ha='right',va='bottom',fontsize=9,color=dark)
ax.text(7.85,2.8,r'$j+1$',ha='right',va='top',fontsize=9,color=dark)
# Panel B: actual r=1,h=1 geometry in upper half-plane coordinates.
r=1; h=1; Y=cosh(r); cy=cosh(r)**2; radius=cosh(r)*sinh(r); w=sinh(r)
bx.set_aspect('equal')
bx.set_xlim(-2.06,2.6);bx.set_ylim(.12,4.52);bx.axis('off')
bx.add_patch(Circle((0,cy),radius,fc='#e9edf3',ec='#4c6281',lw=1.3))
bx.add_patch(Rectangle((-w,1),2*w,1,fc=soft,ec=teal,lw=1.6,zorder=3))
bx.plot([0],[Y],marker='o',ms=5,color=gold,zorder=4)
bx.annotate('disk center',xy=(0,Y),xytext=(.20,3.54),
            arrowprops=dict(arrowstyle='->',color=gold,lw=1.1),
            ha='center',va='center',fontsize=8.5,color=dark)
bx.text(0,4.39,'One covered slice',ha='center',va='center',fontsize=11,color=dark)
for y,label in [(1,r'$h$'),(2,r'$2h$')]:
    bx.plot([-w-.15,-w-.04],[y,y],color=dark,lw=.9)
    bx.text(-w-.2,y,label,ha='right',va='center',fontsize=9,color=dark)
bx.annotate('',xy=(-w,.46),xytext=(w,.46),arrowprops=dict(arrowstyle='<->',color=teal,lw=.9))
bx.text(0,.27,r'$2h\sinh r$',ha='center',va='center',fontsize=9,color=dark)
fig.subplots_adjust(left=.025,right=.985,top=.98,bottom=.02,wspace=.10)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Creator':'Matplotlib','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'Matplotlib'})
plt.close(fig)
