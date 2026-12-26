"""Schematic of the recursive diamond gadget F_(n+1)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'mathtext.fontset':'dejavusans'})
teal='#004646'; navy='#314f75'; dark='#223333'
pos={'a':(-1.12,0),'b':(1.12,0),'x':(0,.68),'y':(0,-.68),
     'zx':(-1.12,1.10),'zy':(-1.12,-1.10)}
fig,ax=plt.subplots(figsize=(4.35,2.95),layout='constrained')
for i,j in [('a','x'),('a','y'),('b','x'),('b','y'),('x','y')]:
    x1,y1=pos[i]; x2,y2=pos[j]
    ax.plot([x1,x2],[y1,y2],color=dark,lw=1.6,zorder=1)
for i,j,xy in [('a','zx',(-1.30,.55)),('zx','x',(-.48,1.03)),
               ('a','zy',(-1.30,-.55)),('zy','y',(-.48,-1.03))]:
    x1,y1=pos[i]; x2,y2=pos[j]
    ax.plot([x1,x2],[y1,y2],color=navy,lw=1.5,dashes=(3,2),zorder=1)
    ax.text(*xy,r'$F_n$',ha='center',va='center',color=navy,
            bbox={'boxstyle':'round,pad=.08','facecolor':'white','edgecolor':'none'})
offsets={'a':(-.14,-.01),'b':(.14,-.01),'x':(.15,.06),'y':(.15,-.06),
         'zx':(-.20,.12),'zy':(-.20,-.12)}
names={'a':r'$a$','b':r'$b$','x':r'$x$','y':r'$y$','zx':r'$z_x$','zy':r'$z_y$'}
for name,(x,y) in pos.items():
    root=name in ('a','b')
    ax.scatter([x],[y],s=78 if root else 55,color=teal if root else dark,
               edgecolor='white',linewidth=.65,zorder=3)
    dx,dy=offsets[name]
    ax.text(x+dx,y+dy,names[name],color=dark,ha='center',va='center',zorder=4)
ax.set(xlim=(-1.61,1.46),ylim=(-1.35,1.35),aspect='equal')
ax.axis('off')
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
