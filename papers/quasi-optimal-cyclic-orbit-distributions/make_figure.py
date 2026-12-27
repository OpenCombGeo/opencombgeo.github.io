from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
p=Path(__file__).resolve().parent
f,ax=plt.subplots(figsize=(8,2.4))
ax.set_xlim(0,8);ax.set_ylim(0,2.4);ax.axis('off')
def box(x,y,w,h,title,desc,color):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.035',facecolor='#f4f6f7',edgecolor=color,linewidth=1.3))
    ax.text(x+w/2,y+h-.23,title,ha='center',va='center',fontsize=11,weight='medium',color=color)
    ax.text(x+w/2,y+.46,desc,ha='center',va='center',fontsize=9.0,color='#26343b',linespacing=1.55)
box(.12,.62,2.12,1.3,'Orbit intersections',r'$\lambda_2$ two-dimensional'+'\n'+r'$(q-1)(q^2-1)(q^2-q)\lambda_2$','#174c5b')
box(2.94,.62,2.12,1.3,'Collision equations',r'$f(u)f(v)=f(x)f(y)$'+'\n'+r'$uv-xy\ne0$','#9c5636')
box(5.76,.62,2.12,1.3,'Nonsplit class',r'$M^{\sigma}M^{-1}\in C$'+'\n'+r'$|C|=Q(Q-1)$','#174c5b')
for a,b in [(2.27,2.91),(5.09,5.73)]:
    ax.add_patch(FancyArrowPatch((a,1.27),(b,1.27),arrowstyle='<->',mutation_scale=12,linewidth=1.25,color='#53666e'))
ax.text(4,.25,'Ordinary character averaging evaluates the common count.',fontsize=10,color='#53666e',ha='center')
f.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
f.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
