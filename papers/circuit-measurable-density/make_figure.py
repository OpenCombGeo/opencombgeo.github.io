import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch
from pathlib import Path
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(1,2,figsize=(8.25,3.25),gridspec_kw={'width_ratios':[1.25,1]})
blue='#225f8b';green='#358273';orange='#ba653b';gray='#777777'
# Schematic of separated windows in a single facet cone, not to scale.
a=ax[0]; a.set_aspect('equal');a.set_xlim(-.9,8.5);a.set_ylim(-2.8,2.8)
cone=Polygon([[0,0],[8.6,5.16],[8.6,-5.16]],closed=True,facecolor='#e8f4f1',edgecolor='none')
a.add_patch(cone);a.plot([0,8.6],[0,5.16],color=green,lw=1);a.plot([0,8.6],[0,-5.16],color=green,lw=1)
a.plot([0,8.6],[0,0],color=gray,lw=.8,ls='--');
rects=[(.25,-.21,.42,.42), (2.1,-.38,.76,.76),(5.2,-.60,1.20,1.20)]
for j,(x,y,w,h) in enumerate(rects,1):
 a.add_patch(Rectangle((x,y),w,h,facecolor='#d9e8f4',edgecolor=blue,lw=1.6));a.text(x+w/2,y+h/2,'$Q_%d$'%j,ha='center',va='center',fontsize=11,color=blue)
 for yy in [y+.17*h,y+.36*h,y+.72*h]:a.plot([x+.10*w,x+.90*w],[yy,yy],color=blue,lw=.8,alpha=.3)
a.annotate('',xy=(5.0,.1),xytext=(3.05,.1),arrowprops=dict(arrowstyle='->',lw=1.3,color=gray));a.text(4.1,.42,'$x-y$',ha='center',fontsize=10,color=gray)
a.text(7.08,1.55,'$C_i$',fontsize=12,color=green);a.text(-.1,-.2,'$0$',ha='right',va='top',fontsize=9);a.set_title('Separated windows (schematic)',fontsize=11);a.axis('off')
# Central stripe in [-1/(2q),1/(2q)]²; normalized by half-length.
a=ax[1];a.set_aspect('equal');a.set_xlim(-1.35,1.35);a.set_ylim(-1.28,1.32)
a.add_patch(Rectangle((-1,-1),2,2,facecolor='#f4f2ee',edgecolor=gray,lw=1.1));poly=[(-1,0),(-1,1),(0,1),(1,0),(1,-1),(0,-1)]
a.add_patch(Polygon(poly,closed=True,facecolor='#c7e5df',edgecolor=green,lw=1.6));a.plot([-1,0],[0,-1],ls='--',color=green,lw=1);a.plot([0,1],[1,0],ls='--',color=green,lw=1)
a.axhline(0,color=gray,lw=.7);a.axvline(0,color=gray,lw=.7);a.text(.07,1.03,'$y$',fontsize=10);a.text(1.05,.08,'$x$',fontsize=10);a.text(0,-.12,'$|x+y|\\leq 1/(2q)$',ha='center',va='top',fontsize=9,color='#225f55')
a.text(-.97,-1.15,'$-1/(2q)$',ha='center',fontsize=9);a.text(.97,-1.15,'$1/(2q)$',ha='center',fontsize=9);a.text(-1.05,.98,'$1/(2q)$',ha='right',va='center',fontsize=9);a.text(-1.05,-.98,'$-1/(2q)$',ha='right',va='center',fontsize=9)
a.set_title('Resonant three-form mask',fontsize=11);a.axis('off');fig.tight_layout(pad=.5)
for ext in ('pdf','png'):fig.savefig(p/f'figure-1.{ext}',dpi=190 if ext=='png' else None,bbox_inches='tight',pad_inches=.05)
