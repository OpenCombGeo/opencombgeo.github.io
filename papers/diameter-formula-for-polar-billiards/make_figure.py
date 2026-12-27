"""Generate both vector and raster renderings of Figure 1 (Python+Matplotlib)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
OUT=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(7.85,2.38))
fig.subplots_adjust(left=.01,bottom=.06,right=.99,top=.88,wspace=.18)
dark='#1c3440'; teal='#00666b'; tint='#e3f0ee'; light='#6d7f86'
for ax in axes:
    ax.set_aspect('equal');ax.axis('off')
a=axes[0]; a.set(xlim=(-1.36,1.36),ylim=(-.31,1.12)); a.set_title('Body and diameter',fontsize=11.2,color=dark,pad=2)
a.add_patch(Polygon([(-1,0),(1,0),(0,.7)],closed=True,facecolor=tint,edgecolor=dark,lw=1.6))
a.plot([-1,1],[0,0],color=teal,lw=2.8)
a.scatter([-1,0,1],[0,0,0],s=[22,18,22],c=[teal,dark,teal],zorder=5)
for x,t in [(-1,'$a$'),(0,'$z$'),(1,'$b$')]:a.text(x,-.1,t,fontsize=12,ha='center',va='top',color=dark)
a.text(0,.27,'$K$',fontsize=14,ha='center',color=dark)
a=axes[1]; a.set(xlim=(-1.4,1.4),ylim=(-.7,1.78)); a.set_title('Polar at the midpoint',fontsize=11.2,color=dark,pad=1)
a.fill_between([-1,1],-.55,10/7,color=tint)
a.plot([-1,-1,1,1],[-.50,10/7,10/7,-.50],color=dark,lw=1.5)
for x in [-1,1]:a.annotate('',xy=(x,-.69),xytext=(x,-.37),arrowprops=dict(arrowstyle='->',lw=1.15,color=dark))
a.plot([-1,1],[0,0],color=teal,lw=2.7);a.scatter([-1,1],[0,0],s=22,c=teal,zorder=5)
a.annotate('',xy=(.45,0),xytext=(.15,0),arrowprops=dict(arrowstyle='->',mutation_scale=12,lw=1.5,color=teal))
a.annotate('',xy=(-.45,0),xytext=(-.15,0),arrowprops=dict(arrowstyle='->',mutation_scale=12,lw=1.5,color=teal))
a.text(-.92,.17,'$q_-$',fontsize=12,ha='left',color=dark);a.text(.94,.17,'$q_+$',fontsize=12,ha='right',color=dark)
a.text(0,.83,'$P_z$',fontsize=14,ha='center',color=dark)
fig.savefig(OUT/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(OUT/'figure-1.png',dpi=180,facecolor='white')
