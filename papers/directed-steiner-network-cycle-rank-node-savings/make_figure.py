"""Reproduce the combinatorial theta-path schematic (not actual minimizer coordinates)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

out = Path(__file__).resolve().parent
plt.rcParams.update({'font.size': 10.5, 'font.family': 'DejaVu Sans', 'pdf.fonttype': 42})
fig, ax = plt.subplots(figsize=(7.1, 3.2))
dark = '#263746'
blue = '#356F9C'
green = '#00846E'
orange = '#C0602B'
u, v = (0, 0), (6.6, 0)
ports = [(1.7,1.18),(4.9,1.18),(1.7,-1.18),(4.9,-1.18)]
# The three paths of a theta graph, with port-to-port selected edges.
paths = [[u,ports[0],ports[1],v],[u,(2.3,0),(4.3,0),v],[u,ports[2],ports[3],v]]
for i, path in enumerate(paths):
    for j,(a,b) in enumerate(zip(path,path[1:])):
        active=(i in (0,2) and j==1)
        ax.plot([a[0],b[0]],[a[1],b[1]],color=blue if active else dark,
                lw=3.0 if active else 1.65,ls='--' if i==1 else '-',zorder=1)
ax.scatter(*zip(u,v),s=60,c=dark,zorder=4)
ax.text(-.18,0,'$u$',ha='right',va='center',fontsize=12)
ax.text(6.78,0,'$v$',ha='left',va='center',fontsize=12)
ax.text(3.3,.28,'$P$',ha='center',va='bottom',fontsize=12)
ax.text(3.3,1.40,'$R_1$',ha='center',va='bottom',fontsize=12,color=blue)
ax.text(3.3,-1.40,'$R_2$',ha='center',va='top',fontsize=12,color=blue)
for j,(x,y) in enumerate(ports):
    sign=1 if y>0 else -1
    color=green if j%2==0 else orange
    # Degree-two ports in core carry attachments; terminals can lie in a tree.
    ax.plot([x,x],[y,y+sign*.55],lw=1.3,color='#7b8792',zorder=1)
    ax.scatter([x],[y],s=56,facecolor='white',edgecolor=dark,lw=1.5,zorder=4)
    marker='^' if j%2==0 else 's'
    ax.scatter([x],[y+sign*.55],s=67,c=color,marker=marker,zorder=5)
    ax.text(x + (.17 if j%2==0 else -.17),y+sign*.59,
            'source' if j%2==0 else 'sink',ha='left' if j%2==0 else 'right',va='center',color=color,fontsize=9.0)
ax.set(xlim=(-.55,7.15),ylim=(-2.1,2.1),aspect='equal')
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
