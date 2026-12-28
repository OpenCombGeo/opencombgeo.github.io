from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import ListedColormap
import numpy as np
out=Path(__file__).parent
fig,ax=plt.subplots(figsize=(6.1,3.8))
fig.subplots_adjust(left=.18,right=.93,bottom=.18,top=.95)
sizes=[2,2,2,2]
n=sum(sizes)
groups=np.repeat(np.arange(len(sizes)),sizes)
Z=np.maximum(groups[:,None],groups[None,:])
colors=['#e9edf0','#a4cdd3','#5a9ca9','#286c7a']
ax.imshow(Z,origin='upper',extent=(0,n,n,0),cmap=ListedColormap(colors),vmin=-.5,vmax=3.5,aspect='equal',interpolation='nearest')
for i in [2,4,6]:
    ax.axhline(i,color='white',lw=1.6);ax.axvline(i,color='white',lw=1.6)
# Delineate the j=2 band in the 6 x 6 top-left square.
ax.add_patch(Rectangle((0,0),6,6,fill=False,edgecolor='#1c414d',lw=1.5))
ax.add_patch(Rectangle((0,0),4,4,fill=False,edgecolor='#1c414d',lw=1.5,ls='--'))
ax.text(1,1,'0',ha='center',va='center',fontsize=12,color='#667379')
ax.text(3,3,'1',ha='center',va='center',fontsize=12,color='#22454b')
ax.text(5,5,'2',ha='center',va='center',fontsize=12,color='white')
ax.text(7,7,'3',ha='center',va='center',fontsize=12,color='white')
ax.set_xticks([1,3,5,7],['0','1','2','3']);ax.set_yticks([1,3,5,7],['0','1','2','3'])
ax.set_xlabel('Magnitude bin of the column value',labelpad=7)
ax.set_ylabel('Magnitude bin of the row value',labelpad=8)
ax.tick_params(length=0)
for sp in ax.spines.values():sp.set_visible(False)
ax.text(8.42,2.1,'Band 2',ha='left',va='center',color='#1c414d',fontweight='bold',fontsize=11,clip_on=False)
ax.text(8.42,3.2,r'$Q_2K_2Q_2$',ha='left',va='center',color='#1c414d',fontsize=11,clip_on=False)
ax.text(8.42,4.0,r'$-Q_1K_2Q_1$',ha='left',va='center',color='#1c414d',fontsize=11,clip_on=False)
ax.annotate('',xy=(5,2.2),xytext=(8.25,2.2),arrowprops={'arrowstyle':'->','color':'#1c414d','lw':1.2},annotation_clip=False)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.08)
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.08)
plt.close(fig)
