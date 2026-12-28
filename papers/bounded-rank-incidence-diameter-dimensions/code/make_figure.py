"""Reproducible schematic for the graph and Hermite error; not a computation of embeddings."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime, timezone
p=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.size':11,'mathtext.fontset':'stix','font.family':'DejaVu Serif'})
teal='#087d75'; orange='#b66d24'; grey='#84909a'
fig,axs=plt.subplots(1,2,figsize=(8.25,2.77),gridspec_kw={'width_ratios':[1,1.22]})
ax=axs[0]
L=[(0,y) for y in (3,2,1,0)]; B=[(1.3,y) for y in (3,2,1,0)]; hub=B[0]
for x,y in L:
 ax.plot([x,hub[0]],[y,hub[1]],color=orange,lw=1.1,zorder=1)
for j,nn in enumerate(((0,2),(1,3),(2,))):
 for i in nn:
  ax.plot([L[i][0],B[j+1][0]],[L[i][1],B[j+1][1]],color=teal,lw=1.1,alpha=.85,zorder=2)
ax.scatter(*zip(*L),s=44,c=teal,zorder=3)
ax.scatter(*zip(*B[1:]),s=44,c=teal,zorder=3)
ax.scatter(*hub,s=59,c=orange,zorder=3)
for i,(x,y) in enumerate(L):
 ax.text(x-.14,y,rf'$t_{{{i+1}}}$',ha='right',va='center')
for lab,(x,y) in zip(['h','b_1','b_2','b_3'], B):
 ax.text(x+.14,y,rf'${lab}$',ha='left',va='center')
ax.set_xlim(-.48,1.8);ax.set_ylim(-.3,3.55)
ax.text(-.43,3.36,'(a)',ha='left',va='bottom',fontweight='bold')
ax.text(0,3.36,'Left',ha='center',va='bottom',color=teal)
ax.text(1.3,3.36,'Right',ha='center',va='bottom',color=teal)
ax.axis('off')
ax=axs[1]
t=np.linspace(0,1,400); roots=(.27,.73)
g=(t-roots[0])**2*(t-roots[1])**2
ax.plot(t,g, color=teal,lw=1.8,label=r'$C(t-\xi_1)^2(t-\xi_2)^2$')
ax.axhline(0,color=grey,lw=.9)
labels=[.11,*roots,.48,.9]
for x in labels: 
 y=(x-roots[0])**2*(x-roots[1])**2
 if x in roots:
  ax.scatter(x,0,c=orange,s=35,zorder=5)
 else:
  ax.scatter(x,y,c=teal,s=27,zorder=4); ax.plot([x,x],[0,y],ls=':',lw=.75,c=grey,zorder=1)
for i,x in enumerate(roots):
 ax.annotate(r'$\xi_%d$'%(i+1),(x,0),xytext=(0,-15),textcoords='offset points',ha='center',color=orange)
ax.set_xlabel('$t$',labelpad=16);ax.set_ylabel('Hermite error (schematic)',labelpad=5)
ax.set_xlim(-.015,1.015);ax.set_ylim(-.002,g.max()*1.14);ax.set_xticks([]);ax.set_yticks([])
ax.spines[['top','right']].set_visible(False)
ax.text(.01,.96,'(b)',transform=ax.transAxes,fontweight='bold',va='top')
ax.legend(loc='upper center',frameon=False,bbox_to_anchor=(.56,.98),fontsize=10)
fig.subplots_adjust(left=.025,right=.97,bottom=.22,top=.95,wspace=.31)
fig.savefig(p/'figures/interpolation-incidence.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo: analytic schematic'})
