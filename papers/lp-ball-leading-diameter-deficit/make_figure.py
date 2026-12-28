"""Draw a schematic (not a numerical estimate) of the repeated-block proof."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,Rectangle
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'mathtext.fontset':'dejavusans'})
fig,ax=plt.subplots(figsize=(8,2.38));fig.subplots_adjust(left=.02,right=.98,bottom=.07,top=.93)
ax.set_xlim(0,8);ax.set_ylim(0,2.38);ax.axis('off')
blue='#286e85'; dark='#334653'; pale='#e6f1f3'; gold='#b76b29'; creamy='#f8ede2'
ax.text(.1,2.18,'Coordinate blocks',weight='medium',color=dark,ha='left')
ax.text(7.85,2.18,r'$n=qm+\ell$',color=dark,ha='right')
xs=[.12,1.52,3.55]
for i,x in enumerate(xs):
 box=FancyBboxPatch((x,1.36),1.25,.62,boxstyle='round,pad=0.025',facecolor=pale,edgecolor=blue,lw=1.3);ax.add_patch(box)
 ax.text(x+.625,1.68,r'$m$ coordinates',ha='center',va='center',color=blue,fontsize=9)
ax.text(3.08,1.68,'⋯',ha='center',va='center',fontsize=18,color=dark)
for i in range(3):
 x=5.1+i*.7;ax.add_patch(FancyBboxPatch((x,1.36),.57,.62,boxstyle='round,pad=0.02',facecolor=pale,edgecolor=blue,lw=1.2));ax.text(x+.285,1.67,'1',ha='center',va='center',color=blue)
ax.text(7.45,1.67,'⋯',ha='center',va='center',fontsize=16,color=dark)
ax.annotate('',xy=(4.3,1.11),xytext=(4.3,1.34),arrowprops=dict(arrowstyle='->',color=dark,lw=1.4))
ax.add_patch(FancyBboxPatch((.12,.42),4.77,.58,boxstyle='round,pad=0.03',facecolor='#f1f8f8',edgecolor=blue,lw=1.4));ax.text(2.5,.71,r'$n$ positive classes: $f_i(M_p(x_j))\geq t$',color=blue,ha='center',va='center',fontsize=11)
ax.text(5.15,.71,'+',ha='center',va='center',fontsize=17,color=dark)
ax.add_patch(FancyBboxPatch((5.45,.42),2.38,.58,boxstyle='round,pad=0.03',facecolor=creamy,edgecolor=gold,lw=1.4));ax.text(6.64,.71,'1 residual class',ha='center',va='center',color=gold,fontsize=11)
ax.text(4,.13,r'Each class has additive energy at least $bt^2$',ha='center',color=dark,fontsize=10)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None});fig.savefig('figure-1.png',dpi=180,metadata={'Software':'Matplotlib'})
