"""Deterministic schematic: conjugate block permutation and mixed metric."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from pathlib import Path
import numpy as np
from datetime import datetime, timezone

D=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'mathtext.fontset':'stix','font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(10.2,3.2),gridspec_kw={'width_ratios':[1.08,1]})
ax=axs[0]
ax.set(xlim=(0,10),ylim=(0,5));ax.axis('off')
ax.text(2.1,4.72,'source embeddings',ha='center',weight='bold',color='#173a52')
ax.text(7.85,4.72,'target embeddings',ha='center',weight='bold',color='#173a52')
src_y=[3.9,2.52,1.14]
a=[r'$q_1^{\sigma_1}=1$',r'$q_1^{\sigma_2}=1$',r'$q_1^{\sigma_3}=1$']
b=[r'$q_2^{\tau_1}=1$',r'$q_2^{\tau_2}=1$',r'$q_2^{\tau_3}=1$']
perm=[1,2,0]
colors=['#2d6d93','#40856c','#c17b2a']
for i,y in enumerate(src_y):
    for x,label,col in [(2.1,a[i],colors[i]),(7.85,b[i],colors[perm.index(i)])]:
        box=FancyBboxPatch((x-1.42,y-.45),2.84,.9,boxstyle='round,pad=.03,rounding_size=.13',facecolor='white',edgecolor=col,linewidth=1.6)
        ax.add_patch(box);ax.text(x,y,label,ha='center',va='center',fontsize=12,color=col)
    arrow=FancyArrowPatch((3.57,y),(6.37,src_y[perm[i]]),arrowstyle='-|>',mutation_scale=12,color=colors[i],linewidth=1.5,connectionstyle='arc3,rad=.08')
    ax.add_patch(arrow)
ax.text(4.98,2.53,r'$F_{\mathbb{C}}$',fontsize=14,ha='center',va='center',bbox=dict(facecolor='white',edgecolor='none',pad=2))
ax.text(5,.25,'A rank-$n$ quadratic pullback selects one block.',ha='center',fontsize=10,color='#34495e')
ax=axs[1]
ax.set(xlim=(-2,6),ylim=(-.95,2.1))
for k in ['top','right','left','bottom']:ax.spines[k].set_visible(False)
ax.set_xticks([]);ax.set_yticks([])
ax.text(2,1.97,'two-step test at a real place',ha='center',weight='bold',color='#173a52')
ax.text(-1.85,1.44,'positive definite:',ha='left',va='center',fontsize=10)
ax.plot([0,4], [1.08,1.08],color='#40856c',lw=10,solid_capstyle='butt',zorder=2)
ax.plot([4,5.8],[1.08,1.08],color='#cf9b9b',lw=10,solid_capstyle='butt')
ax.text(2,1.08,'possible',ha='center',va='center',color='white',fontsize=9,zorder=3)
ax.text(4.9,1.08,'no',ha='center',va='center',color='#7b2b2b',fontsize=9,zorder=3)
ax.text(-1.85,.65,'signature $(1,n-1)$:',ha='left',va='center',fontsize=10,zorder=6,bbox=dict(facecolor='white',edgecolor='none',pad=1))
ax.plot([-1.9,0],[.26,.26],color='#40856c',lw=10,solid_capstyle='butt')
ax.plot([0,4],[.26,.26],color='#cf9b9b',lw=10,solid_capstyle='butt')
ax.plot([4,5.8],[.26,.26],color='#40856c',lw=10,solid_capstyle='butt')
ax.text(-.95,.26,'yes',ha='center',va='center',color='white',fontsize=9)
ax.text(2,.26,'obstruction',ha='center',va='center',color='#7b2b2b',fontsize=9)
ax.text(4.9,.26,'yes',ha='center',va='center',color='white',fontsize=9)
for x in [0,4]:
    ax.plot([x,x],[-.07,1.22],color='#53616d',lw=.8,ls='--',zorder=4)
    ax.text(x,-.20,str(x),ha='center',va='top',fontsize=10)
ax.text(5.85,-.20,r'$q^\sigma(x)$',ha='right',va='top',fontsize=10)
ax.text(2,-.68,'Nonzero squared norm; $q(x)=4$ gives two unit steps.',ha='center',fontsize=10,color='#34495e')
fig.tight_layout(pad=.6)
meta={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(D/'figure-1.pdf',bbox_inches='tight',metadata=meta)
fig.savefig(D/'figure-1.png',dpi=180,bbox_inches='tight')
