"""Schematic of the contradictory approximate signs under two reorderings."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6,2.1),layout='constrained')
ink,teal,red='#253942','#17675b','#a84d42'
ax.text(.58,1.52,r'$f_k f_g f_h(u)$',fontsize=15,ha='center',color=ink)
ax.text(2.62,1.52,r'$- f_g f_k f_h(u)$',fontsize=15,ha='center',color=ink)
ax.text(4.72,1.52,r'$f_g f_h f_k(u)$',fontsize=15,ha='center',color=ink)
ax.text(.58,.50,r'$f_k f_{gh}(u)$',fontsize=15,ha='center',color=ink)
ax.text(4.72,.50,r'$f_{gh} f_k(u)$',fontsize=15,ha='center',color=ink)
def arrow(xy1,xy2,c=teal,style='-|>'):
    ax.add_patch(FancyArrowPatch(xy1,xy2,arrowstyle=style,mutation_scale=12,lw=1.5,color=c))
arrow((1.28,1.57),(1.85,1.57)); arrow((3.41,1.57),(3.96,1.57))
ax.text(1.57,1.75,'swap 1',ha='center',fontsize=10,color=teal)
ax.text(3.69,1.75,'swap 2',ha='center',fontsize=10,color=teal)
arrow((.58,1.34),(.58,.76));arrow((4.72,1.34),(4.72,.76))
ax.text(.75,1.01,'compose',va='center',fontsize=9,color=teal)
ax.text(4.55,1.01,'compose',ha='right',va='center',fontsize=9,color=teal)
arrow((1.38,.55),(3.92,.55),teal,'<->')
ax.text(2.65,.70,r'difference $\leq 510t$',ha='center',fontsize=11,color=teal)
ax.text(2.65,.16,r'but sum $\leq 330t$',ha='center',fontsize=11,color=red)
ax.set(xlim=(-.28,5.62),ylim=(.02,1.96));ax.axis('off')
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=190,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
