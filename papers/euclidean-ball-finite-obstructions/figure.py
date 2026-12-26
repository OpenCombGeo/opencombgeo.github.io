"""Draw an exact three-disc example of finite contacts and rotation."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np
out=Path(__file__).resolve().parent
ink='#004646'; green='#7bab9f'; ochre='#b87035'
angles=np.arange(3)*2*np.pi/3
# These sample points are fixed; the first contains a contact.
sample=np.array([.08,.64,1.0471975511966,1.60,2.38,3.55,4.40,5.62]);pts=np.column_stack([np.cos(sample),np.sin(sample)])
fig,axs=plt.subplots(1,2,figsize=(7.1,3.2),constrained_layout=True)
for ax,shift,title in zip(axs,[0,.27],['Original covering','Rotated covering']):
    ax.add_patch(Circle((0,0),1,facecolor='#f4f8f6',edgecolor='none'))
    a=angles+shift;c=.5*np.column_stack([np.cos(a),np.sin(a)])
    for z in c:
        C=Circle(z,np.sqrt(3)/2,facecolor='#acd1c5',alpha=.38,edgecolor=green,lw=1.5)
        ax.add_patch(C); C.set_clip_path(Circle((0,0),1,transform=ax.transData))
        ax.add_patch(Circle(z,np.sqrt(3)/2,fill=False,edgecolor=green,lw=.9,ls='--',alpha=.85))
    ax.add_patch(Circle((0,0),1,fill=False,edgecolor=ink,lw=1.7))
    ax.scatter(c[:,0],c[:,1],s=22,c=ink,zorder=5)
    f=-np.column_stack([np.cos(a),np.sin(a)])
    ax.scatter(f[:,0],f[:,1],s=46,marker='o',facecolors='none',edgecolors=ochre,lw=1.6,zorder=7,label='contacts')
    ax.scatter(pts[:,0],pts[:,1],s=13,c=ink,zorder=8,label='finite sample')
    ax.set(xlim=(-1.42,1.42),ylim=(-1.37,1.37),aspect='equal');ax.axis('off');ax.set_title(title,fontsize=11,color=ink,weight='bold')
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,facecolor='white')
