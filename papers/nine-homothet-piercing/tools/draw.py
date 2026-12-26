"""Vector schematic for the proof. Matplotlib and NumPy; no external resources."""
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib import rcParams
r=Path(__file__).resolve().parent
rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','pdf.fonttype':42,'svg.fonttype':'path','svg.hashsalt':'OpenCombGeo:homothet:lenses:2026-12-22'})
ink='#233332';green='#00594f';terra='#9e4b28'
f,axs=plt.subplots(1,2,figsize=(6.55,2.14))
a=axs[0]; a.set_aspect('equal'); a.set(xlim=(-2.0,2.0),ylim=(-1.11,1.15));a.axis('off')
# Support function h=1+cos(3t)/10, with h+h'' >=1/5: a nonsymmetric
# strictly convex shape. 0.9 B <= K <=1.1 B. For centers +/-.8,
# the lens has |p|^2 <= 1.1^2-.8^2=.57 < .81^2, so it lies in .9K.
# Clip the inner fill to BOTH plotted polygon paths; the analytic argument
# above is independent of drawing resolution.
t=np.arange(720)*2*np.pi/720; h=1+np.cos(3*t)/10; hp=-.3*np.sin(3*t)
xy=np.array([h*np.cos(t)-hp*np.sin(t),h*np.sin(t)+hp*np.cos(t)]).T
v=np.array([.8,0]);left=xy-v;right=xy+v
clip=Polygon(right,closed=True,transform=a.transData)
shade=Polygon(left,closed=True,facecolor='#b5d7ca',edgecolor='none',zorder=1)
shade.set_clip_path(clip);a.add_patch(shade)
for pts in [left,right]:
 a.add_patch(Polygon(pts,closed=True,fill=False,edgecolor=ink,lw=1.1,zorder=2))
a.add_patch(Polygon(.9*xy,closed=True,fill=False,edgecolor=green,lw=1.6,linestyle=(0,(4,2)),zorder=3))
a.text(-1.36,-.03,'$D_i$',color=ink,ha='center',va='center',fontsize=12)
a.text(1.43,-.03,'$D_j$',color=ink,ha='center',va='center',fontsize=12)
a.annotate('$D_k$',(-.44,.85),(-.78,1.035),fontsize=11,color=green,ha='center',va='center',
 arrowprops={'arrowstyle':'-','color':green,'lw':.8,'shrinkB':1,'shrinkA':1},bbox={'facecolor':'white','alpha':.88,'edgecolor':'none','pad':.4})
a.set_title('One copy hides the lens',fontsize=10.6,fontweight='semibold',pad=2)
a=axs[1]; a.set_aspect('equal'); a.set(xlim=(-1.56,1.56),ylim=(-1.06,1.08));a.axis('off')
ys=[.76,0,-.76]
for i,y in enumerate(ys):
 for j,z in enumerate(ys):
  if (i,j)!=(1,0): a.plot([-.86,.86],[y,z],color='#83968e',lw=.93,zorder=1)
a.plot([-.86,.86],[ys[1],ys[0]],color=terra,lw=1.9,ls=(0,(4,2)),zorder=2)
for i,y in enumerate(ys):
 for x,dx,m,col,prefix in [(-.86,-.23,'o',green,'a'),(.86,.23,'s',ink,'b')]:
  a.plot(x,y,marker=m,ms=5.1,mec=col,mfc='white',mew=1.15,zorder=3)
  a.text(x+dx,y,'$%s_%d$'%(prefix,i+1),fontsize=9.6,va='center',ha='center',color=col)
a.set_title('A split into two triples',fontsize=10.6,fontweight='semibold',pad=2)
f.subplots_adjust(left=.01,right=.99,top=.88,bottom=.03,wspace=.10)
ts=datetime(2026,12,22,tzinfo=timezone.utc)
f.savefig(r/'homothet-lenses.pdf',metadata={'Title':'A hidden lens and a split into two triples','Author':'Alexander Tolmachev','CreationDate':ts,'ModDate':ts})
m={'Title':'A hidden lens and a split into two triples','Description':'A small green homothet covers the lens of two larger homothets of one nonsymmetric shape. Six labeled vertices and their nine cross-pairs model the hereditary planarity constraint.','Date':'2026-12-22'}
f.savefig(r/'homothet-lenses.svg',metadata=m)
f.set_size_inches(3,4.10);axs[0].set_position([.01,.52,.98,.38]);axs[1].set_position([.02,.04,.96,.38]);f.savefig(r/'homothet-lenses-mobile.svg',metadata=m)
