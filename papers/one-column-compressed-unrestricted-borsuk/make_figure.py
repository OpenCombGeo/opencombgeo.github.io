"""Schematic of the one-column compact deduction."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'dejavuserif','pdf.fonttype':42,'ps.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,3.8))
ax.set_xlim(0,10);ax.set_ylim(0,5.15);ax.axis('off')
edge='#355f64';fill='#e8f2ef';dark='#233a3e'
def box(x,y,w,h,title,detail,fc=fill):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.07,rounding_size=.09',facecolor=fc,edgecolor=edge,linewidth=1.02))
    ax.text(x+w/2,y+h*.69,title,ha='center',va='center',fontsize=11.2,color=dark)
    ax.text(x+w/2,y+h*.27,detail,ha='center',va='center',fontsize=10,color=dark)
def arrow(x,y1,y2):
    ax.add_patch(FancyArrowPatch((x,y1),(x,y2),arrowstyle='-|>',mutation_scale=12,color=edge,lw=1.1))
box(.6,3.91,8.8,.89,'Signed representation compression',r'$s\leq 4\sqrt{M}$; spread retained (external hypothesis)')
arrow(5,3.82,3.31)
box(.6,2.24,8.8,1.02,'Independent block covariance',r'$\|T_i\|_F^2\leq\|T\|_F^2/A$; matrix Chernoff')
arrow(5,2.15,1.49)
box(.6,.35,8.8,1.08,'Single-column compact deduction',r'$D\leq (4q^2-2q)^t$; no column factor',fc='#f1f3f4')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.035,metadata={'Creator':'OpenCombGeo figure','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.035,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
