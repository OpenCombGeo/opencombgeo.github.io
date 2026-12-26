"""Illustrate the two central projection charts; no numerical proof is used."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.52),constrained_layout=True)
teal='#145c52'
for ax,sigma,title in zip(axs,[1,-1],['Sphere','Hyperboloid']):
    theta=np.linspace(-.73,.73,500)
    xx=np.sin(theta) if sigma==1 else np.sinh(theta)
    yy=np.cos(theta) if sigma==1 else np.cosh(theta)
    ax.plot(xx,yy,color='#92aaa6',lw=1.6)
    ax.plot([-0.78,0.78],[1,1],color='#8a9694',lw=1,ls='--')
    endpoints=np.array([-0.39,.51])
    line=np.linspace(*endpoints,150)
    den=np.sqrt(1+sigma*line*line)
    ax.plot(line,[1]*len(line),color='#ad7950',lw=3,solid_capstyle='round',zorder=4)
    ax.plot(line/den,1/den,color=teal,lw=3,solid_capstyle='round',zorder=5)
    for x,name in zip(endpoints,['x','y']):
        d=np.sqrt(1+sigma*x*x)
        ax.plot([0,1.07*x/min(1,d)],[0,1.07/min(1,d)],':',color='#758380',lw=.8)
        ax.plot(x,1,'o',ms=4,color='#ad7950',zorder=6)
        ax.plot(x/d,1/d,'o',ms=4,color=teal,zorder=6)
        if sigma==1:
            ax.annotate(r'$\epsilon '+name+'$',(x,1),xytext=(0,8),textcoords='offset points',ha='center',color='#704a31')
            ax.annotate(r'$F('+name+')$',(x/d,1/d),xytext=(0,-13),textcoords='offset points',ha='center',color=teal)
        else:
            ax.annotate(r'$\epsilon '+name+'$',(x,1),xytext=(0,-14),textcoords='offset points',ha='center',color='#704a31')
            ax.annotate(r'$F('+name+')$',(x/d,1/d),xytext=(0,8),textcoords='offset points',ha='center',color=teal)
    ax.plot(0,0,'o',ms=3,color='#445853')
    ax.text(.03,.012,'0',fontsize=8,color='#445853')
    ax.text(.78,1.02,r'$a=1$',fontsize=8,ha='right',color='#758380')
    ax.set_xlim(-.87,.87); ax.set_ylim(-.085,1.40);ax.set_aspect('equal')
    ax.set_title(title,fontsize=11,color='#23343b',pad=1)
    ax.axis('off')
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'Matplotlib'})
