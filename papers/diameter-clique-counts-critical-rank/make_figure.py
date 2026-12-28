"""Reproducible schematic of the replacement class; not a computation of a geometric configuration."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch
from matplotlib.lines import Line2D
import numpy as np
from datetime import datetime, timezone
from pathlib import Path
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.linewidth':.8})
green='#267353'; light='#eaf4ef'; blue='#345e85'; orange='#ab6540'; gray='#68737e'
fig,ax=plt.subplots(figsize=(8,3.8))
ax.set_aspect('equal'); ax.set_xlim(-4.3,4.4); ax.set_ylim(-1.9,2.1); ax.axis('off')
# schematic K has two unaffected vertices, with i chosen for replacement
k={'a':(-2.2,-.7),'b':(-2.2,.35),'i':(-.65,1.07)}
l={'u':(1.0,.55),'v':(1.0,-.7)}
ax.add_patch(FancyBboxPatch((-3.05,-1.05),2.88,2.45,boxstyle='round,pad=.13,rounding_size=.17',facecolor=light,edgecolor='#a8c9b4',linewidth=1,zorder=0))
ax.add_patch(FancyBboxPatch((.57,-1.22),1.75,2.80,boxstyle='round,pad=.1,rounding_size=.17',facecolor='#f1f5fa',edgecolor='#c0cfde',linewidth=1,zorder=0))
def edge(p,q,color=green,dashed=False,width=1.5):
 ax.plot([p[0],q[0]],[p[1],q[1]],linestyle=(0,(3,3)) if dashed else '-',color=color,lw=width,zorder=2)
for a,b in [('a','b'),('a','i'),('b','i')]:edge(k[a],k[b])
for u in l.values():
 for a in ('a','b'):edge(u,k[a],blue)
 edge(u,k['i'],orange,True,1.4)
edge(l['u'],l['v'],orange,True,1.4)
def node(p,label,color,fc='white'):
 ax.add_patch(Circle(p,.18,edgecolor=color,facecolor=fc,lw=1.5,zorder=5))
 ax.text(p[0],p[1],label,ha='center',va='center',fontsize=11,color=color,zorder=6)
node(k['a'],r'$a$',green);node(k['b'],r'$b$',green);node(k['i'],r'$i$',orange)
node(l['u'],r'$u$',blue);node(l['v'],r'$v$',blue)
ax.text(-1.65,1.72,r'$K$',ha='center',va='center',color=green,fontsize=14,fontweight='bold')
ax.text(1.45,1.80,r'$L$',ha='center',va='center',color=blue,fontsize=14,fontweight='bold')
ax.text(-2.40,-1.40,r'$x_j=1$ for $j\in K\setminus\{i\}$',ha='center',va='center',fontsize=9.7)
ax.text(-.58,-1.03,r'$x_i=1/2$',ha='center',va='center',fontsize=9.7,color=orange)
ax.text(1.56,-1.53,r'$x_j=\frac{w_i}{2w_j(w_i+\ell-1)}$',ha='center',va='center',fontsize=10,color=blue)
# outside class explained separately to avoid implying edge status
ax.text(2.6,.64,'Outside both\nclasses',ha='left',va='center',fontsize=10,color=gray)
ax.text(2.6,.03,r'$x_j=0$',ha='left',va='center',fontsize=10,color=gray)
ax.text(2.6,-.52,'misses at least\none vertex of',ha='left',va='center',fontsize=9,color=gray)
ax.text(2.6,-1.04,r'$K\setminus\{i\}$',ha='left',va='center',fontsize=10,color=gray)
fig.legend(handles=[Line2D([0],[0],color=green,lw=1.6,label='required edge'),Line2D([0],[0],color=orange,lw=1.6,linestyle=(0,(3,3)),label='forced nonedge')],loc='lower center',bbox_to_anchor=(.5,.015),ncol=2,frameon=False,fontsize=9)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.15)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'OpenCombGeo schematic'})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo schematic'})
