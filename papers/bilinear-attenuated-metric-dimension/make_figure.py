"""Deterministic illustrative binary domain diagram; no numerical proof certificate."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':11,'mathtext.fontset':'dejavuserif','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,3.3))
ax.set_aspect('equal')
blue,green,gray='#285b90','#278064','#aab4bf'
origin=(0,0)
for a,b in [((0,0),(1,0)),((0,0),(0,1)),((1,0),(1,1)),((0,1),(1,1))]:
    ax.plot([a[0],b[0]],[a[1],b[1]],color=gray,lw=1.1,zorder=1)
for end,col in [((1,0),blue),((0,1),blue),((1,1),green)]:
    ax.add_patch(FancyArrowPatch(origin,end,arrowstyle='-|>',mutation_scale=12,color=col,lw=1.7,shrinkA=5,shrinkB=8,zorder=2))
for x,y,c in [(0,0,'#262626'),(1,0,blue),(0,1,blue),(1,1,green)]:
    ax.scatter([x],[y],s=31,c=[c],zorder=3)
ax.text(-.07,-.09,r'$0$',ha='right',va='top')
ax.text(1.05,-.05,r'$u$',ha='left',va='top',color=blue)
ax.text(-.05,1.05,r'$v$',ha='right',va='bottom',color=blue)
ax.text(1.05,1.06,r'$u+v$',ha='left',va='bottom',color=green)
ax.text(1.66,.92,r'$A(u)=x$',color=blue)
ax.text(1.66,.59,r'$A(v)=y$',color=blue)
ax.text(1.66,.26,r'$A(u+v)=x+y$',color=green)
ax.text(1.66,.05,'The third value is determined.',fontsize=9,color='#353535')
ax.set_xlim(-.35,3.2); ax.set_ylim(-.3,1.35); ax.axis('off')
fig.subplots_adjust(left=.03,right=.97,bottom=.07,top=.93)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
