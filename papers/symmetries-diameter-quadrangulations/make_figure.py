"""Two combinatorial fillings of one marked face, not metric drawings."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','pdf.fonttype':42})
out=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(7.1,3.35))
fig.subplots_adjust(left=.01,bottom=.01,right=.99,top=.99,wspace=.02)
outer=dict(A=(-1,1),B=(1,1),C=(1,-1),D=(-1,-1))
teal='#007c79'; ink='#192d46'; amber='#bc531f'
for i,ax in enumerate(axes):
    ax.set_aspect('equal')
    ax.set(xlim=(-1.36,1.36),ylim=(-1.36,1.36))
    ax.axis('off')
    nodes=outer.copy()
    if not i:
        nodes.update({str(j+1):(t,t) for j,t in enumerate((.43,0,-.43))})
        extra=['A'+j for j in '123']+['C'+j for j in '123']
    else:
        nodes.update({k:(x*.43,y*.43) for k,(x,y) in zip('EFGH',outer.values())})
        extra=['AE','BF','CG','DH','EF','FG','GH','HE']
    for p,q in ['AB','BC','CD','DA']+extra:
        ax.plot(*zip(nodes[p],nodes[q]),lw=1.8,color=ink if p in outer and q in outer else teal)
    for k,(x,y) in nodes.items():
        color=ink if k in outer else amber
        ax.plot(x,y,'o',color=color,markersize=7,markeredgewidth=.8,markeredgecolor='white')
        if k in outer:
            dx,dy=.15*x,.15*y
        elif i:
            dx,dy=-.345*x,-.345*y
        else:
            dx,dy=.20,.0
        label=k if k.isalpha() else 'P_'+k
        ax.text(x+dx,y+dy,'$'+label+'$',ha='center',va='center',fontsize=13,color=color)
for typ in ('pdf','png'):
    fig.savefig(out/('figure-1.'+typ),dpi=225,metadata={'CreationDate':None,'ModDate':None} if typ=='pdf' else {})
