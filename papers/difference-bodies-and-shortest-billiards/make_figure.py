"""Planar simplex with facet-barycenter path, and the analytic cyclic weight construction."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams
rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':9,'pdf.fonttype':42})
p=Path(__file__).resolve().parent
fig,(left,right)=plt.subplots(1,2,figsize=(6.3,1.9),gridspec_kw={'width_ratios':[1,1.66]})
verts=[(0,math.sqrt(3)/3),(-.5,-math.sqrt(3)/6),(.5,-math.sqrt(3)/6)]
def draw_poly(ax,pts,**kw):
 pts=pts+[pts[0]]
 return ax.plot(*zip(*pts),**kw)
left.fill(*zip(*verts),facecolor='#e7efef',edgecolor='#35596a',lw=1.5)
midpoints=[((verts[(i+1)%3][0]+verts[(i+2)%3][0])/2,(verts[(i+1)%3][1]+verts[(i+2)%3][1])/2) for i in range(3)]
draw_poly(left,midpoints,color='#a86c30',lw=1.5);left.scatter(*zip(*midpoints),color='#6d4b28',s=13,zorder=3)
offsets=[(0,-.055),(.035,.025),(-.036,.025)]
for i,((x,y),(dx,dy)) in enumerate(zip(midpoints,offsets)):
 left.text(x+dx,y+dy,'$q_'+str(i)+'$',ha='right' if i==2 else ('center' if i==0 else 'left'),va='top' if i==0 else 'bottom')
left.set(xlim=(-.64,.64),ylim=(-.49,.66),aspect='equal');left.axis('off')
n=12;inc=[1/math.tan(math.pi*(k+.5)/n) for k in range(n)];w=[0]
for v in inc:w.append(w[-1]+v)
scale=max(w);x=list(range(n+1))
right.axhline(0,color='#879397',lw=.6)
right.plot(x,[v/scale for v in w],c='#35596a',marker='o',ms=2.8,lw=1.2,label='cumulative $w_k$')
right.plot(x[:-1],[v/scale for v in inc],c='#a86c30',marker='s',ms=2.5,lw=.95,ls='--',label='increment $a_k$')
right.set(xlim=(-.35,12.35),ylim=(-.72,1.28),xticks=[0,3,6,9,12],yticks=[],xlabel='$k$')
right.spines[['left','right','top']].set_visible(False);right.spines['bottom'].set_color('#a3a8a6');right.tick_params(axis='x',length=2.5,pad=2)
right.legend(frameon=False,fontsize=7.6,ncol=2,loc='upper center',bbox_to_anchor=(.5,1.12),columnspacing=.7,handlelength=1.4)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.18,wspace=.25)
for ext in ('pdf','png'):fig.savefig(p/f'figure-1.{ext}',dpi=190,bbox_inches='tight',pad_inches=.05)
