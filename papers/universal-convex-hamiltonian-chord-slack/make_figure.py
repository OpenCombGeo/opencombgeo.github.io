import os
os.environ.setdefault('SOURCE_DATE_EPOCH','1798675200')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
root=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(8,3.3),layout='constrained')
n=40
t=2*np.pi*np.arange(n)/n
p=np.column_stack([np.cos(t),np.sin(t)])
pairs=[(16,23),(14,24),(12,25),(11,28),(9,29)]
colors=plt.cm.viridis(np.linspace(.1,.8,len(pairs)))
ax=axs[0]
ax.plot(*np.vstack([p,p[0]]).T,color='#80868b',lw=1)
ax.scatter(*p.T,s=12,color='#444444',zorder=3)
for i,((a,b),c) in enumerate(zip(pairs,colors),1):
    ax.plot(*p[[a,b]].T,color=c,lw=2.2)
ax.set_aspect('equal');ax.axis('off');ax.set_title('Nested chords')
ax=axs[1]
r=np.array([(b-a)/2 for a,b in pairs]);c=np.array([(a+b)/2 for a,b in pairs])
ax.plot(r,c,color='#888888',lw=1.5)
ax.scatter(r,c,c=colors,s=55,zorder=3)
ax.plot(r,c+3,ls='--',color='#777777',lw=1.2)
ax.scatter(r,c+3,facecolors='none',edgecolors=colors,s=55,zorder=3)
ax.annotate('',xy=(r[-1],c[-1]+2.9),xytext=(r[-1],c[-1]+.1),arrowprops=dict(arrowstyle='->',color='#777777'))
ax.text(r[-1]-.18,c[-1]+1.5,'cyclic shift',ha='right',va='center',fontsize=8)
ax.set_xlabel('Radius  $(b-a)/2$');ax.set_ylabel('Center  $(a+b)/2$');ax.set_title('Radius–center representation');ax.grid(alpha=.18)
fig.savefig(root/'figure-1.pdf',metadata={'Creator':'OpenCombGeo'})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
