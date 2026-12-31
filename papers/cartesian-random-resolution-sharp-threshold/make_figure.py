"""Plot the limiting separation curves, not simulated data."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8,4.7),dpi=160)
x=[j/400 for j in range(1601)]
for cap,col,style,lab in [(2/3,'#006d68','-','Ternary'),(1/2,'#ac491d','--','Binary')]:
    y=[0 if t<=1 else min(cap,1-1/t) for t in x]
    ax.plot(x,y,style,color=col,label=lab,lw=2.8)
    ax.scatter([1/(1-cap)],[cap],s=25,c=col,zorder=4)
ax.set(xlim=(0,4),ylim=(-.04,.78),xticks=[0,1,2,3,4],yticks=[0,.25,.5,2/3],yticklabels=['0','1/4','1/2','2/3'])
ax.set_xlabel('Number of landmarks / resolution threshold',fontsize=11,labelpad=7)
ax.set_ylabel('Minimum relative distance',fontsize=11,labelpad=9)
ax.set_title('Uniform random landmarks in Hamming spaces',loc='left',pad=12,color='#20354e',fontsize=14,weight='bold')
ax.grid(True,color='#e1e6eb',lw=.8)
ax.legend(frameon=False,loc='upper left',fontsize=11)
ax.spines[['top','right']].set_visible(False)
fig.tight_layout(pad=1.35)
fig.savefig(Path(__file__).with_name('figure-1.png'))
