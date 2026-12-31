"""Draw the exact three-block illustration."""
from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
blocks=[{1,2,3},{3,4,5},{5,6,7}]
assert all(len(a)==3 for a in blocks)
assert all(len(a&b)<=1 for i,a in enumerate(blocks) for b in blocks[i+1:])
fig,ax=plt.subplots(figsize=(7,2.4),layout='constrained')
colors=['#347c72','#ad7934','#6b729d']
for i,row in enumerate(blocks):
    for j in range(1,8):
        c=colors[i] if j in row else '#f7f8fa'
        ax.add_patch(Rectangle((j-.45,2-i-.4),.9,.8,facecolor=c,edgecolor='#aab4ba',linewidth=.75))
        ax.text(j,2-i,'1' if j in row else '0',ha='center',va='center',fontsize=12,color='white' if j in row else '#87919b')
ax.set_xlim(.4,7.6);ax.set_ylim(-.6,2.65);ax.set_xticks(range(1,8));ax.xaxis.tick_top()
ax.set_yticks([2,1,0],['$B_1$','$B_2$','$B_3$'])
ax.tick_params(length=0,pad=7);ax.set_aspect('equal')
for sp in ax.spines.values():sp.set_visible(False)
root=Path(__file__).parent
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,31,tzinfo=timezone.utc),'ModDate':datetime(2026,12,31,tzinfo=timezone.utc)})
fig.savefig(root/'figure-1.png',dpi=180)
