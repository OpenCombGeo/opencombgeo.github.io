"""Incidence graphs of complete-root stars; illustrative, not a certificate."""
from datetime import datetime, timezone
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.5,2.95),constrained_layout=True)
green='#176b5b'; blue='#3f639d'; grey='#73878b'; amber='#b66d24'
n=4
full={(i,j) for i in range(1,5) for j in range(1,5) if i!=j}
free={(1,2)}|{(i,j) for i in range(2,5) for j in (1,3,4) if i!=j}
def plot(ax,edges,right,source_color,target_color):
    L={i:4-i for i in range(1,5)}
    R={j:3-i for i,j in enumerate(right)}
    for i,j in sorted(edges):
        c=source_color[i]; ax.plot([0,2],[L[i],R[j]],lw=1.5,color=c,alpha=.72,zorder=1)
    for i in L:
        ax.scatter(0,L[i],s=70,color=source_color[i],zorder=3)
        ax.text(-.15,L[i],str(i),ha='right',va='center',color='#243939')
    for j in R:
        ax.scatter(2,R[j],s=70,color=target_color[j],zorder=3)
        ax.text(2.15,R[j],str(j),ha='left',va='center',color='#243939')
    ax.text(0,3.55,'Source',ha='center',va='center',color=grey,fontsize=9)
    ax.text(2,3.55,'Target',ha='center',va='center',color=grey,fontsize=9)
    ax.set_xlim(-.48,2.48);ax.set_ylim(-.35,3.82);ax.axis('off')
plot(axs[0],full,[1,2,3,4],{i:blue for i in range(1,5)},{i:blue for i in range(1,5)})
plot(axs[1],free,[2,1,3,4],{1:amber,2:green,3:green,4:green},{2:amber,1:green,3:green,4:green})
axs[0].set_title('Prescribed centre: all 12 roots')
axs[1].set_title('Free centre: 8 roots in two components')
p=Path(__file__).parent
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
