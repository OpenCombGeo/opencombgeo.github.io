"""Draw a schematic of the two-limit proof; not a numerical experiment."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
root = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':11,'mathtext.fontset':'dejavuserif','pdf.fonttype':42,'ps.fonttype':42})
fig, ax = plt.subplots(figsize=(7.1, 3.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis('off')
edge='#325d65'; text='#233a3e'; fill='#e9f3f1'; accent='#8f562c'
def box(x,y,w,h,title,detail,fc=fill):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.09,rounding_size=.09',facecolor=fc,edgecolor=edge,linewidth=1.05))
    ax.text(x+w/2,y+h*.67,title,ha='center',va='center',fontsize=11.2,color=text)
    ax.text(x+w/2,y+h*.28,detail,ha='center',va='center',fontsize=9.6,color=text)
def arrow(a,b):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=12,color=edge,lw=1.25))
box(.16,3.04,2.52,1.27,'Integer matrices',r'$X/N\in K,\ X\in C_j$')
box(3.74,3.04,2.52,1.27,'First weak limit',r'$\lambda_j\leq\mu\otimes\nu_j$')
box(7.31,3.04,2.52,1.27,'Second weak limit',r'$\lambda\leq\mu\otimes\nu$')
arrow((2.72,3.70),(3.69,3.70)); arrow((6.3,3.70),(7.26,3.70))
ax.text(3.20,4.07,r'$N\to\infty$',ha='center',va='center',fontsize=9.6,color=accent)
ax.text(6.78,4.07,r'$j\to\infty$',ha='center',va='center',fontsize=9.6,color=accent)
ax.text(4.99,2.78,'Exact Fourier incidence identity at both limits',ha='center',va='center',fontsize=10,color='#536d72')
box(.60,.54,3.60,1.28,'Real incidence',r'$\kappa$: coarea and density points',fc='#f1f3f4')
box(5.78,.54,3.60,1.28,'Arithmetic incidence',r'$\omega_j$: positive mass near $1$',fc='#f1f3f4')
arrow((8.57,2.98),(7.56,1.88)); arrow((5.75,1.18),(4.24,1.18))
ax.text(5.00,1.46,r'$H(1)=0$',ha='center',va='center',fontsize=10,color=accent)
ax.text(5,.16,r'Independent mass bound: $\lambda(1)\leq\alpha_E$',ha='center',va='center',fontsize=11,color=text,fontweight='bold')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.035,metadata={'Creator':'OpenCombGeo figure','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.035,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
