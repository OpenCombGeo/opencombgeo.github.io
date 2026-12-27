from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FixedLocator
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#25343a','text.color':'#25343a','xtick.color':'#384b52','ytick.color':'#384b52','pdf.fonttype':42})
s=np.linspace(1,8,351)
p4=lambda x: np.maximum((3-x)/(2*(3+x)),0)
sq=lambda x: np.where(x<=3,(3+1/x-4/(3+x))/8,1/3)
fig,ax=plt.subplots(1,2,figsize=(7.1,2.38))
st=np.arange(1,9)
for a in ax:
 a.set_xlim(.8,8.2);a.set_xlabel('size of fourth part');a.set_xticks(st);a.tick_params(labelsize=8);a.grid(axis='y',color='#dfe6e7',lw=.6,zorder=0)
 a.axvline(3,color='#849599',ls=(0,(2,3)),lw=1,zorder=1)
ax[0].plot(s,sq(s),color='#006666',lw=2,zorder=2);ax[0].scatter(st,sq(st),color='#006666',s=14,zorder=3)
ax[0].set_title('Squared hitting radius',loc='left',fontweight='bold',fontsize=10);ax[0].set_ylim(.329,.381);ax[0].set_yticks([1/3,.35,.375]);ax[0].set_yticklabels(['1/3','0.35','3/8'])
ax[1].plot(s,p4(s),color='#a64336',lw=2,zorder=2);ax[1].scatter(st,p4(st),color='#a64336',s=14,zorder=3)
ax[1].set_title('Dual weight of the fourth part',loc='left',fontweight='bold',fontsize=10);ax[1].set_ylim(-.024,.28);ax[1].set_yticks([0,.125,.25]);ax[1].set_yticklabels(['0','1/8','1/4'])
fig.subplots_adjust(left=.07,right=.98,bottom=.22,top=.84,wspace=.31)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Radius and dual weight for three singleton parts and one varying part','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')
