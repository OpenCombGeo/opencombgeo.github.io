"""Generate the complete-profile figure directly from the formulas in the note."""
from pathlib import Path
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import FormatStrFormatter

q,L=0.25,0.5
end=1/np.sqrt(2)
blue='#1e575f'
ochre='#aa5c28'
teal='#50847c'

def parameters(t):
    w=np.sqrt(t*t-L*L)
    delta=L-w
    b=w/2
    C=q+b
    c=q-delta*np.abs(q/delta-np.rint(q/delta))
    return w,delta,b,C,c,t/2

def maximum(t):
    _,_,_,C,c,r=parameters(t)
    z=np.minimum(c,C-c)
    P=(r*r*(np.pi/4-np.arcsin(z/r))
       -z*(np.sqrt(r*r-z*z)-z))
    return 8*z*(C-z)+4*P

def graph(t,X):
    w,delta,b,C,c,r=parameters(t)
    g=lambda u:np.sqrt(np.maximum(r*r-u*u,0))
    f=g if 2*c<=C else lambda u:C-g(C-u)
    k=np.floor((X-b)/delta)
    u=X-k*delta
    return np.where(u<=q,f(u)-k*delta,w-f(L-u)-k*delta)

plt.rcParams.update({'font.size':10,'axes.spines.top':False,
                     'axes.spines.right':False,'svg.fonttype':'none',
                     'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.8,3.8),layout='constrained')
ax=axs[0]
t=np.linspace(.44,.5,301)
ax.plot(t,np.pi*t*t/4,color=blue,lw=2)
t=np.linspace(.5000000001,end-1e-10,8001)
ax.plot(t,maximum(t),color=blue,lw=2)
for n in range(1,4):
    w=L-1/(2*n+1)
    t=np.hypot(L,w)
    A=maximum(t)
    ax.scatter(t,A,c=ochre,s=19,zorder=3)
    ax.text(t+.004,A-.028,rf'$\tau_{n}$',color=ochre,fontsize=9)
ax.plot([end,end],[.5,1],color='.65',lw=1,ls=':')
ax.scatter([end],[.5],facecolors='white',edgecolors=blue,zorder=5,s=39)
ax.scatter([end],[1],color=blue,s=35,zorder=5)
ax.set(xlim=(.439,.725),ylim=(.12,1.05),xlabel='Diameter bound',ylabel='Maximum area',
       title='A. Exact area and its first switches')
ax.set_xticks([.45,.5,.55,.60,.65,.7])
ax.set_yticks([.2,.35,.5,.75,1])
ax.yaxis.set_major_formatter(FormatStrFormatter('%g'))
ax=axs[1]
X=np.linspace(0,L,3001)
for t,color in zip((.52,.625,.695),(blue,ochre,teal)):
    F=graph(t,X); good=F>=-1e-12
    ax.plot(X[good],F[good],color=color,lw=2,label=rf'$\tau={t:g}$')
ax.axvline(q,color='.75',lw=.8,ls=':')
ax.axhline(q,color='.75',lw=.8,ls=':')
ax.set(xlim=(0,.51),ylim=(0,.51),xlabel='$x$',ylabel='$F(x)$',
       title='B. Attaining profiles',aspect='equal')
ax.legend(frameon=False,loc='upper right',fontsize=9)
for a in axs:
    a.grid(True,color='.93',lw=.55)
    a.set_axisbelow(True)
for suffix in ('pdf','svg'):
    fig.savefig(Path(__file__).with_name('torus-complete-profile.'+suffix))
