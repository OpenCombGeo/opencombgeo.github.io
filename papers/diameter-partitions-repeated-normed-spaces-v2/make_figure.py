"""Generate the illustrative polygon and piecewise-linear radial profile."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,
                    'axes.spines.top':False, 'axes.spines.right':False,
                    'pdf.fonttype':42,'axes.linewidth':.8})
ink='#21364b'; blue='#407bad'; rust='#b76243'; pale='#dae9f4'
fig,axes=plt.subplots(1,2,figsize=(8.8,3.8),gridspec_kw={'width_ratios':[1,1.35]})
ax=axes[0]
v=np.array([[.5,0],[.5,-.5],[0,-.5],[-.5,0],[-.5,.5],[0,.5],[.5,0]])
ax.fill(v[:,0],v[:,1],color=pale,alpha=.8)
ax.plot(*v.T,lw=2,color=ink)
for j in range(3):
    ray=v[j]/np.linalg.norm(v[j])
    ax.plot(*np.stack([-.78*ray,.78*ray]).T,ls='--',color=blue,lw=.9)
    ax.scatter(*v[j],s=28,c=ink,zorder=3)
    ax.scatter(*-v[j],s=28,c=ink,zorder=3)
    ax.annotate(r'$v_%d$'%([2,1,3][j]),v[j],xytext=[(6,5),(5,-13),(-22,-11)][j],
                textcoords='offset points',color=ink)
ax.set(xlim=(-.83,.83),ylim=(-.83,.83),aspect='equal',xlabel='$x$',ylabel='$y$',title='(a) Unit polygon and seam lines')
ax.set_xticks([]);ax.set_yticks([])
ax.annotate('$0$',(0,0),xytext=(-12,-11),textcoords='offset points',color=ink)
ax.annotate(r'$1/2$',(.5,0),xytext=(-15,-13),textcoords='offset points',ha='center',color=ink)
ax.annotate(r'$1/2$',(0,.5),xytext=(-6,5),textcoords='offset points',ha='right',color=ink)
ax.spines[['left','bottom']].set_position('zero')
ax.xaxis.set_label_coords(.96,.43); ax.yaxis.set_label_coords(.43,.97)
ax.yaxis.label.set_rotation(0)
ax=axes[1]
# Generic orthonormal frame, rotated against the x-axis by 30 degrees.
t=np.pi/6; theta=np.array([np.cos(t),np.sin(t)]); perp=np.array([-np.sin(t),np.cos(t)])
forms=np.array([[1.,0.],[0.,1.],[1.,1.]])
a=forms@theta; b=forms@perp
knots=-a/b; weights=abs(b)
s=np.linspace(min(knots)-.9,max(knots)+.9,1001)
u=np.sum(weights[:,None]*abs(s[None,:]-knots[:,None]),axis=0)
L=np.sum(weights[:,None]*(s[None,:]-knots[:,None]),axis=0)
ax.fill_between(s,abs(L),u,where=(u>=abs(L)),color=pale,label=r'$u(s)-|L(s)|$')
ax.plot(s,u,color=ink,lw=2,label=r'$u(s)$')
ax.plot(s,abs(L),ls='--',lw=1.5,color=rust,label=r'$|L(s)|$')
for j,k in enumerate(sorted(knots),1):
    ax.axvline(k,color=blue,linestyle=':',lw=.8)
    ax.text(k,-.27,r'$s_%d$'%j,ha='center',color=blue)
ax.set(ylim=(-.4,max(u)*1.12),xlabel='$s$',title='(b) Radial profile in a generic frame')
ax.legend(frameon=False,loc='upper center',ncol=2,fontsize=9)
fig.tight_layout(pad=1.2)
from pathlib import Path
out=Path(__file__).resolve().parent
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180)
