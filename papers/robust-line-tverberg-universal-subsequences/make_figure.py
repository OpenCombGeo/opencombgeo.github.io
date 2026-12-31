from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'pdf.fonttype':42,'font.family':'DejaVu Sans'})
colors={1:'#286090',2:'#b55a30',3:'#398c80'}
fig,axes=plt.subplots(2,1,figsize=(7.1,4.0),layout='constrained')
def sample(ax,word,y=0):
    ax.plot([.55,6.45],[y,y],color='#999999',lw=.8,zorder=1)
    for j,c in enumerate(word,1):
        ax.scatter(j,y,s=45,c=colors[c],zorder=3)
        ax.text(j,y-.15,str(c),ha='center',va='top',color=colors[c],fontsize=9)
def gap(ax,l,u,y,c,left=False,right=False):
    ax.plot([l,u],[y,y],lw=2.3,color=colors[c],solid_capstyle='butt')
    if left:ax.annotate('',xy=(l-.25,y),xytext=(l+.05,y),arrowprops=dict(arrowstyle='->',color=colors[c],lw=1.5))
    else:ax.scatter(l,y,s=32,facecolor='white',edgecolor=colors[c],zorder=4)
    if right:ax.annotate('',xy=(u+.25,y),xytext=(u-.05,y),arrowprops=dict(arrowstyle='->',color=colors[c],lw=1.5))
    else:ax.scatter(u,y,s=32,facecolor='white',edgecolor=colors[c],zorder=4)
ax=axes[0]
sample(ax,[1,2,1,3,2,3])
for l,u,y,c,left,right in [(0.55,2,.48,2,True,False),(1,3,.82,1,False,False),(2,5,1.16,2,False,False),(3,6.45,1.50,1,False,True)]:
    gap(ax,l,u,y,c,left,right)
    ax.text(6.78,y,f'{c}-gap',va='center',fontsize=8,color=colors[c])
ax.text(.55,1.83,'Greedy search for $2121$: the final $1$ is absent',fontsize=10,weight='medium')
ax.set(xlim=(.13,7.36),ylim=(-.31,2.1)); ax.axis('off')
ax=axes[1]
sample(ax,[1,2,3,1,2,3])
for l,u,y,c in [(1,4,.48,1),(2,5,.82,2),(3,6,1.16,3)]:
    gap(ax,l,u,y,c)
    ax.text(6.78,y,f'{c}-gap',va='center',fontsize=8,color=colors[c])
ax.axvline(3.5,ymin=.19,ymax=.86,ls='--',color='#444444',lw=1.1)
ax.text(3.5,1.5,'cut',ha='center',fontsize=9)
for j,count in [(2,1),(3,2),(4,2),(5,1)]:
    ax.text(j,-.41,str(count),ha='center',fontsize=8,color='#333333')
ax.text(.55,-.41,'multiplicity:',ha='right',fontsize=8,color='#444444')
ax.set(xlim=(-.28,7.36),ylim=(-.55,1.78));ax.axis('off')
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
