"""Reproduce the exact illustrative subtree layout (no mathematical computation required)."""
import datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(8.0,2.85),gridspec_kw={'width_ratios':[1,1.42]})
fig.subplots_adjust(left=.025,right=.97,bottom=.15,top=.9,wspace=.25)
color='#237c8a'; muted='#b14f31'; gray='#617078'
pts={'r_0':(1.45,3.0),'r_1':(.6,2.),'c':(2.4,2.),'a':(.1,1.),'b':(1.1,1.),'d':(2.4,1.),'e':(2.4,0.)}
for child,parent in [('a','r_1'),('b','r_1'),('c','r_0'),('d','c'),('e','d'),('r_1','r_0')]:
    mutual=child=='r_1'
    ax.add_patch(FancyArrowPatch(pts[child],pts[parent],arrowstyle='<->' if mutual else '-|>',
                mutation_scale=11,shrinkA=10,shrinkB=10,color=muted if mutual else gray,linewidth=1.4))
for v,(x,y) in pts.items():
    col=muted if v in ['r_0','r_1'] else color
    ax.scatter([x],[y],s=225,facecolor='white',edgecolor=col,linewidth=1.5,zorder=3)
    ax.text(x,y,'$'+v+'$',ha='center',va='center',fontsize=10,color='#16262b',zorder=4)
ax.set_xlim(-.35,2.88);ax.set_ylim(-.35,3.35); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('(a) Edge-rooted in-tree',fontsize=10,pad=3)
# Starts and widths obtained from the manuscript recurrence.
rows={1:[('r_1',0,7),('c',29,3)],2:[('a',0,1),('b',5,1),('d',29,2)],3:[('e',29,1)]}
for depth,items in rows.items():
    y=4-depth
    bx.text(-2.2,y,f'{depth}',ha='right',va='center',fontsize=10)
    for name,start,width in items:
        bx.plot([start,start+width],[y,y],color=muted if name=='r_1' else color,linewidth=4,solid_capstyle='butt')
        bx.plot([start,start],[y-.105,y+.105],color='#25363a',linewidth=.9)
        bx.plot([start+width,start+width],[y-.105,y+.105],color='#25363a',linewidth=.9)
        bx.text(start+width/2,y+.2,'$'+name+'$',ha='center',va='bottom',fontsize=10)
        # narrow intervals label the start and end together above the row below
        bx.text(start+width/2,y-.19,'['+str(start)+','+str(start+width)+']',ha='center',va='top',fontsize=8)
bx.text(-2.2,3.54,'Depth',ha='right',va='center',fontsize=8,color=gray)
bx.annotate('',xy=(29,3.0),xytext=(7,3.0),arrowprops={'arrowstyle':'<->','color':gray,'lw':.9,'linestyle':'dashed'})
bx.text(18,3.16,'reserved gap',ha='center',fontsize=8,color=gray)
bx.set_xlim(-7,35);bx.set_ylim(.55,3.65);bx.set_xticks([0,5,7,29,32]);bx.set_yticks([])
for spine in ['top','right','left']: bx.spines[spine].set_visible(False)
bx.spines['bottom'].set_color('#a0a9ac')
# avoid crowded labels in the tick row by labeling interval endpoints directly
bx.set_xticks([0,10,20,30]);bx.tick_params(axis='x',labelsize=9,length=3,color='#a0a9ac')
bx.set_xlabel('Planned coordinate',fontsize=9,labelpad=2)
bx.set_title('(b) Subtree intervals',fontsize=10,pad=3)
utc=datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)
fig.savefig('figure-1.pdf',metadata={'CreationDate':utc,'ModDate':utc,'Title':'Subtree interval allocation'})
fig.savefig('figure-1.png',dpi=180,metadata={'Title':'Subtree interval allocation'})
plt.close(fig)
