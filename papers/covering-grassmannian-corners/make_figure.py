from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6.1,3.0))
blue='#205a77'
ax.plot([0,1,1,0,0],[0,0,1,1,0],color='#a9b5b9',ls='--',lw=1.5)
ax.plot([0,0,1],[1,0,0],color=blue,lw=2.7)
ax.scatter([0,1,0],[0,0,1],s=75,color=blue,zorder=3)
ax.scatter([1],[1],s=75,facecolors='white',edgecolors=blue,linewidths=1.8,zorder=3)
ax.text(-0.04,-.10,r'$(x,y)$',ha='right',va='top',fontsize=12)
ax.text(1.05,-.10,r'$(x+d,y)$',ha='left',va='top',fontsize=12)
ax.text(-.04,1.10,r'$(x,y+d)$',ha='right',va='bottom',fontsize=12)
ax.text(1.04,1.10,r'$(x+d,y+d)$',ha='left',va='bottom',fontsize=12)
ax.text(.5,.52,'rank-one fiber',ha='center',va='center',fontsize=11,color='#45575c')
ax.set_xlim(-.60,1.75);ax.set_ylim(-.28,1.35);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
