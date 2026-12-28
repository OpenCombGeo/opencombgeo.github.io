"""Draw two-coordinate sections of the protected reserve and volume correction."""
from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','pdf.fonttype':42})
p=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(8.5,3.8))
a=1.0; h=.12 # satisfies the protected gap restriction h<a/8
left='#d7eee9'; right='#f3e5d4'; teal='#23756b'; amber='#a15d2c'; dark='#34444c'
for ax in axs:
    ax.set_xlim(-1.6,1.6); ax.set_ylim(-1.38,1.38); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((-1,-1),2,2,fill=False,edgecolor=dark,lw=1.3,zorder=6))
    ax.add_patch(Rectangle((-1,-1),1-h,2,facecolor=left,edgecolor=teal,lw=1.1))
    ax.add_patch(Rectangle((h,-1),1-h,2,facecolor=right,edgecolor=amber,lw=1.1))
    for sign in (-1,1):
        zlo=1-2*h if sign>0 else -1
        ax.add_patch(Rectangle((-h,zlo),2*h,2*h,facecolor='#e0e0e0',edgecolor='#849198',linewidth=.65,hatch='///',zorder=3))
    ax.plot([0,0],[-1+2*h,1-2*h],color=dark,ls='--',lw=1,zorder=5)
    ax.add_patch(Rectangle((-h/2,-.5),h,1,fill=False,edgecolor='#9a3559',lw=1.7,zorder=8))
    ax.plot([-1,-1.47],[0,0],color=teal,lw=2.2); ax.plot([1,1.47],[0,0],color=amber,lw=2.2)
    ax.plot([-1.47],[0],marker='o',ms=3,color=teal); ax.plot([1.47],[0],marker='o',ms=3,color=amber)
    ax.text(-.58,.22,r'$R_e^-$',ha='center',va='center',fontsize=15,color=teal)
    ax.text(.58,.22,r'$R_e^+$',ha='center',va='center',fontsize=15,color=amber)
    ax.text(-.58,-.16,'label $i$',ha='center',fontsize=10,color=teal)
    ax.text(.58,-.16,'label $j$',ha='center',fontsize=10,color=amber)
    ax.text(-1.23,-.13,'lead',ha='center',fontsize=8,color=teal); ax.text(1.23,-.13,'lead',ha='center',fontsize=8,color=amber)
    for x,label in [(-1,'$-a$'),(-h,'$-h$'),(h,'$h$'),(1,'$a$')]:
        ax.plot([x,x],[-1,-1.05],color=dark,lw=.8); ax.text(x,-1.13,label,ha='center',va='top',fontsize=10)
    ax.text(0,-1.27,r'$t$',ha='center',fontsize=11,color=dark)
axs[0].set_title('Protected gap',fontweight='semibold',fontsize=12,color=dark,pad=3)
axs[0].annotate('lateral strip',xy=(0,.88),xytext=(-.63,1.18),fontsize=9,ha='center',arrowprops=dict(arrowstyle='-',color=dark,lw=.8))
axs[0].annotate(r'$B_e$',xy=(h/2,.47),xytext=(.47,.69),fontsize=11,ha='center',color='#9a3559',arrowprops=dict(arrowstyle='-',color='#9a3559',lw=.8))
axs[1].set_title('Local volume transfer',fontweight='semibold',fontsize=12,color=dark,pad=3)
z=np.linspace(-.5,.5,301); psi=1-2*np.abs(z); s=.030
axs[1].fill_betweenx(z,0,s*psi,color='#c4e5db',zorder=7)
axs[1].plot(s*psi,z,color=teal,lw=1.9,zorder=9)
axs[1].annotate(r'$t=s\psi(z)$',xy=(s,.03),xytext=(.52,.68),fontsize=11,color=teal,ha='center',arrowprops=dict(arrowstyle='-',color=teal,lw=.8))
axs[1].annotate('shift inside the box',xy=(.025,-.18),xytext=(.59,-.60),fontsize=8.5,color=dark,ha='center',arrowprops=dict(arrowstyle='-',color=dark,lw=.8))
fig.subplots_adjust(left=.01,right=.99,top=.89,bottom=.07,wspace=.02)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
