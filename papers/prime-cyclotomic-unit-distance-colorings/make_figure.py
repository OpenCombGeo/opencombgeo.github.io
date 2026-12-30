"""Exact chromatic classification as a schematic table of denominator levels."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from datetime import datetime,timezone
from pathlib import Path
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'pdf.fonttype':42,'font.family':'DejaVu Sans'})
fig,ax=plt.subplots(figsize=(8,3.35),layout='constrained')
rows=[(13,2,4),(19,3,4),(31,5,3),(37,6,3),(43,7,3)]
for k,(p,s,m) in enumerate(rows):
 y=4-k
 for h in range(10):
  c=3 if h<s else m
  ax.add_patch(Rectangle((h-.44,y-.37),.88,.74,facecolor='#dbf0e9' if c==3 else '#ffdfc2',edgecolor='#64748b',lw=.6))
  ax.text(h,y,str(c),ha='center',va='center',color='#173c40',fontsize=11)
 ax.plot([s-.5,s-.5],[y-.46,y+.46],linestyle='--',color='#0f172a',lw=1.6)
 ax.text(9.63,y,'→',ha='center',va='center',fontsize=15)
ax.set_yticks(range(5),[r'$p=43$',r'$p=37$',r'$p=31$',r'$p=19$',r'$p=13$'])
ax.set_xticks(range(10));ax.set_xlabel('Denominator height $h$')
ax.set_xlim(-.62,9.95);ax.set_ylim(-.6,4.6);ax.tick_params(length=0)
for sp in ax.spines.values():sp.set_visible(False)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,30,tzinfo=timezone.utc),'ModDate':datetime(2026,12,30,tzinfo=timezone.utc)})
fig.savefig(root/'figure-1.png',dpi=180)
