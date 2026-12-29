"""Draw an illustrative forest and unary-chain selection (not a geometric certificate)."""
import os
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge
import numpy as np
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.linewidth':.8})
fig, (ax,bx)=plt.subplots(1,2,figsize=(8.6,3.8),gridspec_kw={'width_ratios':[1.0,1.27]})
# A rooted forest: arrows run from children to the later parent.
pos={'v0':(.9,2.1),'v1':(-.05,1.2),'v2':(1.7,1.2),'v3':(-.05,.35),'v4':(1.7,.35),'v5':(-.05,-.5),'v6':(1.14,-.5),'v7':(2.28,-.5),'v8':(-.05,-1.35),'v9':(3.15,-.5)}
kind={'v0':'branch','v1':'unary','v2':'unary','v3':'unary','v4':'branch','v5':'unary','v6':'leaf','v7':'leaf','v8':'leaf','v9':'leaf'}
col={'branch':'#b8b8b8','unary':'#d99b35','leaf':'#3e887c'}
for child,parent in [('v1','v0'),('v2','v0'),('v3','v1'),('v4','v2'),('v5','v3'),('v6','v4'),('v7','v4'),('v8','v5')]:
 ax.annotate('',xy=pos[parent],xytext=pos[child],arrowprops={'arrowstyle':'-|>','color':'#6d7177','shrinkA':9,'shrinkB':9,'lw':1.4})
for v,(x,y) in pos.items():ax.scatter(x,y,s=245,color=col[kind[v]],edgecolor='#252d32',linewidth=.75,zorder=3)
ax.plot([-.4,-.4],[-.65,1.35],color='#c37e14',lw=2)
ax.text(-.5,.35,'unary chain',color='#8a560e',ha='center',va='center',rotation=90,fontsize=9)
ax.text(1.28,-1.22,'leaves',fontsize=9,color='#2d7569')
ax.set_title('(a) Group forest',loc='left',fontweight='bold',pad=8)
ax.set_xlim(-.8,3.5);ax.set_ylim(-1.7,2.6);ax.set_aspect('equal');ax.axis('off')
# Polar selection is deliberately schematic: unequal radii, common angular sector.
angles=np.deg2rad([10,25,15,37,8,31,20,45,77,-25]);rr=np.array([.42,.75,1.08,1.43,1.76,2.13,2.48,2.86,1.6,1.22]);sel=np.arange(6)
R=3.0;bx.add_patch(Wedge((0,0),R,0,45,facecolor='#f6e5c4',edgecolor='#be8b31',alpha=.7,lw=1.1));
bx.plot([0,R],[0,0],color='#987125',lw=.8);bx.plot([0,R/np.sqrt(2)],[0,R/np.sqrt(2)],color='#987125',lw=.8)
for i in range(len(angles)):
 x,y=rr[i]*np.cos(angles[i]),rr[i]*np.sin(angles[i]);
 if i in sel:
  bx.scatter(x,y,s=60,color='#d99b35',edgecolors='#835c20',linewidth=.7,zorder=3);bx.text(x+(-.16 if i==5 else .06),y+.09,str(i+1),fontsize=8,color='#7e5313')
 else:bx.scatter(x,y,s=52,facecolors='none',edgecolors='#888d90',linewidth=1,zorder=2)
bx.scatter(0,0,s=35,color='#333');bx.text(-.16,-.19,'$o$',ha='right',va='top',fontsize=12)
bx.text(1.43,.05,'$\\pi/4$',color='#805520',fontsize=10)
bx.text(2.05,2.26,'retained sector',color='#805520',ha='center',fontsize=9)
bx.annotate('six-point block',xy=(1.68,1.1),xytext=(2.18,1.63),ha='left',va='bottom',fontsize=9,arrowprops={'arrowstyle':'-','color':'#835c20','lw':.8})
bx.text(1.50,-.55,'open circles: discarded',fontsize=9,color='#626a70')
bx.set_title('(b) Unary-chain selection',loc='left',fontweight='bold',pad=8)
bx.set_xlim(-.2,3.55);bx.set_ylim(-.72,2.82);bx.set_aspect('equal');bx.axis('off')
fig.subplots_adjust(left=.03,right=.99,top=.9,bottom=.04,wspace=.07)
fig.savefig(out/'figure-1.pdf',metadata={'Title':'Group forest and angular sector selection','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Title':'Group forest and angular sector selection'})
plt.close(fig)
