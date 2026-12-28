from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
p=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.9,3.0),gridspec_kw={'width_ratios':[1.0,1.35]})
blue='#286b85';green='#007f76';grey='#63747c';orange='#ad7441'
ax=axs[0]
th=np.linspace(0,np.pi/2,300)
ax.plot(np.cos(th),np.sin(th),color=grey,lw=1.5)
for v,col,lab in [(0.23,blue,'t'),(0.61,green,'u')]:
 a,b=np.cos(v),np.sin(v);s=a+b
 ax.plot([a,s],[b,0],color=col,ls='--',lw=1,alpha=.85)
 ax.arrow(0,0,a,b,head_width=.025,length_includes_head=True,color=col,width=.004)
 ax.scatter([a],[b],color=col,s=42,zorder=3)
 ax.text(a-.04,b+.055,rf'$(a_{lab},b_{lab})$',ha='right',color=col)
 ax.text(s,-.045,rf'${lab}$',ha='center',color=col)
ax.text(.05,.87,'unit circle',color=grey,fontsize=9)
ax.annotate(r'$a+b=\mathrm{constant}$',xy=(1.03,.22),xytext=(.48,.06),arrowprops={'arrowstyle':'->','color':grey,'lw':.8},fontsize=9,color=grey)
ax.set_xlim(-.03,1.53);ax.set_ylim(-.085,1.045);ax.set_aspect('equal')
ax.set_xticks([]);ax.set_yticks([]); ax.spines[['top','right']].set_visible(False)
ax.set_xlabel('First support coordinate');ax.set_ylabel('Second support coordinate')
ax.set_title('(a) Equal lengths, different sums',loc='left',fontweight='bold',pad=8)
ax=axs[1];ax.set_axis_off();ax.set_xlim(-.2,3.28);ax.set_ylim(-.35,2.38)
coords=[.35,1.45,2.55]; labels=['$\\{1,2\\}$','$\\{3,4\\}$','$\\{1,3\\}$']
for y,col,level in [(1.74,blue,'t'),(.48,green,'u')]:
 box=FancyBboxPatch((-.04,y-.32),3.12,.64,boxstyle='round,pad=.02,rounding_size=.055',lw=.8,edgecolor=col,facecolor=col,alpha=.055)
 ax.add_patch(box)
 ax.plot(coords[:2],[y,y],color=col,lw=2.2,zorder=2)
 ax.text(.9,y+.13,'diameter edge',ha='center',fontsize=8,color=col)
 for x,label in zip(coords,labels):
  ax.scatter(x,y,s=100,color=col,edgecolor='white',linewidths=1.1,zorder=4)
  ax.text(x,y-.15,label,ha='center',va='top',color='#263740',fontsize=9)
 ax.text(3.14,y,f'level ${level}$',ha='left',va='center',fontsize=9,color=col)
ax.plot([coords[0],coords[1]],[1.68,.54],color=orange,lw=1.25,ls='--',zorder=1)
ax.text(2.28,1.09,r'$\|y_{t,E}-y_{u,F}\|^2<1$',fontsize=9.2,ha='center',color=orange)
ax.text(1.47,-.15,'No diameter edges between levels',ha='center',color=grey,fontsize=9)
ax.set_title('(b) Separate Kneser layers',loc='left',fontweight='bold',pad=8)
fig.subplots_adjust(left=.085,right=.93,top=.855,bottom=.15,wspace=.31)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc),'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',metadata={'Software':'OpenCombGeo'})
