"""Schematic reflected quantile coupling, not a numerical certificate."""
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif'})
out=Path(__file__).resolve().parent
t=np.linspace(0,1,400)
A=lambda u: -.25+1.6*u+.3*u*u
B=lambda u: -1.05+1.45*u-.15*u*u
S=lambda u: (A(u)+B(u))/2
q=.58
fig,ax=plt.subplots(figsize=(6.3,3.2))
for F,c,ls,l in [(A,'#28577a','-','$A(t)$'),(B,'#986024','-','$B(t)$'),(S,'#333333','--','$S(t)$')]:
    ax.plot(t,F(t),color=c,ls=ls,lw=2)
    ax.scatter([q],[F(q)],color=c,zorder=4,s=28)
    ax.text(1.02,F(1),l,color=c,va='center',ha='left')
ax.axvline(q,color='#999999',lw=.8,ls=':')
for lo,hi in [(B(q),S(q)),(S(q),A(q))]:
    ax.annotate('',xy=(q+.055,hi-.025),xytext=(q+.055,lo+.025),arrowprops={'arrowstyle':'<->','color':'#555'})
    ax.text(q+.07,(lo+hi)/2,'$w(S)$',va='center',color='#555',fontsize=11)
ax.set(xlim=(0,1.15),ylim=(-1.2,1.85),xlabel='quantile level',xticks=[0,q,1],xticklabels=['0','$t$','1'],yticks=[])
ax.spines[['top','right']].set_visible(False)
fig.tight_layout()
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
