"""Draw the normalized local coloring from Lemma 3; no proof uses this image."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

out = Path(__file__).resolve().parent
f = (0,0,1,2,3,3,1,2)
q = (2,1,3,3,2,1,0,0)
palette = ['#dbe6f5','#d8eadc','#fde7ce','#f1daf1']
fig, axes = plt.subplots(1,2,figsize=(6.7,2.95),layout='constrained')
for z, ax in enumerate(axes):
    ax.set_aspect('equal'); ax.set_xlim(-.35,1.56); ax.set_ylim(-.35,1.28); ax.axis('off')
    ax.add_patch(Rectangle((0,0),1,1,facecolor='#f8fafc',edgecolor='#526778',lw=1.5))
    for y in range(2):
        for x in range(2):
            v=x+2*y+4*z
            ax.add_patch(Circle((x,y),.116,facecolor=palette[f[v]],edgecolor='#243746',lw=1.35,zorder=3))
            ax.text(x,y,str(f[v]),ha='center',va='center',fontsize=12,fontweight='semibold',zorder=4)
            offset=.18 if x else -.18;ha='left' if x else 'right'
            ax.text(x+offset,y+.13,f'$q={q[v]}$',ha=ha,va='bottom',fontsize=10,color='#344958')
            ax.text(x+offset,y-.1,str(v),ha=ha,va='center',fontsize=9,color='#677480')
    ax.set_title('Bottom face' if z==0 else 'Top face',fontsize=12,fontweight='semibold',pad=5)
    ax.annotate('',xy=(.45,-.22),xytext=(.12,-.22),arrowprops={'arrowstyle':'->','color':'#405262','lw':1.0})
    ax.text(.53,-.22,'x',fontsize=10,va='center')
    ax.annotate('',xy=(-.23,.56),xytext=(-.23,.24),arrowprops={'arrowstyle':'->','color':'#405262','lw':1.0})
    ax.text(-.23,.64,'y',fontsize=10,ha='center')
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180)
plt.close(fig)
