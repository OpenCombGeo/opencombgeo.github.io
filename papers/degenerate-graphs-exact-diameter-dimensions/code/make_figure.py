"""Reproducible schematic only; no numerical proof certificate."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime, timezone
from matplotlib.lines import Line2D
ROOT=Path(__file__).resolve().parents[1]
blue='#346f9e'; orange='#d28a3a'; dark='#263843'; green='#53816b'
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig,(ax,bx)=plt.subplots(1,2,figsize=(10,3.8),gridspec_kw={'width_ratios':[1,1.3]})
t=np.linspace(1.7,6.3,600)
def base(s):return (s-3)**2*(s-5)**2
ax.plot(t,base(t),color=blue,lw=2)
other=np.array([2,4,6]); ax.scatter(other,base(other),s=33,color=green,zorder=4,label='other labels')
ax.scatter([3,5],[0,0],s=45,color=orange,zorder=5,label='selected labels')
ax.set(xlabel=r'label $t$',ylabel=r'$b_i(t)$',xlim=(1.7,6.3),ylim=(-.45,14.5),title='Positive interpolation term')
ax.axhline(0,color=dark,lw=.6)
ax.set_xticks(range(2,7));ax.set_yticks([0,5,10]);ax.legend(loc='upper center',frameon=False,bbox_to_anchor=(.53,.99),fontsize=8)
# abstract order graph, a=b=2; shown testers are a proper subset.
nodes={'h1':(0,2.4),'h2':(0,.7),'x1':(1.7,3),'x2':(1.7,2.1),'x3':(1.7,1.2),'x4':(1.7,.3),'z1':(1.7,-.55),'z2':(1.7,-1.35),'c1':(3.35,2.9),'c12':(3.35,1.6),'c34':(3.35,.25)}
edges=[(h,x) for h in ('h1','h2') for x in ('x1','x2','x3','x4')]+[('h1','z2'),('h2','z1'),('x1','c1'),('x1','c12'),('x2','c12'),('x3','c34'),('x4','c34')]
for u,v in edges:
 x,y=nodes[u];z,w=nodes[v];bx.plot([x,z],[y,w],color='#9aa9ae',lw=.8,zorder=1)
labels={'h1':r'$h_1$','h2':r'$h_2$','x1':r'$x_1$','x2':r'$x_2$','x3':r'$x_3$','x4':r'$x_4$','z1':r'$z_1$','z2':r'$z_2$','c1':r'$c_{\{1\}}$','c12':r'$c_{\{1,2\}}$','c34':r'$c_{\{3,4\}}$'}
for n,(x,y) in nodes.items():
 bx.scatter([x],[y],s=95,color=orange if n.startswith('z') else blue if n.startswith('x') else green,zorder=4,edgecolor='white',linewidth=.6)
 dx=-.15 if n.startswith('h') else .15
 bx.text(x+dx,y,labels[n],ha='right' if dx<0 else 'left',va='center',color=dark,fontsize=9,zorder=6)
for x,header in [(0,'Hubs'),(1.7,'Main / witnesses'),(3.35,'Testers')]:bx.text(x,3.44,header,ha='center',color=dark,fontsize=10,weight='medium')
bx.annotate('',xy=(3.8,-1.92),xytext=(-.15,-1.92),arrowprops={'arrowstyle':'->','color':dark,'lw':1.1})
bx.text(1.85,-2.14,'vertex order',ha='center',fontsize=9,color=dark)
bx.set(xlim=(-.5,4.25),ylim=(-2.33,3.72),title='Two-budget lower obstruction');bx.axis('off')
fig.subplots_adjust(left=.085,right=.97,bottom=.15,top=.88,wspace=.25)
meta={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(ROOT/'figures/ordered-interpolation.pdf',metadata=meta)
fig.savefig(ROOT/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo figure generator'})
