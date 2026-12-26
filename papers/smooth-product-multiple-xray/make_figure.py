"""Illustrate the two blocks of the four-line construction (d=e=2, q=1)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
t=np.array([-1.5,-.4,.4,1.5])
a=np.column_stack([np.ones(4),t])
a/=np.linalg.norm(a,axis=1)[:,None]
b=a*((-1.)**np.arange(1,5))[:,None]
colors=['#315f76','#a5672f','#4b8274','#775682']
fig,axes=plt.subplots(1,2,figsize=(6.1,2.7))
for ax,vecs,title in zip(axes,[a,b],['First factor','Second factor']):
    ax.add_patch(Circle((0,0),1,fill=False,edgecolor='#aebdc3',linewidth=1.1))
    ax.axhline(0,color='#d2dcdf',lw=.8,zorder=0)
    ax.axvline(0,color='#d2dcdf',lw=.8,zorder=0)
    for i,((x,y),c) in enumerate(zip(vecs,colors),1):
        ax.annotate('',xy=(x,y),xytext=(0.,0.),
                    arrowprops=dict(arrowstyle='-|>',lw=2,color=c,
                                    shrinkA=0,shrinkB=0,mutation_scale=12))
        ax.text(1.16*x,1.16*y,str(i),fontsize=12,fontweight='bold',
                ha='center',va='center',color=c)
    ax.set(title=title,xlim=(-1.36,1.36),ylim=(-1.31,1.31),aspect='equal')
    ax.axis('off')
fig.tight_layout(pad=.5)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},
            bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
