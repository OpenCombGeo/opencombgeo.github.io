from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
p=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(8.4,2.95),gridspec_kw={'width_ratios':[1,1.43]})
ax=axs[0]
# A two-step walk with both steps of unit Euclidean length.
v=np.array([np.cos(0.28),np.sin(0.28)])
u=np.array([np.cos(0.57),np.sin(0.57)])
x=np.zeros(2);h=u-v
theta=np.linspace(-0.02,0.87,180)
ax.plot(np.cos(theta),np.sin(theta),color='#317777',lw=1.5)
ax.fill_between(np.cos(theta),np.sin(theta),np.sin(theta)-0.055,color='#dcefed',alpha=.6)
def arr(a,b,c,lw=1.5,ls='-'):
 ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=12,color=c,lw=lw,linestyle=ls,shrinkA=2,shrinkB=2))
arr(x,u,'#126b75',1.8);arr(u,h,'#126b75',1.8);arr(x,v,'#888',1.0,'--');arr(x,h,'#c46b24',1.6)
for pos,lab,off in [(x,'$x$',(-.09,-.09)),(u,'$x+u$',(-.38,.05)),(v,'$x+v$',(.055,-.035)),(h,'$x+u-v$',(-.02,.08))]:
 ax.scatter(*pos,s=17,c='#243b41',zorder=4);ax.text(*(pos+off),lab,fontsize=11)
ax.set(xlim=(-.28,1.47),ylim=(-.14,.91),aspect='equal');ax.axis('off');ax.set_title('Two unit steps',fontsize=12)
ax=axs[1]
ax.add_patch(Rectangle((-1,-.28),2,.56,facecolor='#e8f4f3',edgecolor='#2a7475',lw=1.4))
for x0,col in [(-.72,'#135b87'),(-.25,'#c46b24')]:
 for t in [x0,x0+1]:
  ax.plot([t,t],[-.28,.28],lw=3,color=col,alpha=.72)
 ax.add_patch(FancyArrowPatch((x0,-.11),(x0+1,.12),arrowstyle='-|>',mutation_scale=12,color=col,lw=1.7))
 ax.scatter([x0,x0+1],[-.11,.12],c=col,s=15,zorder=3)
ax.annotate('',xy=(1.16,-.45),xytext=(-1.12,-.45),arrowprops={'arrowstyle':'->','color':'#555','lw':1.2})
ax.text(1.13,-.57,r'$\varphi$',fontsize=12)
for xc in [-1,0,1]:
 ax.plot([xc,xc],[-.48,-.42],color='#555',lw=1)
 ax.text(xc,-.60,str(xc),ha='center',fontsize=9)
ax.text(-.22,.44,r'$\varphi(v)=\pm 1$',fontsize=12,ha='center')
ax.set(xlim=(-1.28,1.37),ylim=(-.73,.70),aspect='equal');ax.set_title('Invariant classes in a thin prism',fontsize=12);ax.axis('off')
fig.tight_layout(pad=1.0,w_pad=1.0)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

