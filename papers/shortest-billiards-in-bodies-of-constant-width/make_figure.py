"""Generate the ternary color masks and an exact width-one Reuleaux triangle."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib import rcParams
rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':9,'pdf.fonttype':42})
folder=Path(__file__).resolve().parent
fig,(a,b)=plt.subplots(1,2,figsize=(6.3,1.67),gridspec_kw={'width_ratios':[1.8,1]})
palette=['#35596a','#b98548','#bfd3d5']
for j in range(3):
 n=3**(j+1);y=2-j
 for k in range(n):
  a.add_patch(Rectangle((k/n,y),1/n,.48,facecolor=palette[k%3],edgecolor='white',linewidth=.45))
 a.text(-.025,y+.24,f'$j={j}$',va='center',ha='right')
a.text(0,-.17,'0',va='top',ha='center',fontsize=8);a.text(1,-.17,'1',va='top',ha='center',fontsize=8)
a.set(xlim=(-.13,1.04),ylim=(-.38,2.7));a.axis('off')
q=(0,math.sqrt(3)/2);left=(-.5,0);right=(.5,0)
xs=[];ys=[]
for c,lo,hi in [(q,240,300),(left,0,60),(right,120,180)]:
 for i in range(81):
  t=math.radians(lo+(hi-lo)*i/80); xs.append(c[0]+math.cos(t));ys.append(c[1]+math.sin(t))
b.fill(xs,ys,fc='#e9f1f0',ec='#35596a',lw=1.6)
n=(.25,math.sqrt(15)/4);p=(q[0]-n[0],q[1]-n[1]);perp=(-n[1],n[0])
for point in (q,p):
 b.plot([point[0]+s*perp[0] for s in (-.37,.37)],[point[1]+s*perp[1] for s in (-.37,.37)],'--',c='#777777',lw=.8)
b.plot([p[0],q[0]],[p[1],q[1]],c='#986528',lw=1.35)
b.scatter([p[0],q[0]],[p[1],q[1]],s=14,c='#193d47',zorder=3)
b.text(q[0]+.06,q[1]+.045,'$q$',ha='left',va='bottom')
b.text(p[0]-.06,p[1]-.018,'$q-n$',ha='right',va='top')
b.set(xlim=(-.88,.75),ylim=(-.3,1.14),aspect='equal');b.axis('off')
fig.subplots_adjust(left=.025,right=.99,top=.96,bottom=.07,wspace=.17)
for ext in ('pdf','png'):fig.savefig(folder/f'figure-1.{ext}',dpi=190,bbox_inches='tight',pad_inches=.045)
