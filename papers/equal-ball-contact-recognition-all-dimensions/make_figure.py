"""Reproduce the two schematic projections of the common comb construction."""
from datetime import datetime, timezone
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
root=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(8,3.55))
fig.subplots_adjust(left=.05,right=.96,bottom=.07,top=.88,wspace=.16)
teal='#28796e'; dark='#183f3b'; gray='#87999a'; rust='#b77937'
ax=axs[0]
o=np.array([.3,.3]); N=np.array([.95,1.3]); P=np.array([1.25,-.28]); beta=np.array([0.,2.6])
pts=np.array([o,o+N,o+N+P,o+beta+P,o+beta])
for n,(x,y) in enumerate(zip(pts[:-1],pts[1:]),1):
    for q in np.linspace(0,1,7):
        a=(1-q)*x+q*y
        ax.plot(*a,'o',ms=3,color=teal,zorder=3)
    ax.annotate('',xy=y,xytext=x,arrowprops=dict(arrowstyle='->',lw=1.6,color=teal))
    off=[(-.18,.05),(.05,-.2),(.18,.06),(.02,.15)][n-1]
    a=(x+y)/2+off
    ax.text(*a,rf'$L_{n}$',color=dark,ha='center',va='center',fontsize=12)
ax.plot([-.04,2.7],[.3,.3],ls='--',lw=.8,color=gray)
ax.text(-.09,.3,r'$h$',ha='right',va='center',fontsize=12)
ax.annotate('',xy=o+beta,xytext=o,arrowprops=dict(arrowstyle='->',linestyle='--',lw=1.1,color=rust))
ax.text(.15,1.56,r'$\beta$',color=rust,ha='right',va='center',fontsize=13)
ax.text(o[0]-.05,o[1]-.14,r'$0$',ha='center',va='top',fontsize=11)
ax.text(*(o+beta+[-.05,.14]),r'$\beta$',ha='center',va='bottom',fontsize=11)
ax.set_title('(a) Normal tooth',fontsize=13)
ax.set_xlim(-.35,2.85);ax.set_ylim(-.12,3.25);ax.set_aspect('equal');ax.axis('off')
ax=axs[1]
L,R=-.3,4.3; H=1.6
ax.plot([L,L,R,R],[0,H,H,0],lw=2,color=dark)
for x,y in list(zip(np.full(6,L),np.linspace(0,H,6)))+list(zip(np.linspace(L,R,15),np.full(15,H)))+list(zip(np.full(6,R),np.linspace(0,H,6))):
    ax.plot(x,y,'o',color=dark,ms=3.0)
ax.plot([L,R],[0,0],color=teal,lw=2)
ax.scatter(np.linspace(L,R,18),np.zeros(18),color=teal,s=12,zorder=3)
for i,x in enumerate([.35,1.45,2.55,3.65]):
    ax.plot(x,0,'o',ms=7,markeredgecolor=rust,markerfacecolor='white',markeredgewidth=1.6,zorder=4)
    ax.text(x,-.2,'$'+str(i)+r'\alpha$',ha='center',va='top',fontsize=10,color=rust)
ax.annotate('',xy=(4.4,-.55),xytext=(3.5,-.55),arrowprops=dict(arrowstyle='->',color=gray,lw=1))
ax.text(4.5,-.55,r'$t$',ha='left',va='center',fontsize=11,color=gray)
ax.annotate('',xy=(L-.25,1.42),xytext=(L-.25,.55),arrowprops=dict(arrowstyle='->',color=gray,lw=1))
ax.text(L-.25,1.52,r'$s$',ha='center',va='bottom',fontsize=11,color=gray)
ax.text(2,H+.16,r'$U$',ha='center',fontsize=12,color=dark)
ax.text(2,.17,r'$V$',ha='center',fontsize=12,color=teal)
ax.set_xlim(-.8,4.75);ax.set_ylim(-.72,2.12);ax.set_aspect('equal');ax.axis('off');ax.set_title('(b) Bar in $h$',fontsize=13)
date=datetime(2026,12,30,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
