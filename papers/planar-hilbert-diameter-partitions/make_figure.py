from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

p = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif', 'mathtext.fontset':'stix',
                     'font.size':10, 'pdf.fonttype':42, 'savefig.dpi':180})
fig, axes = plt.subplots(1,2,figsize=(6.1,2.7))
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.93,wspace=.22)
ax=axes[0]
a,b,c,e=[np.array(x) for x in [(-1.04,-.61),(.99,-.75),
                               (.84,.73),(-.83,.66)]]
boundary=[a,(-.32,-.88),b,c,(.10,.88),e]
ax.add_patch(Polygon(boundary,closed=True,facecolor='#f6f7f6',
                     edgecolor='#a0a9ac',lw=1))
for u,v in [(a,e),(b,c)]:
    w=v-u
    ax.plot(*np.column_stack([u-.34*w,v+.34*w]),color='#a8b2b7',lw=.8)
    ax.plot(*np.column_stack([u,v]),color='#31596b',lw=2.1)
for u,v in [(a,b),(c,e)]:
    ax.plot(*np.column_stack([u,v]),color='#a96338',lw=1.8,zorder=3)
for u,v in [(a,c),(b,e)]:
    ax.plot(*np.column_stack([u,v]),color='#596b75',lw=1.1,ls=(0,(4,2)),zorder=3)
t=np.linalg.solve(np.column_stack([c-a, -(e-b)]),b-a)[0]
o=a+t*(c-a)
ax.scatter(*o,s=15,color='#33424a',zorder=5)
ax.text(*(o+[.07,-.15]),r'$o$',fontsize=12,color='#33424a')
for u,lbl,offset in [(a,'a',(-.15,-.13)),(b,'b',(.09,-.13)),
                     (c,'c',(.10,.12)),(e,'e',(-.17,.12))]:
    ax.scatter(*u,s=32,color='#33424a',zorder=5)
    ax.text(*(u+offset),'$'+lbl+'$',fontsize=12,ha='center',va='center')
ax.set(xlim=(-1.5,1.5),ylim=(-1.28,1.28),aspect='equal');ax.axis('off')
ax=axes[1]
ax.add_patch(Rectangle((-1,-1),2,2,edgecolor='#647681',
                       facecolor='#fafafa',lw=1.4))
r=.58
for i,j,col in [(-1,-1,'#e8e4df'),(-1,0,'#e1e8e9'),
                (0,-1,'#e1e8e9'),(0,0,'#e8e4df')]:
    ax.add_patch(Rectangle((i*r,j*r),r,r,facecolor=col,edgecolor='none'))
ax.add_patch(Rectangle((-r,-r),2*r,2*r,edgecolor='#33424a',
                       facecolor='none',lw=1.2))
ax.plot([-r,r],[0,0],color='#647681',lw=.9)
ax.plot([0,0],[-r,r],color='#647681',lw=.9)
for i,j in [(-1,-1),(-1,1),(1,-1),(1,1)]:
    ax.scatter(i*r,j*r,s=26,color='#a96338',zorder=5)
ax.text(.0,1.10,r'$\Omega$',ha='center',va='bottom',fontsize=11)
ax.text(r+.08,r+.09,r'$(r,r)$',ha='left',va='bottom',fontsize=10)
ax.text(0,-r-.12,r'$K$',ha='center',va='top',fontsize=11)
ax.set(xlim=(-1.24,1.38),ylim=(-1.20,1.34),aspect='equal');ax.axis('off')
stamp=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,
                                      'Title':'Hilbert diameter chords and the quadrilateral exception'})
fig.savefig(p/'figure-1.png',metadata={'Software':'OpenCombGeo'})
plt.close(fig)
