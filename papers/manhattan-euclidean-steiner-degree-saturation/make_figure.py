"""Generate the exact topology schematic in Figure 1 (no geometric optimization)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.linewidth':.8})
fig,ax=plt.subplots(figsize=(6.1,2.50))
pts = dict(a=(-.85,0),b=(.85,0),L=(-2.0,.62),R=(2.0,-.62),p1=(-.85,-1.15),p2=(-2.65,1.15),p3=(-2.65,.08),m2=(.85,1.15),m1=(2.65,-1.15),m3=(2.65,-.08))
ordinary=[('a','p1'),('L','p2'),('L','p3'),('b','m2'),('R','m1'),('R','m3')]
internal=[('a','L'),('a','b'),('b','R')]
for u,v in ordinary+internal:
 x,y=pts[u];X,Y=pts[v];marked=(u,v) in internal
 ax.plot([x,X],[y,Y],color='#147d78' if marked else '#444444',lw=2.2 if marked else 1.4,zorder=1)
for u,(x,y) in pts.items():
 ax.scatter([x],[y],s=26 if u in ['a','b','L','R'] else 18,c='#242424',zorder=3)
labels={'a':('$a$',.15,-.14),'b':('$b$',-.15,.14),'p1':('$+e_1$',0,-.18),'p2':('$+e_2$',-.23,.11),'p3':('$+e_3$',-.23,.0),'m2':('$-e_2$',0,.18),'m1':('$-e_1$',.23,-.11),'m3':('$-e_3$',.23,0)}
for u,(lab,dx,dy) in labels.items():
 x,y=pts[u];ax.text(x+dx,y+dy,lab,ha='center',va='center',fontsize=12)
ax.text(-1.43,.16,'$c_+$',color='#126d68',ha='center',va='center',fontsize=12)
ax.text(0,.15,'$x$',color='#126d68',ha='center',va='center',fontsize=12)
ax.text(1.43,-.16,'$c_-$',color='#126d68',ha='center',va='center',fontsize=12)
ax.set_xlim(-3.15,3.15);ax.set_ylim(-1.43,1.43);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,bottom=.02,top=.98)
fig.savefig(P/'figure-1.pdf',metadata={'Title':'Six-leaf topology','Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
