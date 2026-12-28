"""Draw the exact n=5 signed-bottleneck obstruction; explanatory, not a search."""
from fractions import Fraction as F
from datetime import datetime, timezone
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
p=Path(__file__).resolve().parent
k,q=2,4;n=k+q-1;a0=F(1,q*(k+1))
A=[[F(0) for _ in range(n)] for _ in range(n)]
for i in range(n):
    for j in range(n):
        if i==0: A[i][j]=F(1,k+1) if j<k-1 else F(0)
        elif i<k: A[i][j]=F(k,(k+1)*(k-1)) if j<k-1 else a0
        else: A[i][j]=F(0) if j<k-1 else F(1,q)
u=[1-sum(row) for row in A]
v=[1-sum(A[i][j] for i in range(n)) for j in range(n)]
C=[[A[i][j]+min(u[i],v[j])/2 for j in range(n)] for i in range(n)]
assert all(C[i][j]==a0 for i in range(k) for j in range(k-1,n))
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','font.size':11,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.6,4.0))
cmap=LinearSegmentedColormap.from_list('teal',['#f9fcfb','#b5ded4','#438c82'])
def fstr(x): return str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}'
for ax,M,title in zip(axs,[A,C],['(a) Matrix entries','(b) Corrected coefficients']):
    ax.imshow(np.array(M,dtype=float),cmap=cmap,vmin=0,vmax=0.7)
    for i in range(n):
        for j in range(n):
            ax.text(j,i,fstr(M[i][j]),ha='center',va='center',fontsize=12,color='#102724')
    ax.set_xticks(range(n),[str(i+1) for i in range(n)])
    ax.set_yticks(range(n),[str(i+1) for i in range(n)])
    ax.tick_params(length=0)
    ax.set_xticks(np.arange(-.5,n,1),minor=True)
    ax.set_yticks(np.arange(-.5,n,1),minor=True)
    ax.grid(which='minor',color='white',linewidth=1.5)
    ax.tick_params(which='minor',bottom=False,left=False)
    ax.add_patch(Rectangle((k-1-.5,-.5),q,k,fill=False,edgecolor='#a84821',lw=2.2,clip_on=False,zorder=8))
    ax.set_title(title,pad=12)
    ax.set_xlabel('column')
    ax.set_ylabel('row')
    ax.set_xlim(-.5,n-.5);ax.set_ylim(n-.5,-.5)
    ax.spines[:].set_visible(False)
for i in range(n):
    axs[0].text(n-.25,i,fstr(u[i]),ha='left',va='center',fontsize=10,color='#8e3b1a',clip_on=False)
for j in range(n):
    axs[0].text(j,n+.10,fstr(v[j]),ha='center',va='top',fontsize=10,color='#8e3b1a',clip_on=False)
axs[0].text(n-.25,-.73,r'$u_i$',color='#8e3b1a',ha='left',va='bottom',clip_on=False)
axs[0].text(-.68,n+.10,r'$v_j$',color='#8e3b1a',ha='right',va='top',clip_on=False)
axs[0].xaxis.set_label_coords(.5,-.23)
axs[1].xaxis.set_label_coords(.5,-.23)
fig.subplots_adjust(left=.085,right=.97,bottom=.23,top=.88,wspace=.50)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
