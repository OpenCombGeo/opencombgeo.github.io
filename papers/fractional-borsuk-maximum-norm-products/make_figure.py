"""Illustrate the two compact product formulas on a two-point pair."""
from pathlib import Path
from itertools import combinations
import os,datetime
os.environ.setdefault('MPLCONFIGDIR','/tmp/ocg-fractional-borsuk-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
p=Path(__file__).parent
fig,axs=plt.subplots(1,2,figsize=(6.1,2.4),constrained_layout=True)
v=[(0,0),(1,0),(1,1),(0,1)]
for ax,title,edgepairs,colors,formula in [
 (axs[0],'Maximum metric',list(combinations(range(4),2)),['#1b5b95','#db6b2b','#289262','#9a4f9e'],r'$\tau=2\times 2=4$'),
 (axs[1],'Strictly increasing metric',[(0,2),(1,3)],['#1b5b95','#db6b2b','#db6b2b','#1b5b95'],r'$\tau=\min(2,2)=2$')]:
 for a,b in edgepairs:
  ax.plot([v[a][0],v[b][0]],[v[a][1],v[b][1]],color='#55585a',lw=1.35,zorder=1)
 for i,(x,y) in enumerate(v):
  ax.scatter(x,y,c=colors[i],s=105,edgecolors='white',linewidth=1,zorder=5)
 ax.set(xlim=(-.28,1.28),ylim=(-.24,1.28),aspect='equal',title=title)
 ax.text(.5,-.19,formula,ha='center',va='center',fontsize=11)
 ax.axis('off')
meta={'CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)}
fig.savefig(p/'figure-1.pdf',metadata=meta,bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'OpenCombGeo analytical illustration'})
