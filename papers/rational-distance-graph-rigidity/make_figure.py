"""Regenerate the schematic; no computational proof is used."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
fig, ax=plt.subplots(figsize=(6.1,1.8))
a='#205b75'; b='#9c6841'
for k in range(5):
    ax.plot([k,k],[0,.8],color=b,lw=1.2,zorder=1)
    ax.scatter([k,k],[0,.8],color=a,s=22,zorder=3)
ax.plot([0,4],[0,0],color=a,lw=1.6)
ax.plot([0,4],[.8,.8],color=a,lw=1.6)
ax.plot([-.35,0],[0,0],color=a,ls=':',lw=1.4)
ax.plot([4,4.35],[0,0],color=a,ls=':',lw=1.4)
ax.plot([-.35,0],[.8,.8],color=a,ls=':',lw=1.4)
ax.plot([4,4.35],[.8,.8],color=a,ls=':',lw=1.4)
ax.text(-.09,-.13,r'$x$',ha='center',va='top',fontsize=11)
ax.text(-.09,.93,r'$x+v$',ha='center',va='bottom',fontsize=11)
ax.text(2,-.12,r'$x+ku$',ha='center',va='top',fontsize=11)
ax.text(2,.93,r'$x+ku+v$',ha='center',va='bottom',fontsize=11)
ax.text(4.10,.4,r'$v$',color=b,ha='left',va='center',fontsize=11)
ax.annotate('',xy=(4.0,-.27),xytext=(3.0,-.27),arrowprops=dict(arrowstyle='->',color=a,lw=1.1))
ax.text(3.5,-.35,r'$u$',ha='center',va='top',fontsize=11,color=a)
ax.set(xlim=(-.55,4.55),ylim=(-.53,1.16)); ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
