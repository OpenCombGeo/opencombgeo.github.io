from pathlib import Path
import datetime as dt, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from matplotlib import rcParams
P=Path(__file__).resolve().parent
rcParams.update({'font.size':10,'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','pdf.fonttype':42,'axes.linewidth':.8})
blue='#315f85'; teal='#087970'; red='#b34740'; ink='#233746'; soft='#e9f1f5'; gray='#7c8893'
fig, axs=plt.subplots(1,2,figsize=(8.0,2.77),dpi=180)
for ax in axs:
    ax.set_xlim(0,4);ax.set_ylim(0,2.90);ax.set_aspect('equal');ax.axis('off')
def node(ax,xy,label,fill='white',edge=ink,rad=.17):
    ax.add_patch(Circle(xy,rad,facecolor=fill,edgecolor=edge,linewidth=1.6,zorder=3))
    ax.text(*xy,label,ha='center',va='center',fontsize=11,color=ink,zorder=4)
def line(ax,p,q,color=gray,lw=1.8): ax.plot([p[0],q[0]],[p[1],q[1]],color=color,lw=lw,zorder=1)
ax=axs[0];ax.text(.05,2.79,'(a) Nonmatching critical graph',ha='left',va='top',weight='bold',color=ink,fontsize=11)
v=(1.87,2.0);w=(.78,1.34);j=(2.97,1.34)
line(ax,v,w,blue);line(ax,v,j,teal)
node(ax,v,'$v$',soft,blue);node(ax,w,'$w$');node(ax,j,'$j$')
ax.text(.91,1.84,'key',color=blue,ha='center',fontsize=9);ax.text(2.84,1.84,'second neighbor',color=teal,ha='center',fontsize=9)
ax.text(1.87,2.36,'first pivot',color=ink,ha='center',fontsize=9)
ax.text(2.0,.95,r'$s\longrightarrow s^v\quad$ or $\quad s\longrightarrow s^j$',ha='center',va='center',color=ink,fontsize=12)
ax.text(2.0,.63,r'Shrink just the flipped coordinate to $\tau$.',ha='center',va='center',color=red,fontsize=9.5)
ax.text(2.0,.22,r'One of $|x_v|,|x_j|$ is at most $1/2$.',ha='center',va='center',color=ink,fontsize=9.5)
ax=axs[1];ax.text(.05,2.79,'(b) Matching, missing vertex',ha='left',va='top',weight='bold',color=ink,fontsize=11)
for y,lab1,lab2 in [(2.0,'$h$','$u$'),(1.42,r'$h\prime$',r'$u\prime$')]:
    p=(.72,y);q=(1.65,y);line(ax,p,q);node(ax,p,lab1,soft,blue);node(ax,q,lab2,'white',gray)
node(ax,(.72,.84),'$i$',soft,blue)
ax.text(.72,2.34,r'$H$',ha='center',color=blue,weight='bold',fontsize=11)
ax.text(1.65,2.34,r'$U$',ha='center',color=gray,weight='bold',fontsize=11)
ax.text(2.82,1.92,r'$s^h$: shrink $h$',ha='center',color=red,fontsize=10)
ax.text(2.82,1.41,'exchange choice',ha='center',color=ink,fontsize=9)
ax.text(2.82,.92,r'$s^i$: shrink $i$ and $U$',ha='center',color=red,fontsize=10)
ax.text(2.82,.54,r'$\tau$ at $i$, $\tau^2$ on $U$',ha='center',color=ink,fontsize=9)
ax.text(2.02,.16,r'$\mathbf{1}_H\notin K$: at least one $H$-coordinate is deficient.',ha='center',color=ink,fontsize=9.1)
fig.subplots_adjust(left=.012,right=.985,top=.985,bottom=.02,wspace=.02)
meta={'Creator':'OpenCombGeo','CreationDate':dt.datetime(2026,12,28,tzinfo=dt.timezone.utc),'ModDate':dt.datetime(2026,12,28,tzinfo=dt.timezone.utc)}
fig.savefig(P/'figure-1.pdf',metadata=meta,facecolor='white');fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},facecolor='white')
