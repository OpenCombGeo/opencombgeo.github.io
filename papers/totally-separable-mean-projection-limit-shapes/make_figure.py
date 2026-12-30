"""Dyadic interior cubes, schematic only."""
from pathlib import Path
import math
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6,4.0))
a,b=2.4,1.65
inside=lambda x,y:(x/a)**2+(y/b)**2<=1+1e-12
def rec(x,y,L):
    if all(inside(x+i*L,y+j*L) for i in [0,1] for j in [0,1]):
        ax.add_patch(Rectangle((x,y),L,L,facecolor='#def0e9' if L>.5 else '#eef7f3',edgecolor='#39775f',lw=.6))
    elif L>.25 and x<a and x+L>-a and y<b and y+L>-b:
        for i in [0,1]:
            for j in [0,1]:rec(x+i*L/2,y+j*L/2,L/2)
rec(-4,-4,8)
ax.add_patch(Ellipse((0,0),2*a,2*b,fill=False,edgecolor='#29475c',lw=1.6))
ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-2.6,2.6); ax.set_ylim(-1.85,1.85)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,30,tzinfo=timezone.utc),'ModDate':datetime(2026,12,30,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
