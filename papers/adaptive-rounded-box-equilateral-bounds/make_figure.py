"""Draw the exact scalar-list illustration for the count-band method."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798416000'
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from datetime import datetime, timezone
p=Path(__file__).parent
s=np.array([.19,.31,.52,.52,.65,.73,.77,.91,.94,.98])
t=np.array([.04,.08,.23,.36,.45,.57,.57,.72,.84,.96])
def band(n):return -1 if n==0 else int(n).bit_length()-1
xs=np.unique(np.r_[0,s,t,1])
S=[];T=[]
for a,b in zip(xs[:-1],xs[1:]):
 u=(a+b)/2;S.append(np.sum(s>u));T.append(np.sum(t<u))
cuts=[0]+[float(xs[i]) for i in range(1,len(xs)-1) if (band(S[i-1]),band(T[i-1]))!=(band(S[i]),band(T[i]))]+[1]
# Distinguish singleton indices 2j from open interval indices 2j+1.
def cell(v):
 for j,c in enumerate(cuts):
  if abs(v-c)<1e-10:return 2*j
 return 2*(np.searchsorted(cuts,v)-1)+1
rows=[cell(x) for x in s];cols=[cell(y) for y in t]
C=np.array([[0 if x<=y else (2 if rows[i]==cols[j] else 1) for j,y in enumerate(t)] for i,x in enumerate(s)])
fig,ax=plt.subplots(1,2,figsize=(8.8,3.15),gridspec_kw={'width_ratios':[1.48,1]})
ax0,ax1=ax
for a,b in zip(cuts[:-1],cuts[1:]):
 if (cuts.index(a)%2)==0:ax0.axvspan(a,b,color='#dfeee9',alpha=.55,zorder=0)
for c in cuts[1:-1]:ax0.axvline(c,color='#868b8e',linestyle='--',linewidth=.75,zorder=1)
ax0.stairs(S,xs,label=r'$S(u)$',color='#236b57',linewidth=2,zorder=3)
ax0.stairs(T,xs,label=r'$T(u)$',color='#b76c3d',linewidth=2,zorder=3)
ax0.set(xlim=(0,1),ylim=(-.15,10.6),xlabel=r'$u$',ylabel='Count',title='(a) Dyadic count bands')
ax0.set_yticks([0,2,4,8,10]);ax0.legend(loc='upper center',frameon=False,ncol=2)
cmap=ListedColormap(['#f8f8f8','#92bcb0','#df965a'])
ax1.imshow(C,cmap=cmap,norm=BoundaryNorm([-.5,.5,1.5,2.5],3),interpolation='nearest')
ax1.set_xticks(range(len(t)),[f'{x:.2f}' for x in t],rotation=90,fontsize=7)
ax1.set_yticks(range(len(s)),[f'{x:.2f}' for x in s],fontsize=7)
ax1.set(title='(b) Ordered kernel blocks',xlabel=r'$t_y$',ylabel=r'$s_x$')
from matplotlib.patches import Patch
ax1.legend(handles=[Patch(facecolor='#92bcb0',label='Off-cell'),Patch(facecolor='#df965a',label='Residual')],loc='upper center',bbox_to_anchor=(.5,-.35),frameon=False,ncol=2,fontsize=8)
fig.tight_layout(pad=1)
meta={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata=meta)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
print('Scalar list cuts:',cuts,'positive entries:',np.sum(C>0),'residual entries:',np.sum(C==2))
