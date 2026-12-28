from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch
from matplotlib.lines import Line2D
from datetime import datetime, timezone
root=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False})
fig,axs=plt.subplots(1,2,figsize=(8.6,2.52),gridspec_kw={'width_ratios':[1.10,1]})
# A schematic graph of |g(t)|^p near the zero, versus one integral-order example.
ax=axs[0]
t=np.linspace(-.86,.86,400)
ax.plot(t,0.82*np.abs(t)**np.sqrt(2),color='#007f76',lw=2.4,label=r'$|g(t)|^p$, $mp\notin\mathbb{Z}$')
ax.plot(t,0.82*t*t,color='#a36c32',lw=1.6,ls='--',label='Example integer-order term')
ax.axvline(0,color='#9da6ac',lw=.8,ls=':');ax.axhline(0,color='#c5cbcf',lw=.75)
ax.scatter([0],[0],s=22,color='#203543',zorder=4)
ax.text(0,-.08,r'$t_0$',ha='center',va='top',color='#283b48')
ax.annotate('positive leading coefficient',xy=(.43,.25),xytext=(.10,.66),color='#065c55',fontsize=8.5,arrowprops=dict(arrowstyle='->',color='#007f76',lw=1))
ax.set(xlim=(-1.05,1.05),ylim=(-.14,.91),xticks=[],yticks=[])
ax.legend(loc='upper left',fontsize=8.4,frameon=False,borderaxespad=.3)
ax.set_title('(a) Irrational endpoint',fontweight='bold',loc='left',pad=8)
# Abstract incidence grid: conjugate labels are opposite corners, cross lines are perimeter edges.
ax=axs[1]
pts={'a':(-.72,.58),'abar':(.72,-.58),'b':(.72,.58),'bbar':(-.72,-.58)}
for left in ('a','abar'):
 for right in ('b','bbar'):
  x=[pts[left][0],pts[right][0]];y=[pts[left][1],pts[right][1]]
  ax.plot(x,y,color='#426d88',lw=1.9,zorder=1)
for i,j,text in [('a','abar',r'$a,\bar a$'),('b','bbar',r'$b,\bar b$')]:
 x,y=pts[i];xx,yy=pts[j]
 ax.plot([x,xx],[y,yy],color='#a36c32',lw=1.25,ls=':',zorder=0)
for k,lbl in [('a',r'$[a]$'),('abar',r'$[\bar a]$'),('b',r'$[b]$'),('bbar',r'$[\bar b]$')]:
 x,y=pts[k];ax.scatter([x],[y],s=64,color='#1e4c69',edgecolor='white',linewidth=.75,zorder=4)
 ax.text(x+(-.12 if x<0 else .12),y,lbl,ha='right' if x<0 else 'left',va='center',fontsize=11)
ax.text(0,.84,'four cross lines in $P=0$',ha='center',color='#305c76',fontsize=9)
ax.text(0,-.86,'dotted: conjugate pairing, not required in $P=0$',ha='center',color='#8a5c2f',fontsize=8.2)
ax.set(xlim=(-1.16,1.16),ylim=(-1.02,1.02),xticks=[],yticks=[]);ax.set_aspect('equal')
ax.set_title('(b) Complex projective grid',fontweight='bold',loc='left',pad=8)
fig.subplots_adjust(left=.07,right=.98,top=.86,bottom=.07,wspace=.31)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc),'Creator':'OpenCombGeo'})
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',metadata={'Software':'OpenCombGeo'})
