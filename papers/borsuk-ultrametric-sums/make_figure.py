import os
os.environ['SOURCE_DATE_EPOCH']='1798416000'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from itertools import product,combinations
from pathlib import Path
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'dejavuserif'})
fig,axes=plt.subplots(1,2,figsize=(7.8,2.85),layout='constrained')
V=list(product((0,1),repeat=3))
P=np.array([[1.0, .56,0],[0,.40,1.0]])
def xy(v):return P@np.array(v)
def line(ax,a,b,**kw):
 x,y=xy(a);X,Y=xy(b);ax.plot([x,X],[y,Y],**kw)
def base(ax):
 for a,b in combinations(V,2):
  if sum(i!=j for i,j in zip(a,b))==1:
   line(ax,a,b,color='#aeb8bf',lw=1,linestyle='--',zorder=1)
 for v in V:
  x,y=xy(v);ax.scatter(x,y,s=17,c='#aeb8bf',zorder=2)
 ax.set(aspect='equal',xlim=(-.28,1.99),ylim=(-.31,1.65))
 ax.axis('off')
def mark(ax,v,c,lab=None,off=(0,-.16)):
 x,y=xy(v);ax.scatter(x,y,c=c,s=62,zorder=4,edgecolor='white',linewidth=.65)
 ax.text(x+off[0],y+off[1],lab or ''.join(str(v) for v in v),color=c,ha='center',va='center',zorder=5)
a=axes[0];base(a)
colors=['#236551','#ae483b','#375684']
for i,v in enumerate(((1,0,0),(0,1,0),(0,0,1))):
 line(a,(0,0,0),v,color=colors[i],lw=2.2,zorder=3)
 mark(a,v,colors[i],off=(.08,-.16) if i==0 else (.12,.15) if i==1 else (-.17,.03))
mark(a,(0,0,0),'#333333','center',off=(0,-.17))
a.set_title('Star of top labels',fontsize=11)
a=axes[1];base(a)
for v,off in [((0,0,0),(-.04,-.16)),((1,1,0),(.07,-.15)),((1,0,1),(.1,.14)),((0,1,1),(.05,.16))]:
 mark(a,v,'#ae483b',off=off)
a.set_title('Four-word parity family',fontsize=11)
p=Path(__file__).parent
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
