from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
from datetime import datetime, timezone

out=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
teal='#176664'; ochre='#b07536'; blue='#3d6c95'; ink='#233238'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.85),gridspec_kw={'width_ratios':[1,1.22]})
ax=axs[0]
# Schematic only: boundary sectors and radial connections from o.
def xy(t,r=1):
    return r*np.cos(t), .78*r*np.sin(t)
a=np.pi; b=0; u=.37; w=-.37; ap=-np.pi+.26
for start,end,col,label in [(u,ap+2*np.pi,teal,'$E_1$'),(ap,w,blue,'$E_2$'),(w,u,ochre,'$E_3$')]:
    tt=np.linspace(start,end,150); x,y=xy(tt)
    ax.fill(np.r_[0,x,0],np.r_[0,y,0],color=col,alpha=.12,lw=0)
    ax.plot(x,y,color=col,lw=2.8,solid_capstyle='round')
    mid=(start+end)/2; lx,ly=xy(mid,.58); ax.text(lx,ly,label,ha='center',va='center',color=col,fontsize=12)
for t in [u,w,ap]:
    x,y=xy(t); ax.plot([0,x],[0,y],color=ink,lw=.8,ls='--',alpha=.5)
ax.plot([-1,1],[0,0],color=ink,lw=1.2,ls=':')
for t,label,dx,dy in [(a,'$a$',-.14,.03),(b,'$b$',.12,.02),(u,'$u$',.10,.10),(w,'$w$',.10,-.13),(ap,"$a'$",-.09,-.13)]:
    x,y=xy(t); ax.plot(x,y,'o',color=ink,ms=3); ax.text(x+dx,y+dy,label,ha='center',va='center')
ax.plot(0,0,'o',ms=3,color=ink); ax.text(-.06,.07,'$o$',ha='right',va='bottom',color=ink)
ax.set(xlim=(-1.28,1.28),ylim=(-1.09,1.05),aspect='equal');ax.axis('off');ax.set_title('Boundary-arc covering',fontsize=11,pad=2)
ax=axs[1]
# Common values at nonintegral angles; distinct endpoint values.
for m in range(2,7):
    ax.plot([m,min(m+1,6.6)],[m+1,m+1],color='#8a9698',lw=2.0,solid_capstyle='butt',zorder=1)
    if m>=3:
        ax.scatter(m,m+1,s=43,facecolor=teal,edgecolor='white',linewidth=.65,zorder=3)
        ax.scatter(m,m,s=43,facecolor=ochre,edgecolor='white',linewidth=.65,zorder=3)
ax.scatter(2,3,s=34,color='#8a9698',zorder=3)
ax.set(xlim=(1.87,6.65),ylim=(2.65,7.35),xlabel=r'Cone angle $\alpha/\pi$',ylabel='Number of parts or colors')
ax.set_xticks(range(2,7)); ax.set_yticks(range(3,8)); ax.grid(alpha=.21,lw=.6)
legend=[Line2D([],[],color='#8a9698',lw=2,label='Common value off integers'),
        Line2D([],[],marker='o',color='none',markerfacecolor=teal,markeredgecolor=teal,markersize=5,label='Strict cover at integers'),
        Line2D([],[],marker='o',color='none',markerfacecolor=ochre,markeredgecolor=ochre,markersize=5,label='Ordinary coloring at integers')]
ax.legend(handles=legend,loc='upper left',frameon=False,fontsize=7.6,handlelength=1.5,borderaxespad=.3)
ax.set_title('Sharp cone bounds',fontsize=11,pad=6)
fig.subplots_adjust(left=.035,right=.98,top=.88,bottom=.18,wspace=.31)
meta={'Title':'Diameter partitions of Euclidean cones and Hadamard surfaces','Creator':'OpenCombGeo','CreationDate':datetime(2026,12,26,tzinfo=timezone.utc),'ModDate':datetime(2026,12,26,tzinfo=timezone.utc)}
fig.savefig(out/'figure-1.pdf',metadata=meta)
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Title':meta['Title'],'Software':'Matplotlib'})
plt.close(fig)
