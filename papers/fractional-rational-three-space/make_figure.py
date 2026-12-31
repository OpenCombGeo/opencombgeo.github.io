"""Draw the two equality patterns; no numerical inputs to the proof."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from pathlib import Path
import datetime
root=Path(__file__).parent
fig,axes=plt.subplots(1,2,figsize=(8,3.2))
for ax,pair in zip(axes,[False,True]):
    ax.set_xlim(0,8.5);ax.set_ylim(-.45,3.45);ax.axis('off')
    ax.set_title('Two compatible halves' if pair else 'One complete layer',fontsize=12,weight='medium')
    for j in range(4):
        x=0.25+2*j
        ax.text(x+.7,2.7,['000','011','101','110'][j],ha='center',fontsize=10)
        for k in range(8):
            # Two columns encode the coordinate agreed on by layers 000 and 011.
            c=(k>>2)&1; row=k&3
            fill=(j==0 and (not pair or c==0)) or (pair and j==1 and c==1)
            ax.add_patch(Rectangle((x+c*.7,.5+row*.48),.62,.40,facecolor='#137c80' if fill else '#e9edf0',edgecolor='#5c6872',lw=.65))
    ax.text(4.0,-.05,'8 selected residues in this parity component',ha='center',fontsize=9)
fig.tight_layout()
date=datetime.datetime(2026,12,31,tzinfo=datetime.timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date})
fig.savefig(root/'figure-1.png',dpi=180)
