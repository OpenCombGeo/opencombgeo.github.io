from pathlib import Path
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/ocg-dav131-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).parent
fig,ax=plt.subplots(figsize=(7.1,1.9))
ax.set(xlim=(-.28,5.78),ylim=(-.31,1.17),aspect='equal')
ax.axis('off')
h=np.sqrt(1-.4**2)
colors=['#154366','#a13c22','#146557','#684384']
for k,order in enumerate([(0,2,1,3),(0,1,2,3),(0,1,3,2)]):
    v=np.array([[0,0],[1,0],[1.4,h],[.4,h]])+np.array([2.05*k,0])
    ax.fill(*v.T,facecolor='#f4f6f7',ec='#4c6069',lw=1.5)
    ax.plot(*v[[0,2]].T,color='#8b959d',ls='--',lw=1.1)
    for (x,y),j in zip(v,order):
        ax.add_patch(plt.Circle((x,y),.156,fc=colors[j],ec='white',lw=1.1,zorder=3))
        ax.text(x,y,str(j),ha='center',va='center',fontsize=11,color='white',zorder=4)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
