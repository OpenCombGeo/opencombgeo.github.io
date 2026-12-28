from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, FancyArrowPatch
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','mathtext.fontset':'stix','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(9.2,3.8),gridspec_kw={'width_ratios':[1,1.22]})
ax=axs[0];ax.set_xlim(0,6);ax.set_ylim(0,6);ax.axis('off')
ax.text(3,5.75,'Restricted difference form',ha='center',weight='bold',fontsize=12)
x0,y0=1.2,1.25;w0,w1=2.65,1.15;h0,h1=2.3,1.35
ax.add_patch(Rectangle((x0,y0+h1),w0,h0,facecolor='#e3f2ef',edgecolor='#1c746a',lw=1.4))
for x,y,w,h,lab in [(x0+w0,y0+h1,w1,h0,'A'),(x0,y0,w0,h1,'B'),(x0+w0,y0,w1,h1,'C')]:
 ax.add_patch(Rectangle((x,y),w,h,facecolor='#eef1f7',edgecolor='#53657d',lw=1.2))
 ax.text(x+w/2,y+h/2,'$'+lab+'$',ha='center',va='center',fontsize=15)
ax.text(x0+w0/2,y0+h1+h0/2,'$0$',ha='center',va='center',color='#145c54',fontsize=17)
ax.text(x0+w0/2,y0+h1+h0+.2,r'$p_0$',ha='center')
ax.text(x0+w0+w1/2,y0+h1+h0+.2,r'$v$',ha='center')
ax.text(x0-.15,y0+h1+h0/2,r'$\ell_0$',ha='right',va='center')
ax.text(x0-.15,y0+h1/2,r'$u$',ha='right',va='center')
ax.text(3,.7,r'$\operatorname{rank}\leq u+v$',ha='center',fontsize=12)
ax.text(3,.3,r'$\operatorname{dist}\leq 2a-\ell_0-p_0$',ha='center',fontsize=12,color='#145c54')
ax=axs[1];ax.set_xlim(0,7);ax.set_ylim(0,6);ax.axis('off')
ax.text(3.5,5.75,'Refining one distance layer',ha='center',weight='bold',fontsize=12)
for y,lab,c,side in [(4.8,r'$\ell_0+p_0=0$','#f1f3f5',''),(3.65,r'$\ell_0+p_0=2a-d$','#e3f2ef',r'$\leq (2[d]_q)^d$'),(2.5,'Fix form on rectangle','#e3f2ef',r'$\leq q^{\lfloor d^2/4\rfloor}$'),(1.35,'Enlarge either core by one','#dce9f7',r'$\leq 2q^M$')]:
 box=FancyBboxPatch((.35,y-.32),4.15,.64,boxstyle='round,pad=.07',facecolor=c,edgecolor='#53657d',lw=1.05);ax.add_patch(box)
 ax.text(2.425,y,lab,ha='center',va='center',fontsize=11)
 if side:ax.text(4.65,y,side,ha='left',va='center',fontsize=10,color='#3f526a')
 if y>1.5:ax.add_patch(FancyArrowPatch((2.425,y-.38),(2.425,y-.75),arrowstyle='-|>',mutation_scale=12,color='#53657d',lw=1))
ax.text(3.5,.4,r'Diameter $\leq d-1$',ha='center',fontsize=12,color='#145c54',weight='bold')
fig.tight_layout(pad=.5)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'Title':'Common rectangle and diameter refinement','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')

