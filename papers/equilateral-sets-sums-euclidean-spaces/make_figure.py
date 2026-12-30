"""Deterministic schematic, not a numerical verification or data plot."""
from pathlib import Path
from datetime import datetime, timezone
import os
os.environ.setdefault('MPLBACKEND','Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,2.65),dpi=140)
ax.set_xlim(0,14.4);ax.set_ylim(-.9,4.35);ax.axis('off')
colors=['#2d6d81','#b36a3c','#638b58']
points=[list(range(0,4)),list(range(4,8)),list(range(8,12))]
def row(y, groups):
    for i,grp in enumerate(groups):
        for j in grp:
            ax.add_patch(Rectangle((j+.4,y),.82,.58,facecolor=colors[i],edgecolor='white',linewidth=.9))
        x=sum(grp)/len(grp)+.81
        ax.text(x,y-.22,f'{len(grp)}',ha='center',va='top',color=colors[i],fontsize=10,fontweight='bold')
ax.text(.3,4.04,'Cyclic Fourier partition',weight='bold',va='center')
row(2.94,points)
for j in range(0,12,2):
    ax.plot([j+.43,j+2.17],[3.72,3.72],color='#4b5560',lw=.8)
    ax.plot([j+.43,j+.43],[3.62,3.72],color='#4b5560',lw=.8)
    ax.plot([j+2.17,j+2.17],[3.62,3.72],color='#4b5560',lw=.8)
ax.text(13.45,3.25,'4, 4, 4',ha='center',va='center',color='#374151')
ax.add_patch(FancyArrowPatch((3.82,2.9),(3.82,1.05),arrowstyle='-|>',mutation_scale=12,color='#374151',lw=1.1))
ax.text(4.05,1.96,'transfer one real column',color='#374151',va='center')
row(.42,[list(range(0,3)),list(range(3,8)),list(range(8,12))])
ax.text(13.45,.71,'3, 5, 4',ha='center',va='center',color='#374151')
ax.text(.3,-.48,'After rank adjustment',weight='bold',va='center')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
stamp=datetime(2026,12,30,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':stamp,'ModDate':stamp},facecolor='white')
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},facecolor='white')
plt.close(fig)
