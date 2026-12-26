from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from datetime import datetime, timezone

out = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig, axes = plt.subplots(2, 1, figsize=(7.1, 3.25), sharex=True)
styles = [('#325f87', 0.30), ('#a56037', -0.30)]
points = [[1.1, 4.9], [3.0, 4.9]]
for i, (ax, (color, dx), xs) in enumerate(zip(axes, styles, points)):
    ax.add_patch(Rectangle((0.05,-0.73),5.98,1.46, facecolor='#f4f6f7', edgecolor='#a0a9ad', lw=0.8))
    ax.plot([0,6.1],[0,0],color='#2a2a2a',lw=1.2)
    ax.text(6.14,0,r'$\ell$',va='center',ha='left',size=12)
    ax.text(0.20,0.50,r'$P_%d$'%(i+1),ha='left',va='center',size=12)
    for x in xs:
        ax.plot([x-dx,x+dx],[-.65,.65],color=color,lw=2.2,solid_capstyle='round')
        ax.plot(x,0,'o',color=color,markersize=4)
    for j,x in enumerate([1.1,3.0,4.9],start=1):
        ax.plot(x,0,'o',color='#303030',markersize=3)
        ax.text(x+.11,-.18,r'$p_%d$'%j,ha='left',va='top',size=10)
    ax.text(6.55,0,r'$A_{%d}=\{%s\}$'%(i+1,('p_1,p_3' if i==0 else 'p_2,p_3')),va='center',ha='left',color=color,size=12)
    ax.set_xlim(-.12,8.35); ax.set_ylim(-.86,.86); ax.set_aspect('equal'); ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,hspace=.13)
stamp=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':stamp,'ModDate':stamp})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
