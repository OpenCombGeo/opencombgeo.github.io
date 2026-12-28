"""Reproduce the combinatorial schematic, not a purported unit-distance realization."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
P=Path(__file__).parent
blue='#19599c'; orange='#d36230'; gray='#737b84'
fig,axs=plt.subplots(1,2,figsize=(7.4,2.85),constrained_layout=True)
def segment(ax,a,b,color=gray,lw=1.6,ls='-'):
 ax.plot([a[0],b[0]],[a[1],b[1]],color=color,lw=lw,ls=ls,zorder=3)
def dots(ax,points,color,sz=26):
 a=np.array(points);ax.scatter(a[:,0],a[:,1],s=sz,color=color,zorder=5,edgecolor='white',linewidth=.45)
def setup(ax,title,xlim,ylim):
 ax.set_aspect('equal');ax.set_xlim(*xlim);ax.set_ylim(*ylim);ax.axis('off');ax.set_title(title,fontsize=11,pad=3)
ax=axs[0]
L=[(-.3,1.9),(1.0,2.7),(1.45,1.8),(.65,.65),(-.45,.75)]
K=[(2.55,1.35),(3.45,2.25),(4.25,1.7),(4.15,.55),(3.15,.3)]
ax.add_patch(Polygon(L,closed=True,facecolor='#e4effa',edgecolor='none',zorder=1))
ax.add_patch(Polygon(K,closed=True,facecolor='#fcebdc',edgecolor='none',zorder=1))
for group,col in [(L,blue),(K,orange)]:
 for a,b in zip(group,group[1:]+group[:1]):segment(ax,a,b,col)
 dots(ax,group,col)
segment(ax,L[2],K[0],gray)
dots(ax,[(.47,1.7),(.77,1.15),(3.48,1.28)],gray,21)
dots(ax,[(2.15,2.8),(-.85,2.75),(2.0,.12),(4.6,2.55),(-.85,.08)],'#b6bcc3',20)
ax.text(.3,2.97,r'$V_i$',color=blue,fontsize=12,ha='center')
ax.text(3.55,2.53,r'$V_j$',color=orange,fontsize=12,ha='center')
ax.text(.53,.13,'filled interiors',fontsize=8.5,color='#5a626b',ha='center')
ax.text(3.25,2.96,'outside points',fontsize=8.5,color=gray,ha='center')
setup(ax,'(a) Fill bounded faces',(-1.05,4.85),(-.2,3.35))
ax=axs[1]
u=(0.15,.65); a=(1.15,.35); b=(2.18,.37);v=(3.17,.77); x=(1.7,2.5)
path=[u,a,b,v]
ax.add_patch(Polygon([u,a,b,v,x],closed=True,facecolor='#edf0f2',edgecolor='none',zorder=1))
segment(ax,u,a,blue);segment(ax,a,b,'#252a31',2.2);segment(ax,b,v,orange)
segment(ax,u,x,gray,1.8,'--');segment(ax,x,v,gray,1.8,'--')
dots(ax,[u,a],blue);dots(ax,[b,v],orange);dots(ax,[x],gray)
ax.text(u[0]-.05,u[1]+.17,r'$u$',fontsize=11)
ax.text(v[0]+.02,v[1]+.16,r'$v$',fontsize=11)
ax.text(x[0],x[1]+.15,r'$x\in R$',fontsize=11,ha='center')
ax.text(1.7,1.15,r'$F$',fontsize=14,ha='center',color='#505860')
ax.annotate('charged side',xy=(1.67,.36),xytext=(1.69,-.2),fontsize=8.5,ha='center',arrowprops=dict(arrowstyle='->',lw=.8,color='#333333'))
setup(ax,'(b) Exceptional face',(-.15,3.52),(-.38,3.0))
meta={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(P/'figure-1.pdf',metadata=meta,bbox_inches='tight',pad_inches=.05)
fig.savefig(P/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'OpenCombGeo'})
