"""Generate the signed-coordinate schematic used in the paper."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from pathlib import Path
out=Path(__file__).resolve().parent/'figure-1.png'
fig,axs=plt.subplots(1,2,figsize=(8.5,2.7),gridspec_kw={'width_ratios':[1,1.35]})
c='#227c76'; grey='#53635c'
ax=axs[0]
th=np.linspace(0,2*np.pi,400)
ax.plot(np.cos(th),np.sin(th),color=grey,lw=1.4)
h=.18
for u,v,cl in [(-h,h,c),(np.pi-h,np.pi+h,'#b86a3c')]:
 t=np.linspace(u,v,60);ax.plot(np.cos(t),np.sin(t),color=cl,lw=6,solid_capstyle='round')
ax.scatter([1,-1],[0,0],s=22,color=grey,zorder=3)
ax.annotate('origin',(1,0),(1.2,.1),fontsize=10)
ax.annotate('antipode',(-1,0),(-1.6,.2),fontsize=10,ha='center')
ax.set_xlim(-2.0,1.7);ax.set_ylim(-1.24,1.24);ax.set_aspect('equal');ax.axis('off')
ax.set_title('(a) Circular coordinate',fontsize=11)
ax=axs[1]
ax.plot([-1,1],[0,0],color=grey,lw=1.2)
ax.plot([-1,-1+h],[0,0],color='#b86a3c',lw=6,solid_capstyle='round')
ax.plot([1-h,1],[0,0],color='#b86a3c',lw=6,solid_capstyle='round')
ax.plot([-h,h],[0,0],color=c,lw=6,solid_capstyle='round')
x=-.12;y=.95
ax.scatter([x,y],[0,0],s=28,c=[c,'#b86a3c'],zorder=4)
ax.annotate('$x$',(x,0),(x,-.27),ha='center',fontsize=12)
ax.annotate('$y$',(y,0),(y,-.27),ha='center',fontsize=12)
ax.annotate('',(y,.33),(x,.33),arrowprops={'arrowstyle':'<->','color':grey})
ax.text((x+y)/2,.39,r'$|x-y|>L$',ha='center',fontsize=11)
for v,lab in [(-1,'$-L$'),(0,'$0$'),(1,'$L$')]:
 ax.plot([v,v],[-.04,.04],color=grey,lw=1.1)
 ax.text(v,-.55,lab,ha='center',fontsize=11)
ax.text(-.5,.75,'near antipode',ha='center',color='#b86a3c',fontsize=10)
ax.annotate('',(-.9,.05),(-.56,.65),arrowprops={'arrowstyle':'->','color':'#b86a3c','lw':1})
ax.annotate('',(.9,.05),(-.43,.65),arrowprops={'arrowstyle':'->','color':'#b86a3c','lw':1})
ax.text(0,-.8,'light interval in teal',ha='center',fontsize=10,color=c)
ax.set_xlim(-1.4,1.4);ax.set_ylim(-.94,.97);ax.axis('off')
ax.set_title('(b) Signed representatives',fontsize=11)
fig.tight_layout(pad=.4)
fig.savefig(out,dpi=240,bbox_inches='tight',facecolor='white')
