"""Draw the exact adjacency lists of T(3,3) and its complement."""
from pathlib import Path
from datetime import datetime, timezone
from itertools import combinations
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7.1,3.0))
colors=['#04796c','#b34726','#304d8a']
for shift in [0,3.25]:
    p=[]
    for i in range(3):
        a=np.pi/2+2*np.pi*i/3
        c=np.array([shift,0])+.87*np.array([np.cos(a),np.sin(a)])
        for theta in a+(0 if shift else .835)+np.arange(3)*2*np.pi/3:
            p.append(c+.39*np.array([np.cos(theta),np.sin(theta)]))
    for j,k in combinations(range(9),2):
        same=j//3==k//3
        if same==bool(shift):
            ax.plot(*np.column_stack([p[j],p[k]]),color=colors[j//3] if same else '#657588',lw=2 if same else 1.05,zorder=1)
    ax.scatter(*np.array(p).T,c=np.repeat(colors,3),s=94,zorder=2,ec='white',lw=1)
    ax.text(shift,-1.13,'Rips graph   $T(3,3)$' if not shift else 'Complement   $3K_3$',ha='center',va='center',color='#182f42',size=13)
ax.axis('off');ax.set_aspect('equal');ax.set(xlim=(-1.35,4.54),ylim=(-1.34,1.42))
fig.subplots_adjust(left=0,bottom=0,right=1,top=1)
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
