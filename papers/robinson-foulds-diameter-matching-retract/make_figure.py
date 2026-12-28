"""Illustrate the two owner-conditioned endpoint prefixes of a caterpillar."""
from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','pdf.fonttype':42})
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(8.6,3.8))
ax.set_xlim(-.45,12.45); ax.set_ylim(-1.9,2.95);ax.axis('off');
teal='#257a70'; amber='#a15f2d'; dark='#34444c'; pale='#e6f4f1'; pale2='#f8eee3'
# Internal path, with an unspecified number of intermediate vertices.
xs=[.75,1.85,2.95,4.05,7.95,9.05,10.15,11.25]
for pair in zip(xs[:-1],xs[1:]):
 a,b=pair
 if b-a>2: ax.plot([a,b],[0,0],color=dark,lw=1.5,ls=(0,(2,4)))
 else: ax.plot([a,b],[0,0],color=dark,lw=1.5)
for i,x in enumerate(xs):
 c=teal if i<4 else amber
 ax.plot([x],[0],marker='o',ms=4.5,mfc='white',mec=dark,zorder=5)
 if i in (0,7):
  sign=1 if i==0 else -1
  for dx,dy in [(-.45,1.0),(.38,1.0)]:
   ax.plot([x,x+dx],[0,dy],color=c,lw=1.7);ax.plot([x+dx],[dy],'o',ms=5,color=c)
 else:
  ax.plot([x,x],[0,.87],color=c,lw=1.5);ax.plot([x],[.87],'o',ms=4.5,color=c)
# Endpoint leaves; ordered extensions progress toward the middle.
for x,t,c in [(0.23,r'$e_1$',teal),(1.18,r'$e_2$',teal),(1.85,r'$x_1$',teal),(2.95,r'$x_2$',teal),(4.05,r'$x_3$',teal),(7.95,r'$y_3$',amber),(9.05,r'$y_2$',amber),(10.15,r'$y_1$',amber),(10.84,r'$f_1$',amber),(11.77,r'$f_2$',amber)]:
 ax.text(x,1.13 if t[1] in 'xy' else 1.28,t,ha='center',color=c,fontsize=12)
ax.text(6,.38,'middle permutation',ha='center',fontsize=10,color=dark)
ax.text(6,-.33,'internal path',ha='center',fontsize=10,color=dark)
for x,dx,c,label in [(1.0,3.05,teal,'from the first endpoint'),(11.0,-3.05,amber,'from the last endpoint')]:
 ax.add_patch(FancyArrowPatch((x,1.8),(x+dx,1.8),arrowstyle='-|>',mutation_scale=12,color=c,lw=1.2))
 ax.text(x+dx/2,2.05,label,ha='center',fontsize=11,color=c)
for x,c,bg,prefix,owner in [(.15,teal,pale,'x','e'),(6.34,amber,pale2,'y','f')]:
 rect=FancyBboxPatch((x,-1.47),5.51,.85,boxstyle='round,pad=0.1,rounding_size=0.1',linewidth=1,edgecolor=c,facecolor=bg)
 ax.add_patch(rect); ax.text(x+2.75,-.91,rf'$o({owner}\cup\{{{prefix}_1,\ldots,{prefix}_t\}})={owner}$',ha='center',va='center',fontsize=13,color=c)
 ax.text(x+2.75,-1.27,r'$t=1,2,3$',ha='center',va='center',fontsize=10,color=c)
ax.text(6,2.65,'Small split ownership at the two cherries',ha='center',fontsize=14,fontweight='semibold',color=dark)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
