"""Draw the directed coordinate-weight structure used in the proof."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,2.4),layout='constrained')
ax.set_xlim(0,7);ax.set_ylim(0,2.4);ax.axis('off');ax.set_aspect('equal')
teal='#004646'; muted='#9e5a36';grey='#d8e6e3'
def box(x,y,w,h,title):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.07,rounding_size=0.13',fc='#f3f8f6',ec=grey,lw=1.2))
    ax.text(x+w/2,y+h-.14,title,color=teal,weight='bold',ha='center',va='top')
def arrow(xy1,xy2,weight,rad=0):
    color=teal if weight==1 else muted
    ax.add_patch(FancyArrowPatch(xy1,xy2,connectionstyle=f'arc3,rad={rad}',arrowstyle='-|>',mutation_scale=12,lw=1.7,color=color,shrinkA=12 if xy1 in pts.values() else 5,shrinkB=12 if xy2 in pts.values() else 5,linestyle='solid' if weight==1 else '--'))
box(.2,.25,2.25,1.9,'A')
box(4.5,.25,2.25,1.9,'B')
pts={'a':(.8,1.13),'b':(1.86,1.13),'u':(5.62,1.68),'v':(6.32,.68),'w':(4.92,.68)}
arrow(pts['a'],pts['b'],1,rad=.24);arrow(pts['b'],pts['a'],2,rad=.24)
ax.text(1.33,.79,'1',color=teal,ha='center');ax.text(1.33,1.43,'2',color=muted,ha='center')
for u,v in [('u','v'),('v','w'),('w','u')]:arrow(pts[u],pts[v],1)
for k,(x,y) in pts.items():
    ax.scatter([x],[y],s=420,c='white',edgecolors=teal,zorder=3,linewidth=1.15)
    ax.text(x,y,k,ha='center',va='center',color=teal,zorder=4,weight='bold')
arrow((2.61,1.45),(4.34,1.45),1)
arrow((4.34,.83),(2.61,.83),2)
ax.text(3.47,1.66,'all pairs: 1',color=teal,ha='center',fontsize=10.4)
ax.text(3.47,.56,'all pairs: 2',color=muted,ha='center',fontsize=10.4)
ax.text(5.62,.35,'reverse weight 2',ha='center',va='center',color=muted,fontsize=9.0)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180)
plt.close(fig)
