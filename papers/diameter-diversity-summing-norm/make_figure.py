from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

p=Path(__file__).resolve().parent
plt.rcParams.update({
 'font.family':'DejaVu Serif', 'font.size':10,
 'mathtext.fontset':'dejavuserif', 'pdf.fonttype':42,
})
fig,ax=plt.subplots(figsize=(6.55,3.10))
colors=['#116d69','#36688d','#a95627','#66568c']
styles=['-','--','-.',':']
markers=['o','s','^','D']
dims=list(range(1,65))
def constant(d,s):
    return math.exp((0.5*math.log(math.pi)+math.lgamma((d+s)/2)
                     -math.lgamma(d/2)-math.lgamma((s+1)/2))/s)
for s,c,ls,m in zip((1,2,4,8),colors,styles,markers):
    vals=[constant(d,s) for d in dims]
    ax.plot(dims,vals,color=c,linestyle=ls,lw=1.6,marker=m,
            markersize=3.7,markevery=8,label=rf'$s={s}$')
ax.set_xlabel(r'Dimension $d$')
ax.set_ylabel(r'Exact distortion $C_s(\ell_2^d)$')
ax.set_xlim(1,64)
ax.set_ylim(0.7,10.35)
ax.set_xticks([1,8,16,24,32,40,48,56,64])
ax.grid(axis='y',color='#d9dfe1',linewidth=.65)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(frameon=False, loc='upper left', ncol=2, columnspacing=1.2)
fig.tight_layout(pad=.5)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
