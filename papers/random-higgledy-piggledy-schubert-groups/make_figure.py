from fractions import Fraction
from math import factorial, exp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'mathtext.fontset':'stix'})
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,2.7),gridspec_kw={'width_ratios':[1,1.3]})
teal='#176d6b'; grey='#536477'; gold='#b98026'
a.scatter([-2,-1],[0,0],s=28,c=teal,zorder=3)
a.scatter([1,2],[1,1],s=28,c=teal,zorder=3)
a.plot([-2,-1],[0,0],c=teal)
a.plot([1,2],[1,1],c=teal)
a.plot([0,0],[.2,.5],c=gold,lw=2,ls='--')
a.text(.08,.31,r'$[1/C,1/2]$',color=gold,fontsize=9,va='center')
a.scatter([0],[44/120],color=teal,s=28,zorder=4)
a.set(xlim=(-2.45,2.45),ylim=(-.07,1.07),xticks=[-2,-1,0,1,2],xticklabels=[r'$D-2$',r'$D-1$',r'$D$',r'$D+1$',r'$D+2$'],yticks=[0,.5,1],xlabel='Number of subspaces',ylabel='No-transversal probability')
a.set_title('Transition: degree five')
cs=list(range(2,13))
vals=[float(sum((Fraction((-1)**j,factorial(j)) for j in range(c+1)),Fraction(0))) for c in cs]
b.plot(cs,vals,marker='o',ms=3,c=teal,label='Derangement probability')
b.axhline(exp(-1),c=grey,ls=':',label=r'$e^{-1}$')
b.plot(cs,[1/c for c in cs],c=gold,ls='--',label='All-characteristic lower bound')
b.set(xlim=(1.65,12.35),ylim=(0,.54),xticks=[2,4,6,8,10,12],xlabel='Degree',ylabel='Critical probability')
b.set_title('Critical law')
b.legend(loc='lower right',fontsize=7.1,frameon=True,facecolor='white',framealpha=1,edgecolor='none')
for ax in (a,b):
  ax.spines[['top','right']].set_visible(False)
  ax.grid(axis='y',alpha=.15)
fig.tight_layout(pad=1)
fig.savefig('figure-1.pdf',bbox_inches='tight')
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight')
