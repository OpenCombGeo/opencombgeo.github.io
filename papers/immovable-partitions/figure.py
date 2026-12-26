"""Original schematic of a blocking crossing and its complementary lift."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
D='#004646'; edge='#65827e'; orange='#b16b35'; blue='#407ca4'
fig,axs=plt.subplots(1,2,figsize=(7.8,3.0))
ax=axs[0]; a=np.array([.25,.25]);b=np.array([3.2,.25]);v=np.array([2.35,2.52]);x=np.array([1.66,.60]);y=(x-.155*v)/.845
ax.add_patch(Polygon([a,b,v],closed=True,facecolor='#e5f0ed',edgecolor=edge,lw=1.3))
ax.plot([a[0],b[0]],[a[1],b[1]],color=D,lw=3);ax.plot([v[0],y[0]],[v[1],y[1]],ls='--',color=edge,lw=1)
ax.plot([x[0]-.42,x[0]],[x[1]-.68,x[1]],color=orange,lw=2,ls='--');ax.plot([x[0],x[0]+.48],[x[1],x[1]+.78],color=orange,lw=2)
for z,col in [(a,D),(b,D),(v,blue),(x,orange),(y,D)]:ax.scatter(*z,color=col,s=18,zorder=6)
ax.text(.18,.06,r'$a_j$',color=D);ax.text(3.20,.06,r'$b_j$',color=D,ha='center');ax.text(v[0]+.08,v[1],r'$p$',color=blue);ax.text(y[0],.06,r'$y_L$',ha='center',color=D);ax.text(x[0]+.1,x[1]-.05,r'$x_L$',color=orange);ax.text(2.19,1.44,r'$I_l$',color=orange);ax.set(xlim=(0,3.55),ylim=(-.24,2.75),aspect='equal');ax.axis('off');ax.set_title('Original blocking crossing',color=D)
ax=axs[1];ax.axhline(0,color='#bdc9c4',lw=.8);ax.axvline(0,color='#bdc9c4',lw=.8)
# W_j horizontal, W_l vertical; displaced target fiber horizontal through h, passes through blocker.
h=.18;ax.plot([-1.05,1.05],[0,0],color=D,lw=3,solid_capstyle='round');ax.plot([0,0],[-.92,.92],color=orange,lw=3,solid_capstyle='round');ax.plot([-.86,.86],[h,h],color=blue,lw=2.2,ls='--');ax.scatter([0],[h],s=22,color=blue,zorder=5);ax.annotate(r'$\alpha_L q+(1-\alpha_L)w_j=w_l$',(0,h),xytext=(0,.57),ha='center',fontsize=9,color=blue,arrowprops=dict(arrowstyle='->',color=blue,lw=.8));ax.text(.93,-.13,r'$W_j$',color=D,ha='center');ax.text(.05,-.92,r'$W_l$',color=orange,ha='left');ax.text(0,-1.23,r'$W_j+W_l=\mathbb{R}^2$',color=D,ha='center');ax.set(xlim=(-1.44,1.44),ylim=(-1.35,1.17),aspect='equal');ax.axis('off');ax.set_title('Additional coordinates',color=D)
fig.tight_layout(pad=.4,w_pad=1.2)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
