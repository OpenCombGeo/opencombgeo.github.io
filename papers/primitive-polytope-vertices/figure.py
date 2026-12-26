"""Illustrate the grouping operation and the exact vertex-count ratios."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans','axes.labelsize':10})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.65),layout='constrained')
teal='#004646'; gold='#ad6a30'; gray='#b6bfc3'
a=axs[0]; a.set_aspect('equal')
a.fill([0,2.3,1.43],[0,.5,2.13],color=gray,alpha=.17)
for v in [(2.3,.5),(1.43,2.13)]:a.plot([0,v[0]],[0,v[1]],color=teal,lw=1.6)
for v in [(1.15,.25),(1.89,.41),(.715,1.065),(1.2,1.79)]:a.plot(*v,'o',color=teal,ms=5)
for v in [(1.21,.91),(1.55,1.08)]:a.plot(*v,'o',color=gold,ms=5)
a.text(1.63,-.02,'group 1',ha='center',color=teal);a.text(.52,1.56,'group 2',ha='center',color=teal)
a.text(1.88,1.25,'extra\ncolumns',ha='center',va='center',color=gold,fontsize=9)
a.text(-.06,-.13,'0',fontsize=9);a.set_xlim(-.18,2.6);a.set_ylim(-.22,2.35);a.axis('off');a.set_title('Extreme-ray grouping (schematic)',fontsize=10)
a=axs[1]; d=np.arange(3,21);non=np.maximum(.75,(d+5)/16);all_=np.maximum(1,non)
a.plot(d,non,lw=2.5,color=teal,marker='o',ms=3,label='Noncubes')
a.plot(d,all_,lw=1.4,color=gold,ls='--',label='All primitive polytopes')
a.axhline(1,color='#666666',lw=.8,ls=':');a.plot(11,1,'o',mfc='white',mec=teal,ms=6,zorder=4)
a.annotate('Equality',xy=(11,1),xytext=(7.5,1.18),fontsize=8,arrowprops=dict(arrowstyle='-',lw=.7,color=teal))
a.set(xlabel='Dimension $d$',ylabel='Maximal vertices divided by $2^d$',xticks=[3,7,11,15,20],ylim=(.68,1.67),xlim=(2.6,20.4),title='Exact maxima through dimension 20')
a.legend(loc='upper left',fontsize=8,frameon=False);a.grid(alpha=.21,color=gray,linewidth=.7)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
