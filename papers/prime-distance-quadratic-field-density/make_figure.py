"""Recreate the explanatory anchor and thinning schematic (not a realization)."""
import os
os.environ.setdefault('SOURCE_DATE_EPOCH','1798416000')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parent
blue='#286487'; orange='#b86432'; green='#367d5e'; dark='#252b35'; grey='#8a939e'
fig,(ax,bx)=plt.subplots(1,2,figsize=(8,3.8))
A=np.array([0.,2.05]); B=np.array([-1.25,0.]); C=np.array([1.25,0.]); X=np.array([.78,1.52])
for u,v in [(A,B),(B,C),(C,A)]: ax.plot(*np.array([u,v]).T, color=green,lw=2.2)
for v in [B,C]: ax.plot(*np.array([X,v]).T,color=orange,lw=1.6,ls='--')
for u,label,dx,dy,col in [(A,'$a$',0,.19,green),(B,'$b$',-.12,-.16,green),(C,'$c$',.12,-.16,green),(X,'$x$',.15,.05,orange)]:
 ax.scatter(*u,s=38,color=col,zorder=3);ax.text(u[0]+dx,u[1]+dy,label,ha='center',va='center',fontsize=13,color=dark)
ax.text(0,-.52,'Anchor edges have lengths different from $\\ell$',ha='center',fontsize=9.6,color=dark)
ax.text(0,-.85,'Valuations: $(a_\\ell,-a_\\ell)$',ha='center',fontsize=11.2,color=green)
ax.text(1.02,1.86,'one further\nvertex',ha='left',va='top',fontsize=9,color=orange)
ax.set(xlim=(-1.8,1.8),ylim=(-1.05,2.38),aspect='equal');ax.axis('off');ax.set_title('(a) Anchor control at a split prime',fontsize=12,color=dark,pad=3)
At=np.array([0.,2.04]); Bt=np.array([-1.4,.15]); Et=np.array([1.4,.15]);
for u,v,col,ls in [(At,Bt,blue,'-'),(At,Et,blue,'-'),(Bt,Et,grey,'--')]:bx.plot(*np.array([u,v]).T,color=col,lw=1.8,ls=ls,zorder=1)
for u,lab in [(At,'$A$'),(Bt,'$B$'),(Et,'$E$')]:
 bx.add_patch(Ellipse(u,.60,.37,facecolor='#e8f2f7',edgecolor=blue,lw=1.3,zorder=2));bx.text(*u,lab,ha='center',va='center',color=dark,fontsize=12,zorder=3)
bx.text(-.92,1.20,'$c_B$',color=blue,fontsize=12,ha='center');bx.text(.92,1.20,'$c_E$',color=blue,fontsize=12,ha='center')
bx.text(0,-.22,'Fixed anchors $b_1,b_2\\in B$, $c\\in E$',color=dark,ha='center',fontsize=10)
bx.text(0,-.65,'$u_i v_i=c-b_i$,  $i=1,2$',ha='center',fontsize=12,color=green)
bx.text(0,-.93,'Common bounded-rank $S^\\prime$-unit group',ha='center',fontsize=9.6,color=dark)
bx.set(xlim=(-1.86,1.86),ylim=(-1.08,2.38),aspect='equal');bx.axis('off');bx.set_title('(b) Two primitive pairs after thinning',fontsize=12,color=dark,pad=3)
fig.subplots_adjust(left=.01,right=.99,top=.93,bottom=.02,wspace=.04)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','Title':'Anchor control and primitive-pair thinning'})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
