"""Reversal within the two blocks of eight sorted ranks."""
from matplotlib import pyplot as plt
from matplotlib.patches import Arc
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','pdf.fonttype':42})
fig,axes=plt.subplots(1,2,figsize=(8,1.63))
ink,teal,red='#183448','#00786b','#a73a24'
for ax,l in zip(axes,(2,6)):
    ax.set(xlim=(.35,8.65),ylim=(-.90,2.50))
    ax.axis('off')
    ax.plot([l+.5]*2,[-.3,1.8],linestyle=(0,(3,2)),lw=1.2,color=red)
    ax.text(l+.5,1.98,rf'$l={l}$',ha='center',color=red,fontsize=12)
    for j in range(1,9):
        k=(l-j)%8+1
        assert (j<=l)==(k<=l)
        col=teal if 2 in (j,k) else ink
        if j<k:
            ax.add_patch(Arc(((j+k)/2,0), k-j, .6*(k-j)+.32,theta1=0,theta2=180,color=col,lw=2 if col==teal else 1.15))
        ax.scatter(j,0,s=38 if col==teal else 19, c=col,zorder=3)
        ax.text(j,-.31,str(j),va='top',ha='center',color=col,fontsize=12,fontweight='bold' if col==teal else 'normal')
fig.subplots_adjust(left=.01,bottom=.01,right=.99,top=.99,wspace=.10)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=220)
