from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
from itertools import product
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.0,2.25),gridspec_kw={'width_ratios':[1.0,1.34]})
red='#a85f37'; blue='#345776'; both='#6e6584'
look={0:(red,'o'),1:(blue,'s'),2:(both,'D')}
bounds=[(-.3,1.6,-.18,1.4),(-.32,2.69,-.21,1.57)]
for ax,n in zip(axs,[2,3]):
 if n==2: basis=[(.97,.03),(.22,.82)]
 else: basis=[(1.11,0),(.68,.35),(.21,.76)]
 coords={v:sum((b*np.array(q) for b,q in zip(v,basis)),start=np.array([0.,0.])) for v in product((0,1),repeat=n)}
 for v,xy in coords.items():
  for i,b in enumerate(v):
   if b!=0:continue
   w=list(v);w[i]=1;w=tuple(w); xy2=coords[w]
   ax.plot([xy[0],xy2[0]],[xy[1],xy2[1]],color='#a7a5a1',lw=1.5,zorder=1)
 for v,xy in coords.items():
  wt=sum(v)
  side=0 if wt<=1 and n-wt>1 else (1 if n-wt<=1 and wt>1 else 2)
  c,m=look[side]; special=wt in (0,n)
  ax.scatter(*xy,s=105 if special else 56,marker=m,facecolor=c if special or side==2 else 'white',edgecolor=c,lw=1.9,zorder=3)
  if special:
   ax.annotate(r'$E$' if wt==0 else r'$-E$',xy,xytext=(-9,-3) if wt==0 else (7,0),textcoords='offset points',ha='right' if wt==0 else 'left',va='center',color=c,fontsize=12)
 ax.set_title('Dimension '+str(n+1),fontweight='medium',fontsize=11,pad=2)
 ax.set_aspect('equal'); ax.axis('off'); x0,x1,y0,y1=bounds[n-2];ax.set_xlim(x0,x1);ax.set_ylim(y0,y1)
fig.legend(handles=[Line2D([],[],c=red,marker='o',markerfacecolor='white',ls='',label=r'Near $E$'),Line2D([],[],c=blue,marker='s',markerfacecolor='white',ls='',label=r'Near $-E$'),Line2D([],[],c=both,marker='D',markerfacecolor=both,ls='',label='Near both')],loc='lower center',frameon=False,ncol=3,fontsize=9,bbox_to_anchor=(.5,-.05))
fig.subplots_adjust(left=.10,right=.95,top=.88,bottom=.15,wspace=.17)
for ext in ('pdf','png'):
 fig.savefig(p/('figure-1.'+ext),dpi=210,facecolor='white',bbox_inches='tight',pad_inches=.05)
