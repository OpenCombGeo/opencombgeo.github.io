"""Draw an active graph and all six corresponding maximal-independent-set sign vectors."""
from pathlib import Path
import itertools, os, datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
p=Path(__file__).resolve().parent
os.environ['SOURCE_DATE_EPOCH']='1798416000'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.0,2.7),gridspec_kw={'width_ratios':[1.0,1.55]})
ax=axs[0]; ax.set_xlim(-.35,3.55); ax.set_ylim(-.3,1.8);ax.set_aspect('equal');ax.axis('off')
xy={1:(.15,.25),2:(1.35,.25),3:(.75,1.30),4:(2.08,.75),5:(3.18,.75)}
for i,j in [(1,2),(2,3),(3,1),(4,5)]:
    ax.plot([xy[i][0],xy[j][0]],[xy[i][1],xy[j][1]],color='#334155',lw=1.8,zorder=1)
for i,(x,y) in xy.items():
    ax.add_patch(Circle((x,y),.16,fc='white',ec='#334155',lw=1.8,zorder=2)); ax.text(x,y,str(i),ha='center',va='center',zorder=3)
ax.text(.75,-.10,'Triangle',ha='center',va='top',color='#475569');ax.text(2.63,.43,'Edge',ha='center',va='top',color='#475569')
ax.set_title(r'Active graph $H_c$',fontsize=12,pad=6)
ax=axs[1];ax.set_xlim(-1.30,5.1);ax.set_ylim(-.12,6.8);ax.axis('off');ax.set_title(r'Witnesses $u^I/\delta$',fontsize=12,pad=6)
for k in range(5):ax.text(k+.46,6.37,str(k+1),ha='center',va='center',weight='medium')
ax.text(-.68,6.37,r'$I$',va='center',ha='center',weight='medium')
for row,(i,j) in enumerate(itertools.product(range(1,4),range(4,6))):
    y=5.75-row*.94;ax.text(-.68,y-.43,f'{{{i}, {j}}}',ha='center',va='center')
    for k in range(1,6):
        neg=k in (i,j); color=('#DBEAFE' if neg else '#FFE4DD');txt=('#1D4ED8' if neg else '#C2410C')
        ax.add_patch(Rectangle((k-1+.04,y-.86),.84,.84,facecolor=color,edgecolor='white'))
        ax.text(k-.54,y-.44,'−1' if neg else '+1',color=txt,ha='center',va='center',fontsize=10)
fig.subplots_adjust(left=.035,right=.98,bottom=.02,top=.89,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180)
