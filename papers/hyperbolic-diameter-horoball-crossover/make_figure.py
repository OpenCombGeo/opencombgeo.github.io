"""Schematic shell-to-slab comparison and the analytic bounds in dimension two."""
from pathlib import Path
from datetime import datetime, timezone
import os
os.environ.setdefault('MPLCONFIGDIR', str(Path(__file__).resolve().parent/'mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Rectangle, Arc, FancyArrowPatch
import numpy as np
p=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(8.5,3.55),gridspec_kw={'width_ratios':[1.15,1]})
ax=axes[0]; ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.1,3.15); ax.set_ylim(-1.30,1.35)
teal='#297a83'; pale='#cae3e3'; gray='#82999f'; orange='#b55a2b'
ax.add_patch(plt.Circle((0,0),1,fill=False,color=gray,lw=1.5))
ax.add_patch(plt.Circle((0,0),.68,fill=False,color=gray,lw=1,ls='--'))
ax.add_patch(Wedge((0,0),1,-30,30,width=.32,facecolor=pale,edgecolor=teal,lw=1.6))
for a in [-30,30]:
 th=np.deg2rad(a); ax.plot([0,np.cos(th)],[0,np.sin(th)],ls=':',lw=.9,c=gray)
ax.scatter(0,0,c=gray,s=10); ax.text(-.09,-.13,'$o$',ha='right',va='top',fontsize=11)
ax.plot([-1,0],[0,0],lw=1,c=gray,ls=':')
ax.text(-.5,.075,'$R$',fontsize=12,ha='center')
ax.annotate('',xy=(1,0),xytext=(.68,0),arrowprops=dict(arrowstyle='<->',lw=1,color=teal))
ax.text(.84,.09,'$U$',fontsize=11,c=teal,ha='center')
ax.add_patch(FancyArrowPatch((1.03,0),(1.54,0),arrowstyle='->',mutation_scale=12,color=teal,lw=1.25))
x0=1.66; x1=2.97; y0=-.63; y1=.76
ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,facecolor=pale,edgecolor=teal,lw=1.6))
for y in [-.27,.13,.47]: ax.hlines(y,x0,x1,color=teal,lw=1,ls='--')
ax.text(x0-.08,y0,'$1$',ha='right',va='center',fontsize=11)
ax.text(x0-.08,y1,'$T$',ha='right',va='center',fontsize=11)
ax.text((x0+x1)/2,y0-.13,'horizontal scale $L$',ha='center',va='top',fontsize=9)
ax.text(0,-1.18,'polar shell',ha='center',fontsize=10,color='#333333')
ax.text((x0+x1)/2,1.05,'horoball slab',ha='center',fontsize=10,color='#333333')
ax.set_title('Exact diameter comparisons',fontsize=12)
ax=axes[1]
d=np.geomspace(.20,12,400)
c=np.sqrt(1-(2*np.cosh(d/4))**(-2))
lo=1/(-np.expm1(-d));hi=1/(c*(-np.expm1(-d/2)))
ax.fill_between(d,lo,hi,color=pale,label='allowed coefficient')
ax.plot(d,lo,c=teal,lw=1.7,label='lower bound')
ax.plot(d,hi,c=orange,lw=1.7,label='upper bound')
ax.axhline(1,lw=.9,c=gray,ls='--')
ax.set_xscale('log');ax.set_yscale('log');ax.set_xlim(.2,12);ax.set_ylim(.98,14)
ax.set_xticks([.2,.5,1,2,5,10],labels=['0.2','0.5','1','2','5','10'])
ax.set_yticks([1,2,5,10],labels=['1','2','5','10'])
ax.set_xlabel('target diameter $d$');ax.set_ylabel(r'$\ell\mu(d)/a_1$')
ax.set_title('Bounds when $n=2$',fontsize=12);ax.grid(alpha=.18,which='major')
ax.legend(loc='upper right',fontsize=8,frameon=False)
fig.subplots_adjust(left=.025,right=.98,bottom=.17,top=.88,wspace=.3)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
