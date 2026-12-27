from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
ink='#172c30'; highlight='#376d68'; muted='#809493'; pale='#dae6e4'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':ink,'pdf.fonttype':42})
fig,(a,b)=plt.subplots(1,2,figsize=(6.15,2.4),gridspec_kw={'width_ratios':[1.45,1.0]})
a.set(xlim=(-.5,5.2),ylim=(-.6,4.8),aspect='equal');a.axis('off')
for x in [0,1.6,3.8,4.4]:
    a.plot([x,x],[-.15,4.5],c=pale,lw=1,zorder=1)
for x,ys in [(0,range(5)),(1.6,range(5)),(3.8,range(5)),(4.4,[.5,1.5,2.5,3.5])]:
    a.scatter([x]*len(ys),ys,s=22,color=ink if x<4.4 else highlight,edgecolors='none',zorder=3)
for off in [0,.16,.32]:a.scatter([2.53+off],[2.0],s=4,color=muted)
a.set_title('Balanced groups, one split column',fontsize=9.6,pad=1)
b.set(xlim=(-.7,1.75),ylim=(-.65,4.55),aspect='equal');b.axis('off')
for x,ys in [(0,range(5)),(.9,[.5,1.5,2.5,3.5])]:
    b.plot([x,x],[-.1,4.15],c=pale,lw=1,zorder=1)
    b.scatter([x]*len(ys),ys,s=24,color=ink,edgecolors='none',zorder=3)
for yy in [.5,1.5,2.5,3.5]:
    b.plot([0,.9],[2,yy],c=highlight,lw=1.35,zorder=2)
b.scatter([0],[2],s=50,c=highlight,edgecolor='white',linewidth=.65,zorder=4)
b.annotate('',xy=(0,-.27),xytext=(.9,-.27),arrowprops={'arrowstyle':'<->','lw':.8,'color':muted,'shrinkA':0,'shrinkB':0})
b.text(.45,-.44,'$9/10$',ha='center',va='center',fontsize=8)
b.set_title('Four cross-rail neighbors',fontsize=9.6,pad=1)
fig.subplots_adjust(left=.01,right=.99,top=.89,bottom=.045,wspace=.02)
for ext in ('pdf','png'):
    fig.savefig(p/('figure-1.'+ext),dpi=185,bbox_inches='tight',pad_inches=.05,metadata={'Title':'Balanced columns and four short cross-rail pairs','Author':'Alexander Tolmachev'})
