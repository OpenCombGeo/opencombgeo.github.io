"""Illustrative common coordinate hitting set, not a geometric realization."""
from datetime import datetime, timezone
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch, FancyArrowPatch
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10.5,'mathtext.fontset':'stix'})
teal='#12736d'; ochre='#b86538'; blue='#345c8b'; gray='#62727e'
fig, axs=plt.subplots(1,2,figsize=(7.1,2.52),gridspec_kw={'width_ratios':[1,1.04]})
ax=axs[0]; ax.set_aspect('equal'); ax.axis('off');
for xy,col in [((0,0),teal),((1.22,0),ochre)]:
 ax.add_patch(Circle(xy,1.03,facecolor=col,alpha=.12,edgecolor='none'))
 ax.add_patch(Circle(xy,1.03,facecolor='none',edgecolor=col,lw=1.6))
ax.text(-.5,.33,r'$P(z_0)$',color=teal,ha='center',fontsize=12)
ax.text(1.72,.33,r'$P(y)$',color=ochre,ha='center',fontsize=12)
for x,y,c in [(-.36,-.30,teal),(-.74,-.16,teal),(.61,0,gray),(1.60,-.28,ochre),(1.98,-.14,ochre)]: ax.scatter([x],[y],s=22,color=c,zorder=6)
ax.annotate('nonempty\noverlap',xy=(.61,.0),xytext=(.61,-1.30),ha='center',va='top',color=gray,fontsize=9,arrowprops=dict(arrowstyle='-',color=gray,lw=.9))
ax.text(.61,1.22,r'$B=P(z_0)\cup P(y)$',ha='center',fontsize=12)
ax.set(xlim=(-1.2,2.42),ylim=(-1.81,1.57));
ax=axs[1]; ax.axis('off'); ax.set_xlim(0,4.0);ax.set_ylim(-.12,2.8)
# Case tree: full tail at top, disagreement in W determines which witness support must meet.
for x,y,w,h,txt,col in [(1.00,2.13,2.00,.49,'Full-tailed word $z$',gray),(.12,1.23,1.77,.57,'$W$-values differ',blue),(2.12,1.23,1.77,.57,'$W$-values agree',blue),(.12,.22,1.77,.61,'$P(z)$ hits $P(z_0)$',teal),(2.12,.22,1.77,.61,'$P(z)$ hits $P(y)$',ochre)]:
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.055,rounding_size=.055',facecolor=col+'12',edgecolor=col,lw=1.05));ax.text(x+w/2,y+h/2,txt,ha='center',va='center',color=col,fontsize=9.6)
for a,b in [((2,2.13),(1.005,1.80)),((2,2.13),(3.005,1.80)),((1.005,1.23),(1.005,.83)),((3.005,1.23),(3.005,.83))]:ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=9,lw=1,color=gray,shrinkA=1,shrinkB=1))
fig.subplots_adjust(left=.035,right=.985,top=.96,bottom=.07,wspace=.10)
base=Path(__file__).parent
fig.savefig(base/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(base/'figure-1.png',dpi=180)
