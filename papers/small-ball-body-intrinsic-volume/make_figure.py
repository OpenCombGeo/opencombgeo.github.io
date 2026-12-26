from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FixedLocator

p = Path(__file__).resolve().parent
matplotlib.rcParams.update({
    'font.family': 'DejaVu Serif', 'font.size': 8.8,
    'axes.spines.top': False, 'axes.spines.right': False,
    'pdf.fonttype': 42, 'axes.labelsize': 9,
    'figure.dpi': 200, 'savefig.dpi': 220
})
blue = '#20678b'
gold = '#d98231'
gray = '#747c83'
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.1, 2.45),
                             gridspec_kw={'width_ratios': [1,1.08]})
fig.subplots_adjust(left=.125, right=.985, bottom=.22, top=.86, wspace=.37)
a=.70
b=np.sqrt(1-a*a)
x=np.linspace(-a,a,500)
u=np.sqrt(1-x*x)-b
ax.fill_between(x,-u,u,color=blue,alpha=.16)
ax.plot(x,u,color=blue,lw=1.6)
ax.plot(x,-u,color=blue,lw=1.6)
ax.plot([-a,a],[0,0],color=gray,lw=1.0,ls='--')
x0=.36
u0=np.sqrt(1-x0*x0)-b
ax.plot([x0,x0],[0,u0],color=gold,lw=2.2)
ax.scatter([-a,a],[0,0],color=blue,s=9,zorder=3)
ax.annotate(r'$u_a(x_0)$',xy=(x0,.5*u0),xytext=(.43,.30),
            arrowprops=dict(arrowstyle='->',lw=.7,color=gold),color='#84501d')
ax.text(-.58,.255,r'$H_a$',color=blue)
ax.set(xlim=(-.82,.82), ylim=(-.40,.41), xlabel=r'Disk direction $x$', ylabel=r'Perpendicular $w$')
ax.xaxis.set_major_locator(FixedLocator([-a,0,a]))
ax.set_xticklabels([r'$-a$','0',r'$a$'])
ax.set_yticks([-0.25,0,.25])
ax.set_aspect('equal',adjustable='box')
ax.set_title('(a) Meridional section',loc='left',pad=5,fontsize=9.4)

s=np.linspace(-1,1,501)
for a, col, ls in [(.70,blue,'-'),(.35,gold,'-')]:
    f=(1-s*s)/(np.sqrt(1-a*a*s*s)+np.sqrt(1-a*a))
    bx.plot(s,f,color=col,lw=1.4,ls=ls,label=fr'$a={a:.2f}$')
bx.plot(s,(1-s*s)/2,color='black',lw=1.25,ls='--',
        label=r'Limit $(1-s^2)/2$')
bx.set(xlim=(-1.04,1.04),ylim=(0,.63), xlabel=r'$s=x/a$', ylabel=r'$u_a(as)/a^2$')
bx.set_xticks([-1,-.5,0,.5,1])
bx.set_yticks([0,.2,.4,.6])
bx.legend(loc='lower center',bbox_to_anchor=(.50,.11),frameon=False,fontsize=7.6,labelspacing=.27,handlelength=2.2)
bx.set_title('(b) Rescaled fiber radii',loc='left',pad=5,fontsize=9.4)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},facecolor='white')
fig.savefig(p/'figure-1.png',facecolor='white')
