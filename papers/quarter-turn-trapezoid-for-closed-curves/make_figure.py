"""Draw two covers in the same Euclidean coordinates, with no numerical proof data."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
here=Path(__file__).resolve().parent
rt3=math.sqrt(3);h=1/math.sqrt(2);beta=math.cos(math.pi/12)
fig,axes=plt.subplots(1,2,figsize=(7.1,2.4))
for ax in axes:
 ax.axis('off');ax.set_aspect('equal');ax.set_xlim(-.87,.91);ax.set_ylim(-.115,1.14)
ax=axes[0];ax.add_patch(Polygon([(-beta/rt3,0),(beta/rt3,0),(0,beta)],closed=True,facecolor='#e4e9e9',edgecolor='#4a6061',lw=1.5))
ax.annotate('',xy=(-.71,beta),xytext=(-.71,0),arrowprops={'arrowstyle':'<->','lw':1.0,'color':'#4a6061'});ax.text(-.76,beta/2,r'$\beta$',fontsize=12,ha='right',va='center')
ax.text(0,1.085,'Conjectured triangle',ha='center',va='bottom',fontsize=11,color='#32474a');ax.text(0,-.077,'Area 0.538675…',ha='center',va='top',fontsize=9.5,color='#32474a')
ax=axes[1];btop=(1-h)/rt3
ax.add_patch(Polygon([(-1/rt3,0),(1/rt3,0),(btop,h),(-btop,h)],closed=True,facecolor='#c4e7de',edgecolor='#135f57',lw=1.7));ax.plot([-btop,0,btop],[h,1,h],ls=(0,(3,3)),color='#6e8582',lw=1.2)
ax.annotate('',xy=(-.71,h),xytext=(-.71,0),arrowprops={'arrowstyle':'<->','lw':1.,'color':'#135f57'});ax.text(-.68,.37,r'$1/\sqrt{2}$',ha='left',va='center',fontsize=10,color='#244d48');ax.text(0,1.085,'Clipped height-one triangle',ha='center',va='bottom',fontsize=11,color='#164e48');ax.text(0,-.077,'Area 0.527821…',ha='center',va='top',fontsize=9.5,color='#164e48')
fig.subplots_adjust(left=.01,right=.99,top=.96,bottom=.07,wspace=.015)
fig.savefig(here/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(here/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
