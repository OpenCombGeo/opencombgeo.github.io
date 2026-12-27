"""Illustrate the exact limiting profile and the EFR limiting upper bound."""
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
x=np.linspace(0,2.1,400)
old=np.array([0 if a==0 else (1 if a>=1+27/256 else brentq(lambda p:p+27/256*p**4-a,0,1)) for a in x])
new=1-np.exp(-x)
fig,ax=plt.subplots(figsize=(6,3.35),layout='constrained')
ax.plot(x,old,color='#6b7280',ls='--',lw=2,label='EFR limiting upper bound (1964, Euclidean)')
ax.plot(x,new,color='#17574d',lw=2.4,label='Sharp limit (sphere and Euclidean)')
p_old=brentq(lambda p:p+27/256*p**4-1,0,1)
p_new=1-np.exp(-1)
ax.axvline(1,color='#9ca3af',lw=.8,ls=':')
ax.plot([1,1],[p_old,p_new],'.',color='#374151',ms=7)
ax.annotate(f'{p_old:.3f}',(1,p_old),xytext=(-8,6),textcoords='offset points',ha='right',va='bottom',color='#374151')
ax.annotate(f'{p_new:.3f}',(1,p_new),xytext=(7,-12),textcoords='offset points',ha='left',va='top',color='#17574d')
ax.legend(loc='lower right',frameon=False,fontsize=8)
ax.set_xlabel('Total density $\\lambda$')
ax.set_ylabel('Covered proportion')
ax.set_xlim(0,2.1); ax.set_ylim(0,1.05);ax.set_xticks(np.arange(0,2.1,.5));ax.set_yticks(np.arange(0,1.01,.2))
ax.grid(axis='y',alpha=.15)
fig.savefig('figure-1.pdf',bbox_inches='tight');fig.savefig('figure-1.png',dpi=200,bbox_inches='tight')
