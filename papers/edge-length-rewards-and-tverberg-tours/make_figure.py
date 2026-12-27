"""Generate the alternating-path schematic; requires Python and Matplotlib."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch
root=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(8,2.4),layout='constrained')
fig.patch.set_facecolor('white')
blue='#224565'; amber='#a05d15'; grey='#435261'
for x0, label in [(0,r'Preferred group $+$'),(5.15,r'Preferred group $-$')]:
    ax.add_patch(FancyBboxPatch((x0-.45,.04),4.15,1.52,boxstyle='round,pad=.12,rounding_size=.12',fc='#f5f7f9',ec='#b9c3cb',lw=.8,zorder=0))
    path=[(x0+.64*i,1.18 if i%2==0 else .44) for i in range(6)]
    for i,((x,y),(xx,yy)) in enumerate(zip(path,path[1:])):
        ax.plot([x,xx],[y,yy],color=blue if i%2==0 else grey,lw=3.0 if i%2==0 else 1.15,solid_capstyle='round',zorder=2)
    for i,(x,y) in enumerate(path):
        ax.plot(x,y,'o' if i%2==0 else 's',mec='white',mew=.7,mfc=blue if i%2==0 else amber,ms=8,zorder=3)
    ax.text(x0+1.6,1.81,label,ha='center',va='center',fontsize=11,color='#1e2c36')
# Boundary edges travel around, not through, the two selected matching paths.
ax.plot([3.2,4.0,4.4,5.15],[.44,.43,1.18,1.18],lw=1.5,color=amber,ls=(0,(3,2)),zorder=1)
ax.plot([8.35,8.9,8.9,-.85,-.85,0],[.44,.44,-.28,-.28,1.18,1.18],lw=1.5,color=amber,ls=(0,(3,2)),zorder=1)
symbols=[Line2D([],[],linestyle='none',marker='o',color=blue,label='Near point'),Line2D([],[],linestyle='none',marker='s',color=amber,label='Far point'),Line2D([],[],lw=3,color=blue,label='Matching edge'),Line2D([],[],lw=1.5,ls='--',color=amber,label='Cross-group edge')]
ax.legend(handles=symbols,loc='lower center',bbox_to_anchor=(.5,-.05),ncol=4,frameon=False,fontsize=8,handlelength=1.65,columnspacing=1.5)
ax.set(xlim=(-1.0,9.12),ylim=(-.90,1.99)); ax.axis('off')
fig.savefig(root/'figure-1.pdf',metadata={'Title':'Two preferred paths in an alternating tour','Author':'Alexander Tolmachev','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180)
