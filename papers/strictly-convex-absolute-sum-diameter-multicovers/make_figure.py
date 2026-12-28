"""Illustrate a two-block radial join and projection coloring of a 4x4 grid."""
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
root=Path(__file__).parent
matplotlib.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,3,figsize=(7.1,2.38),gridspec_kw={'width_ratios':[1,1.15,1]})
colors=['#2f7165','#6aa89b','#c79448','#9e6852']
for ax,kind in [(axs[0],'row'),(axs[2],'column')]:
    ax.set_aspect('equal')
    ax.set_xlim(-.12,4.12);ax.set_ylim(-.12,4.12);ax.axis('off')
    for i in range(4):
        for h in range(4):
            color=colors[i if kind=='row' else h]
            ax.add_patch(Rectangle((h,3-i),1,1,facecolor=color+'32',edgecolor='white',linewidth=2))
            ax.plot(h+.5,3.5-i,'o',color=color,markersize=7)
    ax.set_title('Row projection' if kind=='row' else 'Column projection',fontsize=11,weight='medium',color='#283b38',pad=8)
    ax.text(2,-.33,'s = 0' if kind=='row' else 's = 1',ha='center',color='#374c48',fontsize=10)
ax=axs[1];ax.set_aspect('equal')
ax.set_xlim(-.17,1.15);ax.set_ylim(-.18,1.16)
theta=np.linspace(0,np.pi/2,120)
x=np.cos(theta);y=np.sin(theta)
ax.fill_between(x,y,0,color='#edf4f2')
ax.plot(x,y,color='#246b5e',lw=2.2)
ax.axhline(0,color='#8b9b97',lw=.8);ax.axvline(0,color='#8b9b97',lw=.8)
ax.scatter([1,0],[0,1],color='#ba8442',s=30,zorder=3)
ax.scatter([2**-.5],[2**-.5],color='#246b5e',s=22,zorder=3)
ax.annotate('interior\nradius',xy=(2**-.5,2**-.5),xytext=(.17,.43),fontsize=8.5,arrowprops=dict(arrowstyle='->',color='#526967',lw=.7),color='#344a46')
ax.text(1,-.07,'(1,0)',ha='center',va='top',fontsize=8.5)
ax.text(-.06,1,'(0,1)',ha='right',va='center',fontsize=8.5)
ax.text(1.13,.055,r'$\alpha$',ha='right',va='bottom',fontsize=9)
ax.text(-.035,1.15,r'$\beta$',ha='right',va='top',fontsize=9)
ax.set_xticks([]);ax.set_yticks([])
for spine in ax.spines.values():spine.set_visible(False)
ax.set_title('Radius arc',fontsize=11,weight='medium',color='#283b38',pad=8)
fig.subplots_adjust(left=.025,right=.975,bottom=.18,top=.88,wspace=.16)
date=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date,'Title':'Radial join and grid projections'})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Title':'Radial join and grid projections'})
plt.close(fig)
