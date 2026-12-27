from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'mathtext.fontset':'dejavuserif','axes.linewidth':.8,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.38),gridspec_kw={'width_ratios':[1,1.35]})
ax=axs[0]; ax.set_aspect('equal')
blue='#275570'; pale='#dae9eb'; grey='#f2f4f3'; orange='#d08a54'
g=1.44
def poly(coords,fc,ec,lw=1.05):
 ax.add_patch(Polygon(coords,closed=True,facecolor=fc,edgecolor=ec,linewidth=lw,joinstyle='miter'))
poly([(0,0),(1,0),(1,1),(0,1)],grey,'#45545a')
poly([(0,0),(1,0),(0,1)],pale,blue)
poly([(1,g-1),(1,1),(g-1,1)],'#f1c6a5','#996134')
ax.plot([g-1,1],[1,g-1],linewidth=1.4,color='#85502e')
ax.text(.3,.27,r'$a+b\leq1$',fontsize=10,color=blue,ha='center')
ax.text(.745,.45,r'$a+b=\gamma$',fontsize=9,color='#80502f',ha='center',rotation=-45)
ax.text(-.025,-.035,r'$0$',ha='right',va='top');ax.text(1,-.035,r'$u$',ha='center',va='top')
ax.text(-.03,1,r'$v$',ha='right',va='center');ax.text(1.055,1,r'$u+v$',ha='left',va='center')
ax.set_xlim(-.12,1.30);ax.set_ylim(-.12,1.12);ax.axis('off')
ax=axs[1];r=np.linspace(0,2.24,501)
P=np.where(r<=.5,r*r,np.where(r<1,(-r*r+4*r-1)/3,np.where(r<2,1-(2-r)**2/3,1)))
S=np.minimum(r*r,1.)
ax.fill_between(r,P,S,color=pale,zorder=1)
ax.plot(r,S,'--',color='#69797d',lw=1.45,label='Symmetric body')
ax.plot(r,P,color=blue,lw=2,label='Triangle')
ax.scatter([1],[2/3],s=18,color=blue,zorder=3);ax.plot([0,1,1],[2/3,2/3,0],':',color='#858f90',lw=.8,zorder=0)
ax.set_xlim(0,2.24);ax.set_ylim(0,1.09);ax.set_xticks([0,.5,1,2],['0',r'$\frac{1}{2}$','1','2']);ax.set_yticks([0,2/3,1],['0',r'$\frac{2}{3}$','1'])
ax.set_xlabel(r'Dilation $\gamma$',labelpad=2);ax.set_ylabel('Overlap fraction',labelpad=4)
ax.spines[['top','right']].set_visible(False);ax.legend(loc='lower right',frameon=False,fontsize=8)
fig.subplots_adjust(left=.025,right=.99,top=.95,bottom=.22,wspace=.31)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
