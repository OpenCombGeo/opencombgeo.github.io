"""Regenerate the illustrative orthogonal-cloud schematic (not a certificate)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'mathtext.fontset':'stix','font.family':'DejaVu Serif'})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.7),gridspec_kw={'wspace':0.35})
for ax, color, label, base, part in zip(axs,['#2d7c6d','#aa6e42'],[r'$E_2$',r'$E_1$'],[np.pi,0],['A','B']):
    ax.set_aspect('equal')
    ax.add_patch(Circle((0,0),1,fill=False,edgecolor='#aab8bc',ls='--',lw=1))
    ax.axhline(0,color='#dfe6e6',lw=.8); ax.axvline(0,color='#dfe6e6',lw=.8)
    angles=base+np.linspace(-.31,.31,6)
    pts=np.column_stack((np.cos(angles),np.sin(angles)))
    th=np.linspace(base-.36,base+.36,100)
    ax.plot(np.cos(th),np.sin(th),color=color,lw=2.2)
    ax.scatter(*pts.T,s=26,c=color,zorder=3,edgecolors='white',linewidths=.55)
    u=pts[2]
    ax.add_patch(FancyArrowPatch((0,0),u,arrowstyle='-|>',mutation_scale=12,color=color,lw=1.5))
    ax.scatter([0],[0],s=13,color='#51666d')
    ax.text(0,1.15,label,ha='center',va='center',fontsize=12,weight='bold')
    ax.text(.01,-1.24, r'$A_e=-V_jv_e^2$' if part=='A' else r'$B_e-v_e^0=U_hv_e^1$',ha='center',fontsize=11)
    ax.set_xlim(-1.28,1.28);ax.set_ylim(-1.41,1.32);ax.axis('off')
fig.text(.5,.53,r'$E_2\perp E_1$',ha='center',va='center',fontsize=11,color='#41545e')
fig.subplots_adjust(left=.03,right=.97,bottom=.07,top=.96)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,facecolor='white')
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,facecolor='white')
