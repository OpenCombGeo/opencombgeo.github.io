"""Generate the depth-three decision tree; each leaf fixes its path signs."""
from pathlib import Path
from datetime import datetime, timezone
import os
os.environ['SOURCE_DATE_EPOCH']='1798416000'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.unicode_minus':False})
P=Path(__file__).parent
fig,ax=plt.subplots(figsize=(11.2,3.8))
ax.set_xlim(-.58,7.58); ax.set_ylim(-.72,3.45); ax.axis('off')
xy={}
for level in range(4):
 for j in range(2**level):
  xy[level,j]=((j+.5)*8/(2**level)-.5,3-level)
for level in range(3):
 for j in range(2**level):
  x,y=xy[level,j]
  for b in (0,1):
   a,z=xy[level+1,2*j+b]
   ax.plot([x,a],[y,z],color='#546371',lw=1.5,zorder=1)
   ax.text(.52*x+.48*a,.52*y+.48*z,'−' if b==0 else '+',ha='center',va='center',color='#1c6650',fontsize=12,bbox=dict(facecolor='white',edgecolor='none',pad=.3),zorder=2)
  ax.text(x,y,f'$x_{2**level+j}$',ha='center',va='center',bbox=dict(boxstyle='circle,pad=.30',fc='#e9f1f0',ec='#1c6650',lw=1.25),zorder=3)
for j in range(8):
 x,y=xy[3,j]
 bits=[int(q) for q in f'{j:03b}']; node=1; labels=[]
 for bit in bits:
  labels.append(f'{node}'+('+' if bit else '−'))
  node=2*node+bit
 ax.text(x,y,' '.join(labels),ha='center',va='center',fontsize=9,bbox=dict(boxstyle='round,pad=.30',fc='#f7f5ec',ec='#9b915e',lw=.8),zorder=4)
ax.text(3.5,-.32,'Leaf label: coordinate index and its fixed sign; all other coordinates are free.',ha='center',va='center',fontsize=10,color='#3c4855')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(P/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo figure generator'})
