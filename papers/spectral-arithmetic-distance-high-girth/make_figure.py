"""Reproduce the schematic (not a numerical witness)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
import numpy as np
from datetime import datetime, timezone
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'mathtext.fontset':'dejavusans','pdf.fonttype':42})
fig,axs=plt.subplots(1,3,figsize=(10.2,2.7),gridspec_kw={'wspace':.23})
blue='#25758a'; light='#d1e8ed'; red='#bf5a55'; gray='#72848a'; dark='#203a43'
N=6
pts=[(i,j) for i in range(N) for j in range(N)]
for ax in axs:
    ax.set_aspect('equal'); ax.set_xlim(-.77,5.77); ax.set_ylim(-.86,5.72); ax.axis('off')
    ax.add_patch(Rectangle((-.38,-.38),5.76,5.76,facecolor='white',edgecolor='#84999e',lw=.8))
def lines(ax, edges, color=blue, lw=1.2, alpha=1, **kw):
    for (x,y),(u,v) in edges: ax.plot([x,u],[y,v],color=color,lw=lw,alpha=alpha,zorder=2,**kw)
def draw_pts(ax,P,color=dark,sz=13):
    ax.scatter(*zip(*P),s=sz,color=color,zorder=3,linewidths=0)
# Left: drawn representative support sample; two wrap stubs hint periodic graph.
mid=[((1,1),(3,2)),((3,2),(4,4)),((4,4),(2,3)),((2,3),(1,1)),
     ((1,4),(2,2)),((2,2),(4,1)),((4,1),(3,4)),((1,2),(3,3)),
     ((3,3),(4,2)),((4,2),(1,2)),((0,2),(2,2)),((2,3),(5,3)),((2,0),(1,1))]
edges=[((i,j),(i+1,j+1)) for i in range(N-1) for j in range(N-1)]
edges+= [((i,j),(i+2,j)) for i in range(N-2) for j in range(N)]
lines(axs[0],edges+mid,lw=.7,alpha=.29)
draw_pts(axs[0],pts)
for y in [1,3]:
    for x,u in [(0,-.55),(5,5.55)]: lines(axs[0],[((x,y),(u,y))],color=gray,lw=1,linestyle='--')
axs[0].text(2.5,5.58,'1. Weighted torus',ha='center',color=dark,weight='bold')
axs[0].text(2.5,-.70,r'$W_{xy}\leq\eta$,  $W\mathbf{1}=\mathbf{1}$',ha='center',color=dark)
# Middle: schematic sampled edges including triangle and wrapped stubs; pale red boundary shading.
for x,y,w,h in [(-.38,-.38,1.08,5.76),(4.30,-.38,1.08,5.76),(.70,-.38,3.60,1.08),(.70,4.30,3.60,1.08)]:
    axs[1].add_patch(Rectangle((x,y),w,h,facecolor='#f4dddb',edgecolor='none',zorder=1))

lines(axs[1],mid,alpha=.85)
lines(axs[1],mid[7:10],color=red,lw=1.6)
draw_pts(axs[1],pts)
axs[1].text(2.5,5.58,'2. Sample edges',ha='center',color=dark,weight='bold')
axs[1].text(2.5,-.70,r'$p_{xy}=\lambda W_{xy}$',ha='center',color=dark)
# Right: retained finite graph after deleting boundary and one short-cycle/degree vertex.
IP=[(x,y) for x,y in pts if 1<=x<=4 and 1<=y<=4 and (x,y) not in [(3,3),(3,2)]]
IE=[e for e in mid if e[0] in IP and e[1] in IP]
axs[2].add_patch(Rectangle((.70,.70),3.60,3.60,facecolor=light,edgecolor=blue,lw=.8,alpha=.25,zorder=1))
lines(axs[2],IE,lw=1.55)
draw_pts(axs[2],IP,color=dark,sz=23)
axs[2].scatter([3,3],[3,2],marker='x',s=25,color=red,lw=1.4,zorder=4)
axs[2].text(2.5,5.58,'3. Delete exceptional vertices',ha='center',color=dark,weight='bold')
axs[2].text(2.5,-.70,r'$\operatorname{girth}\geq g$,  $\Delta\leq(2+o(1))Q\log Q$',ha='center',color=dark,fontsize=8)
fig.text(.349,.53,'›',color=gray,fontsize=22,ha='center',va='center')
fig.text(.657,.53,'›',color=gray,fontsize=22,ha='center',va='center')
fig.subplots_adjust(left=.025,right=.983,bottom=.07,top=.95)
meta={'Title':'Weighted lattice extraction schematic','Author':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(out/'figure-1.pdf',metadata=meta,bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Title':'Weighted lattice extraction schematic'},bbox_inches='tight',pad_inches=.05)
