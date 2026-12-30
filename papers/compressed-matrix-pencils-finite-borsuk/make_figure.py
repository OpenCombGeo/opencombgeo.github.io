"""Schematic of the two chart constructions and tensor gain."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'dejavuserif','pdf.fonttype':42,'ps.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,3.8))
ax.set_xlim(0,10);ax.set_ylim(0,5.15);ax.axis('off')
edge='#355f64';fill='#e8f2ef';dark='#233a3e';orange='#825633'
def box(x,y,w,h,title,detail,fc=fill):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.07,rounding_size=.09',facecolor=fc,edgecolor=edge,linewidth=1.02))
    ax.text(x+w/2,y+h*.69,title,ha='center',va='center',fontsize=11.2,color=dark)
    ax.text(x+w/2,y+h*.27,detail,ha='center',va='center',fontsize=10,color=dark)
def arrow(x1,y1,x2,y2):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=12,color=edge,lw=1.1))
box(.2,3.86,9.60,.95,'Redundant classes of blocks',r'Each class determines all $h$ pencil frequencies')
arrow(3.0,3.77,3.0,3.31);arrow(7.0,3.77,7.0,3.31)
box(.55,2.13,4.35,1.12,'Block covariance chart',r'$s$ pairs, residual rank $m=\ell-2s$')
box(5.10,2.13,4.35,1.12,'Projected chart at high rank',r'One pair, residual rank $m=\ell-2$')
arrow(2.8,2.03,2.8,1.50);arrow(7.2,2.03,7.2,1.50)
box(2.10,.35,5.8,1.12,'Common exact finite transfer',r'Tensor gain: $L\ell>4h$, $Lm>2h+2$',fc='#f1f3f4')
ax.text(5,1.83,'Exact projected relative-position identity',ha='center',va='center',fontsize=9.0,color=orange)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.035,metadata={'Creator':'OpenCombGeo figure','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.035,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
