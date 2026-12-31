from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7,2.1))
for x,name in [(0,'E'),(3.6,'F')]:
    ax.add_patch(Circle((x,0),.5,edgecolor='#1f5250',facecolor='#dbe9e5',lw=1.6))
    ax.text(x,-.75,'$'+name+'$',ha='center',color='#1f5250',fontsize=12)
for i,x in enumerate([1.,1.8,2.6],1):
    ax.add_patch(Circle((x,0),.5,edgecolor='#ad5636',facecolor='#efd9ca',alpha=.8,lw=1.4))
    ax.text(x,.77,'$C_'+str(i)+'$',ha='center',color='#86462e',fontsize=11)
ax.plot([.5,3.1],[0,0],color='#292929',lw=1.5,zorder=5)
ax.plot([.5,3.1],[0,0],'o',color='#292929',ms=4,zorder=6)
ax.annotate('',xy=(3.1,-.38),xytext=(.5,-.38),arrowprops={'arrowstyle':'<->','color':'#333333','lw':1.})
ax.text(1.8,-.52,'$2<t<3$',ha='center',va='top',fontsize=11)
ax.set(xlim=(-.6,4.2),ylim=(-.95,.95),aspect='equal'); ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
