"""Illustrate the formal layers at r=2. This evaluation is not the certificate."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from verify import gadget
X=gadget(2)
keys=sorted({k for k,t in X})
assert len(X)==22 and len(keys)==7
navy='#253b54';teal='#08786e';rust='#aa4325'
fig,ax=plt.subplots(figsize=(8,3.54))
fig.subplots_adjust(left=.085,right=.98,top=.95,bottom=.105)
for i,k in enumerate(keys):
    ax.plot([i,i],[-6.3,6.3],color='#e0e7e9',lw=1,zorder=1)
    ys=[float(t) for j,t in X if j==k]
    ax.scatter([i]*len(ys),ys,s=32,color=teal if k<0 else navy,zorder=3)
ax.plot([-.4,6.4],[0,0],color='#98a8b7',ls='--',linewidth=.75)
ax.scatter([4],[.75],s=42,color=rust,zorder=4)
ax.annotate(r'$(1,t_0)$',(4,.75),xytext=(4.24,3.75),ha='left',color=rust,
            fontsize=12,arrowprops=dict(arrowstyle='-',color=rust,shrinkB=5))
ax.set(xticks=range(7),xticklabels=['$'+str(k)+'$' for k in keys],
       yticks=list(range(-6,7,2)),xlim=(-.48,6.45),ylim=(-6.55,6.55))
ax.set_ylabel('$t$',rotation=0,labelpad=11,fontsize=13,color=navy)
ax.text(-.58,-7.56,'$k$',ha='center',color=navy,fontsize=13,clip_on=False)
for sp in ax.spines.values():sp.set_visible(False)
ax.tick_params(length=0,colors=navy,labelsize=11)
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=180)
