from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.right':False,'axes.spines.top':False, 'pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1,1.8]},constrained_layout=True)
teal='#005d62'; ink='#233745';gold='#916017'
s=np.linspace(0,1,601);q=np.where(s<=.5,2*s*s,1-2*(1-s)**2)
ax.plot(s,s,':',lw=1,color='#858585');ax.plot(s,q,lw=2.1,color=teal);ax.scatter([.5],[.5],s=15,color=ink,zorder=3)
ax.set(xlim=(0,1),ylim=(0,1),xticks=[0,.5,1],yticks=[0,.5,1],xlabel='Hilbert layer value  $s$',ylabel='Rounded value  $Q(s)$');ax.set_aspect('equal')
r=np.arange(2,17);lo=.5+1/(10*r);hi=.5+.5/r;asym=2**(1/r-1)
bx.fill_between(r,lo,hi,color='#e8f4f2')
bx.plot(r,hi,color=teal,lw=1.6,marker='o',ms=2.6,label='Upper, all class sizes')
bx.plot(r,asym,color=gold,lw=1.5,ls='--',label='Lower, large class-size limit')
bx.plot(r,lo,color=ink,lw=1.4,marker='s',ms=2.2,label='Lower, class size at least four')
bx.axhline(.5,ls=':',lw=.85,color='#666');bx.set(xlim=(1.9,16.3),ylim=(.49,.77),xticks=[2,4,8,12,16],yticks=[.5,.6,.7],xlabel='Number of colors  $r$',ylabel='Inter-color radius')
bx.legend(frameon=False,fontsize=7.5,loc='upper right',handlelength=2.1)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Scalar rounding and inter-color radius bounds','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180)
