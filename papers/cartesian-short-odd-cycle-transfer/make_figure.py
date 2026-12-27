import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from pathlib import Path
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6.3,2.4))
low=[(0,0,'A'),(1,0,'B'),(2,0,'A'),(3,0,'B'),(4,0,'A')]
up=[(0,1.45,'A'),(1.33,1.45,'C'),(2.67,1.45,'B'),(4,1.45,'A')]
for pts in (low,up):
 ax.plot([x for x,y,z in pts],[y for x,y,z in pts],c='#263746',lw=1.6,zorder=1)
for x in [0,4]:ax.plot([x,x],[0,1.45],c='#a44736',lw=1.7,ls='--',zorder=1)
colors={'A':'#dce8f4','B':'#d6ece3','C':'#f5e1b9'}
for x,y,z in low+up:
 ax.scatter([x],[y],s=440,c=colors[z],edgecolor='#263746',linewidth=1,zorder=2)
 ax.text(x,y,z,ha='center',va='center',fontsize=11,fontweight='medium',color='#263746',zorder=3)
ax.text(-.5,0,r'$b_0$',va='center',ha='right',fontsize=12)
ax.text(-.5,1.45,r'$b_1$',va='center',ha='right',fontsize=12)
ax.text(2,.725,'Both layers contain labels A and B',fontsize=11,ha='center',va='center',color='#344a56')
ax.set_xlim(-.9,4.35); ax.set_ylim(-.35,1.8);ax.set_aspect('equal'); ax.axis('off')
fig.tight_layout(pad=.15)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
