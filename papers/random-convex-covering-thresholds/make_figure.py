"""Illustrate the exact limiting Poisson multiplicity curves; no proof depends on numerical plotting."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import brentq
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
cs=np.linspace(.09,3,420)
def J(s,c):return c if s==0 else s*np.log(s/c)-s+c
hi=np.array([brentq(lambda s:J(s,c)-1,c,5*c+10) for c in cs]);lo=np.array([brentq(lambda s:J(s,c)-1,0,c) if c>1 else 0 for c in cs])
fig,ax=plt.subplots(figsize=(6,3.55))
ax.fill_between(cs,lo,hi,color='#e7f2ef',alpha=.9,label='Range of counts')
ax.plot(cs,hi,color='#075d56',lw=2.1,label=r'$s_+(c)$');ax.plot(cs,lo,color='#bd7627',lw=1.8,label=r'$s_-(c)$');ax.plot(cs,cs,color='#526573',ls='--',lw=1.1,label='Mean $c$')
ax.axvline(1,lw=.9,color='#677b80',ls=':');ax.scatter([1],[np.e],zorder=4,color='#075d56',s=24);ax.annotate(r'$s_+(1)=e$',xy=(1,np.e),xytext=(1.34,2.25),arrowprops={'arrowstyle':'-','color':'#677b80'},color='#075d56');ax.text(.93,.13,'Covering threshold',rotation=90,color='#526573',ha='right',va='bottom',fontsize=8.5)
ax.set(xlim=(0,3.05),ylim=(-.06,5.9),xlabel=r'Mean density / $a$',ylabel=r'Multiplicity / $a$');ax.legend(loc='upper left',frameon=False,ncols=1);ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',color='#d2dfdb',lw=.6);fig.tight_layout();fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05);plt.close(fig)
