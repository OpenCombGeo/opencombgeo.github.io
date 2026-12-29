from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'cm','pdf.fonttype':42,'font.size':12})
fig,ax=plt.subplots(figsize=(7.1,2.4))
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
ax.set(xlim=(0,7.1),ylim=(0,2.4));ax.axis('off')
def box(x,y,w,h,top,bt,fill,edge):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.07,rounding_size=0.09',facecolor=fill,edgecolor=edge,linewidth=1.15))
 ax.text(x+w/2,y+h*.68,top,ha='center',va='center',fontsize=12,color='#24343b')
 ax.text(x+w/2,y+h*.29,bt,ha='center',va='center',fontsize=16,color=edge)
box(.14,.66,2.31,1.08,r'Full $D_d(q),\, H_d(q)$',r'$\Theta(d^2q)$','#eff7f0','#2f6d4d')
box(4.72,1.34,2.18,.86,r'Even $d$: halves',r'$\Theta(d^2q)$','#eff7f0','#2f6d4d')
box(4.72,.20,2.18,.86,r'Odd $d$: halves',r'$\Theta(d^2q^3)$','#f8f2e7','#875a26')
for y in (1.77,.63):
 ax.add_patch(FancyArrowPatch((2.58,1.2),(4.59,y),arrowstyle='-|>',mutation_scale=12,linewidth=1.1,color='#68747a',connectionstyle='arc3,rad=0.0'))
ax.text(3.55,1.84,r'Halve',ha='center',va='bottom',fontsize=12,color='#374151')
ax.text(3.60,.37,r'Factor $\Theta(q^2)$',ha='center',va='top',fontsize=11,color='#875a26')
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Metric dimension before and after halving','Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Metric dimension before and after halving'})
