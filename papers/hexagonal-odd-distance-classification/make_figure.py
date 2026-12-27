from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'stix'})
fig,axs=plt.subplots(1,2,figsize=(6.1,3.0))
for ax,t,label in zip(axs,[1,2/3],[r'$t=1,\quad \chi_{\rm odd}=7$',r'$t=2/3,\quad \chi_{\rm odd}=8$']):
    a=1/t-1
    pts=[(-1,-a),(-a,-1),(1,-1),(1,a),(a,1),(-1,1)]
    # Bottom-left corner has x+y=-1/t, hence (-1,-a), (-a,-1).
    x,y=zip(*(pts+[pts[0]]));ax.fill(x,y,color='#e7efef');ax.plot(x,y,c='#264c4d',lw=1.6)
    ax.plot([-1,1,1,-1,-1],[-1,-1,1,1,-1],ls=':',lw=1,c='#999999',zorder=0)
    ax.axhline(0,color='#828282',lw=.7,zorder=0);ax.axvline(0,color='#828282',lw=.7,zorder=0)
    ax.set_xlim(-1.28,1.28);ax.set_ylim(-1.25,1.25);ax.set_aspect('equal')
    ax.set_xticks([-1,0,1]);ax.set_yticks([-1,1]);ax.set_xlabel('$x$');ax.set_ylabel('$y$',rotation=0,labelpad=9)
    ax.set_title(label,pad=6,fontsize=11)
    for s in ax.spines.values():s.set_visible(False)
    ax.tick_params(length=2,color='#666666',labelsize=9)
fig.subplots_adjust(left=.085,right=.97,bottom=.18,top=.88,wspace=.31)
fig.savefig(P/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Two hexagonal norms with different odd-distance chromatic numbers','CreationDate':None,'ModDate':None})
fig.savefig(P/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

