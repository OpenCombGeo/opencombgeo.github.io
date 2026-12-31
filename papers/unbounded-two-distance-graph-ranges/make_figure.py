"""Produce a vector schematic of the scale-uniform mixed clause gadget."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

root=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(8.5,3.0))
ax.set_xlim(0,12); ax.set_ylim(0,4)
ax.axis('off')
black='#1b2635'; muted='#53697e'; pale='#eaf0f6'; red='#b44e4c'; blue='#35689c'
def box(x,y,w,h,top,sub='',ec=black,fc='white'):
    p=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.045,rounding_size=0.09',fc=fc,ec=ec,lw=1.35)
    ax.add_patch(p)
    ax.text(x+w/2,y+h*.63,top,ha='center',va='center',fontsize=11.2,color=black,fontweight='semibold')
    if sub:ax.text(x+w/2,y+h*.27,sub,ha='center',va='center',fontsize=9.0,color=muted)
def arrow(x1,y1,x2,y2,ec=muted):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=12,lw=1.2,color=ec))
box(.2,2.4,2.2,1.08,'Port $e$','given color')
box(2.85,2.4,2.45,1.08,'Local gate 1','$e$ inactive: state 1',fc=pale)
box(6.7,2.4,2.45,1.08,'Local gate 2','$f$ inactive: state 0',fc=pale)
box(9.6,2.4,2.2,1.08,'Port $f$','given color')
arrow(2.42,2.94,2.8,2.94);arrow(9.58,2.94,9.2,2.94)
box(3.12,.64,1.9,.92,'Auxiliary A','binary state')
box(6.98,.64,1.9,.92,'Auxiliary B','binary state')
arrow(4.075,2.35,4.075,1.6);arrow(7.925,2.35,7.925,1.6)
# Transport chain: colored steps are a schematic, not a geometric drawing.
xs=[5.04,5.29,5.58,5.87,6.16,6.45,6.74,6.96]
for j in range(len(xs)-1):
    ax.plot(xs[j:j+2],[1.10,1.10],color=red if j<3 else blue,lw=2.2,solid_capstyle='round')
for j,x in enumerate(xs[1:-1]): ax.plot(x,1.10,'o',mfc='white',mec=red if j<2 else blue,ms=4.2,mew=1.0)
ax.text(6,1.81,'State transport chain',ha='center',va='center',fontsize=10,color=black,fontweight='semibold')
ax.text(5.47,.76,'red steps',ha='center',va='center',fontsize=8,color=red)
ax.text(6.48,.76,'blue steps',ha='center',va='center',fontsize=8,color=blue)
ax.text(6,.25,'The auxiliary states are equal; both ports cannot be inactive.',ha='center',va='center',fontsize=11,color=black)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(root/'figure-1.pdf',metadata={'Title':'Boolean clause and transport','Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Title':'Boolean clause and transport'})
plt.close(fig)
