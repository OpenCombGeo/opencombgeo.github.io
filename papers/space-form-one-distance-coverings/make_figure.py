"""Schematic of the subgroup shift and the induced Riemannian self-covering."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6.1,2.1),layout='constrained')
ink,teal='#253942','#17675b'
for j in range(4):
    ax.text(j+.70,1.53,'$u_'+str(j)+'$',ha='center',va='center',fontsize=15,color=ink)
    ax.text(j+1.70,.96,'$u_'+str(j+1)+'$',ha='center',va='center',fontsize=15,color=ink)
    ax.add_patch(FancyArrowPatch((j+.82,1.42),(j+1.52,1.08),arrowstyle='-|>',mutation_scale=12,lw=1.5,color=teal))
ax.text(4.70,1.53,r'$\cdots$',fontsize=16,ha='center',va='center',color=ink)
ax.text(5.70,.96,r'$\cdots$',fontsize=16,ha='center',va='center',color=ink)
ax.text(.70,.96,r'$\times$',fontsize=18,ha='center',va='center',color='#b55244')
ax.text(.1,1.53,r'$\Gamma$',fontsize=13,ha='right',va='center',color=ink)
ax.text(.1,.96,r'$a\Gamma a^{-1}$',fontsize=13,ha='right',va='center',color=ink)
ax.text(0,.15,r'$\Gamma\backslash\mathbb{H}^2$',fontsize=15,ha='center',va='center',color=ink)
ax.text(2.8,.15,r'$(a\Gamma a^{-1})\backslash\mathbb{H}^2$',fontsize=15,ha='center',va='center',color=ink)
ax.text(5.5,.15,r'$\Gamma\backslash\mathbb{H}^2$',fontsize=15,ha='center',va='center',color=ink)
for x0,x1,label in [(.65,1.63,'isometry'),(3.97,4.87,'covering')]:
    ax.add_patch(FancyArrowPatch((x0,.15),(x1,.15),arrowstyle='-|>',mutation_scale=12,lw=1.4,color=teal))
    ax.text((x0+x1)/2,.32,label,fontsize=9,ha='center',color=teal)
ax.set(xlim=(-1.1,6.17),ylim=(-.14,1.82));ax.axis('off')
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=190,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
