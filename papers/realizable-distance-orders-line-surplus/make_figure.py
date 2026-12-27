import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
k=3;L=k+1
labels=np.tile(np.arange(k),48)
m=len(labels)
windows={};i=0
while len(windows)<k:
 start=i;count=[0]*k
 while True:
  j=labels[i];i+=1
  if j not in windows:
   count[j]+=1
   if count[j]==4*L:windows[j]=(start,i);break
sign=np.zeros(m,dtype=int)
for j,(lo,hi) in windows.items():
 ii=np.flatnonzero(labels==j)
 inside=ii[(ii>=lo)&(ii<hi)]
 outside=ii[(ii<lo)|(ii>=hi)]
 sign[outside]=np.tile([1,-1],len(outside)//2)
 sign[inside]=[1]*L+[-1]*(2*L)+[1]*L
prefix=np.vstack([np.r_[0,np.cumsum(np.where(labels==j,sign,0))] for j in range(k)])
colors=['#264f72','#825a28','#31634e']
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(k,1,figsize=(8,2.85),sharex=True)
for j,ax in enumerate(axs):
 lo,hi=windows[j]
 ax.axvspan(lo,hi,color=colors[j],alpha=.10)
 ax.axhline(0,color='#9a9a9a',lw=.8)
 ax.axhline(1,color='#bbbbbb',lw=.6,ls=':')
 ax.step(np.arange(m+1),prefix[j],where='post',color=colors[j],lw=1.5)
 ax.set_ylim(-4.65,5.65);ax.set_yticks([-4,0,4]);ax.set_ylabel(r'$(C_j)_{'+str(j+1)+'}$',rotation=0,labelpad=13)
 ax.text((lo+hi)/2,5.1,'reserved cycle '+str(j+1),ha='center',color=colors[j],fontsize=9)
axs[-1].set_xlim(0,m);axs[-1].set_xlabel('Position in the prescribed edge order')
fig.tight_layout(pad=.45)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight');fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
