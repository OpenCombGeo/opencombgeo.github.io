from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
p=Path(__file__).resolve().parent
ink='#172c30'; green='#316f67'; gray='#7c918e'; pale='#dae6e4'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':ink,'pdf.fonttype':42})
fig,(a,b)=plt.subplots(1,2,figsize=(6.55,2.2),gridspec_kw={'width_ratios':[1.1,1.]})
a.set(xlim=(-.6,6.65),ylim=(-.37,2.64),aspect='equal');a.axis('off')
for x in [0,2,4,6]:
    a.plot([x,x],[-.12,2.13],c=pale,lw=1.2,zorder=1)
    a.scatter([x]*3,[0,1,2],s=24,c=ink,zorder=2)
a.annotate('',xy=(4,2.36),xytext=(2,2.36),arrowprops={'arrowstyle':'<->','lw':1.0,'color':green,'shrinkA':0,'shrinkB':0})
a.text(3,2.43,r'$L$',ha='center',va='bottom',fontsize=8.5,color=green)
a.set_title('The progression product',fontsize=9.6,pad=8)
b.set(xlim=(-3,3),ylim=(-.45,3.8),aspect='equal');b.axis('off')
b.plot([-2.92,2.92],[0,0],c=gray,lw=1)
xs=[-2.4,-1.4,-.54,.48,1.4,2.33]
b.scatter(xs,[0]*len(xs),s=22,color=ink,zorder=4)
cc=(0,1.42);rad=(cc[1]**2+1.4**2)**.5
b.add_patch(Circle(cc,rad,fill=False,lw=1,ls=(0,(3,3)),edgecolor=gray,zorder=0))
for x in [-1.4,1.4]:
    b.plot([x,cc[0]],[0,cc[1]],c=green,lw=1.15,zorder=2)
b.scatter([-1.4,1.4],[0,0],color=green,s=31,zorder=5);b.scatter(*cc,color=ink,s=33,zorder=5)
b.text(.11,1.49,'$C$',fontsize=9,va='bottom',ha='left')
b.text(2.83,-.12,'$E$',fontsize=9,va='top',ha='right')
b.set_title('One center outside the line',fontsize=9.6,pad=2)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.07,wspace=.16)
for ext in ('pdf','png'):
    fig.savefig(p/('figure-1.'+ext),dpi=185,bbox_inches='tight',pad_inches=.05,metadata={'Title':'Progression products and a circle intersecting a line','Author':'Alexander Tolmachev'})
