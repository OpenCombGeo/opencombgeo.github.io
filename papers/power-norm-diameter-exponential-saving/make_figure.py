"""Schematic coordinate classes for the proof (not a numerical certificate)."""
from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
P=Path(__file__).parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,3,figsize=(10.5,2.1))
for ax in axs:
    ax.set_xlim(-.45,7.9);ax.set_ylim(-.9,3.8);ax.axis('off')
    ax.hlines(0,-.25,7.7,color='#8b9196',lw=.8)
bar='#6488a1';tiny='#c0c6c8';anchor='#d49f57';mismatch='#ac625c';outline='#3a5368'
def bars(ax,vals,colors,signs):
    for i,(h,col,sign) in enumerate(zip(vals,colors,signs)):
        ax.add_patch(Rectangle((i+.07,0),.7,h,fc=col,ec='white',lw=.5))
        ax.text(i+.42,-.22,sign,ha='center',va='top',fontsize=8,color='#34434a')
# Magnitudes, not signed bars: sign restrictions indicated under bars.
bars(axs[0],[2.65,.3,1.9,.13,.2,2.35,.17,.1],[bar,tiny,bar,tiny,tiny,bar,tiny,tiny],['','','','','','','',''])
axs[0].set_title('Sparse',fontweight='bold',pad=2)
for i in [0,2,5]:
    axs[0].add_patch(Rectangle((i+.01,-.03),.82,3.0,fill=False,ec=outline,ls='--',lw=.8))
axs[0].text(3.9,-.66,'net on a few coordinates',ha='center',fontsize=9)
bars(axs[1],[1.3,.12,2.3,.12,1.7,.1,1.15,.18],[anchor,tiny,bar,tiny,anchor,tiny,bar,tiny],['+','*','−','*','+','*','−','*'])
axs[1].set_title('Many tiny coordinates',fontweight='bold',pad=2)
for i in [0,4]:
    axs[1].add_patch(Rectangle((i+.01,-.03),.82,3.0,fill=False,ec='#b57f36',ls='--',lw=.8))
axs[1].text(3.9,-.66,'anchors; * = free sign',ha='center',fontsize=9)
bars(axs[2],[1.7,1.35,1.12,2.1,1.5,.9,1.82,1.28],[bar,bar,mismatch,bar,bar,mismatch,bar,bar],['+','−','×','+','−','×','+','−'])
axs[2].set_title('Dense',fontweight='bold',pad=2)
axs[2].hlines(1.25,-.2,7.75,color='#755552',ls='--',lw=.8)
axs[2].text(3.9,-.66,'× = allowed small mismatch',ha='center',fontsize=9)
fig.tight_layout(pad=.5)
date=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(P/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date,'Creator':'OpenCombGeo'})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
