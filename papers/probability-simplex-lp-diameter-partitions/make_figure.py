"""Illustrate the exact power-cost formulas and the Euclidean plateau."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','pdf.fonttype':42})
p=Path(__file__).resolve().parent
def packed(a,m):
 k=min(m,int(np.floor(1/a+1e-12)))
 b=max(0,1-k*a)
 return np.array([a]*k+([b] if b>1e-12 and k<m else [])+[0.]*(m-k-(1 if b>1e-12 and k<m else 0)))
m=6
aa=np.linspace(1/m,1,421)
R=[];L=[]
for a in aa:
 v=packed(a,m)
 R.append(((1-a)**2+v@v-a*a)/2)
 L.append(np.sum((v-v[::-1])**2)/2)
fig,ax=plt.subplots(1,2,figsize=(7.1,2.4),constrained_layout=True)
ax[0].plot(aa,R,label=r'$R_2(a)/2$',c='#28766b')
ax[0].plot(aa,L,label=r'$L_{6,2}(a)/2$',c='#446895')
ax[0].scatter([1/3],[1/3],c='#b15a30',s=24,zorder=3)
ax[0].axhline(1/3,c='#9daab0',ls='--',lw=.8)
ax[0].axvline(1/3,c='#9daab0',ls='--',lw=.8)
ax[0].set(xlabel='coordinate cap $a$',ylabel='normalized squared separation',xlim=(1/6,1),ylim=(-.02,1.04),title='Six-coordinate simplex')
ax[0].legend(loc='upper right',fontsize=8,frameon=False)
m=10
q=np.arange(m+1,2*m-4)
ax[1].scatter([m],[(m-1)/(2*m)],c='#446895',s=26,zorder=3)
ax[1].plot(q,[1/3]*len(q),'o-',color='#28766b',ms=4)
ax[1].annotate('strict drop',xy=(2*m-4,.325),xytext=(2*m-4,.414),ha='center',color='#b15a30',fontsize=9,arrowprops=dict(arrowstyle='->',color='#b15a30',lw=1.2))
ax[1].set(xlabel='number of pieces $q$',ylabel=r'$d_q^2$',xlim=(9.7,16.3),ylim=(.285,.49),title='Ten-coordinate simplex',xticks=np.arange(10,17),yticks=[1/3,.4,.45],yticklabels=['1/3','0.4','0.45'])
for a in ax:
 a.grid(alpha=.18)
 a.spines[['top','right']].set_visible(False)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
