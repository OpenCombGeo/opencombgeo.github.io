"""Meridional section of the extremizer and a horizontal symplectic four-cycle."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle
p=Path(__file__).parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'stix','pdf.fonttype':42})
fig, (ax,bx)=plt.subplots(1,2,figsize=(7.1,2.77),gridspec_kw={'width_ratios':[1.25,1]})
teal='#20685e'; gold='#b2874e'; gray='#52656b'
x=np.linspace(-.5,.5,280); y=.5-x*x
ax.fill_between(x,-y,y,color='#deeee9',alpha=.95)
ax.plot(x,y,color=teal,lw=2);ax.plot(x,-y,color=teal,lw=2)
ax.plot([-.5,-.5],[-.25,.25],color=teal,lw=2);ax.plot([.5,.5],[-.25,.25],color=teal,lw=2)
ax.add_patch(Rectangle((-.5,-.25),1,.5,fill=False,edgecolor=gold,ls='--',lw=1.5))
ax.axhline(0,color=gray,lw=.7);ax.axvline(0,color=gray,lw=.7)
ax.text(.58,.0,r'$x$',ha='center',va='center');ax.text(0,.60,r'$t$',ha='center',va='center')
ax.text(.16,.50,r'$t=\frac{1}{2}-x^2$',color=teal,ha='left',va='bottom')
ax.text(0,.015,'box ball',color=gold,ha='center',va='bottom')
ax.text(-.52,-.035,r'$-\frac{1}{2}$',ha='right',va='top',color=gray)
ax.text(.52,-.035,r'$\frac{1}{2}$',ha='left',va='top',color=gray)
ax.set(xlim=(-.71,.76),ylim=(-.61,.66),aspect='equal');ax.axis('off')
ax.set_title('(a) Extremizer and box ball',fontsize=11)
# Draw central symplectic cycle in the plane spanned by z and Jz.
r=.77; pts=np.array([[r,0],[0,r],[-r,0],[0,-r]])
bx.add_patch(plt.Circle((0,0),1,fill=False,color='#b5c5c6',lw=1.2))
bx.fill(pts[:,0],pts[:,1],color='#deeee9')
for u,v in zip(pts,np.roll(pts,-1,axis=0)):
    bx.add_patch(FancyArrowPatch(u,v,arrowstyle='-|>',mutation_scale=12,color=teal,lw=1.6,shrinkA=5,shrinkB=5))
bx.scatter(pts[:,0],pts[:,1],s=22,color=teal,zorder=3)
bx.plot([-.96,.96],[0,0],lw=.6,color=gray,ls=':');bx.plot([0,0],[-.96,.96],lw=.6,color=gray,ls=':')
for pos,label,ha,va in [((r+.09,0),r'$x$','left','center'),((0,r+.11),r'$J_ex$','center','bottom'),((-r-.08,0),r'$-x$','right','center'),((0,-r-.11),r'$-J_ex$','center','top')]:bx.text(*pos,label,ha=ha,va=va,color='#244a46')
bx.text(0,.28,r'$\omega(x,J_ex)=|x|^2$',ha='center',va='center',fontsize=10,color='#244a46')
bx.set(xlim=(-1.23,1.23),ylim=(-1.17,1.17),aspect='equal');bx.axis('off');bx.set_title('(b) Four-point cycle',fontsize=11)
fig.subplots_adjust(left=.01,right=.997,bottom=.02,top=.88,wspace=.10)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Box-distance extremizer and symplectic four-cycle','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'Matplotlib'})
