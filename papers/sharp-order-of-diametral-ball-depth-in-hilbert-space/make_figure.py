"""Reproduce the two explanatory diagrams; no empirical data or search is used."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','pdf.fonttype':42,'font.size':9})
teal='#005858'; orange='#a54f25'; dark='#202628'; muted='#666e73'; gray='#bdc5c6'
fig,axs=plt.subplots(1,2,figsize=(8.25,2.4),gridspec_kw={'width_ratios':[1.05,1]},constrained_layout=True)
ax=axs[0]
ax.set_title('(a) Three pair projections',loc='left',fontsize=11,fontweight='semibold',pad=5)
# b_i=1, b_j=-.8, b_l=-.35.  Their three sums occur in the triangle identity.
items=[(2,.20,r'$s_i+s_j$'),(1,.65,r'$s_i+s_\ell$'),(0,-1.15,r'$s_j+s_\ell$')]
ax.axvspan(-2/3,2/3,color='#e8f1ef',alpha=.9)
for a in (-2/3,2/3): ax.axvline(a,color=teal,linewidth=.8,linestyle=(0,(3,3)))
ax.axvline(0,color=muted,linewidth=.8)
for y,val,lab in items:
    color=orange if abs(val)>=2/3 else teal
    ax.annotate('',xy=(val,y),xytext=(0,y),arrowprops={'arrowstyle':'-|>','color':color,'linewidth':2.0,'shrinkB':1,'shrinkA':0})
ax.set(yticks=[y for y,_,_ in items],yticklabels=[a for _,_,a in items],xticks=[-2/3,0,2/3],xticklabels=[r'$-2/3$','$0$',r'$2/3$'],xlim=(-1.28,1.10),ylim=(-.37,2.45),xlabel=r'Projected length, normalized by $s_i=1$')
ax.tick_params(axis='y',length=0,pad=3)
ax=axs[1]
ax.set_title('(b) The row-mass exponent',loc='left',fontsize=11,fontweight='semibold',pad=5)
levels=list(range(7));expo=[2*(1-2**(-i)) for i in levels]
ax.axhline(2,color=orange,lw=1,ls=(0,(3,3)));ax.plot(levels,expo,'o-',color=teal,lw=1.5,ms=4,markerfacecolor='white')
ax.set(xlim=(-.28,6.20),ylim=(-.1,2.28),xticks=[0,1,2,3,4,5,6],yticks=[0,1,2],xlabel=r'Iteration $j$',ylabel=r'Exponent $2(1-2^{-j})$')
for a in axs:
    a.spines[['top','right']].set_visible(False)
    a.spines[['bottom','left']].set_color(gray)
    a.tick_params(axis='both',color=gray,labelcolor=dark)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')
