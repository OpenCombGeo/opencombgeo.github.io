"""Two explicit shifted-family paths and a common near-maximum witness."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
navy='#253b54';teal='#08786e';rust='#aa4325'
# Decreasing order of steps is not required within a word.
X={1,2,3,5,6,7,8,10,11,12,13,18,23,28,32}
Y={1,2,4,5,6,8,10,11,13,14,15,16,20,25,30}
assert len(X)==len(Y)==15 and len(X&Y)>=7
i=np.arange(35)
hx,hy=[np.array([2*sum(j<=t for j in word)-t for t in i]) for word in (X,Y)]
assert hx[14]+hy[14]==14
fig,ax=plt.subplots(figsize=(8,3.8))
fig.subplots_adjust(left=.085,bottom=.15,right=.98,top=.9)
ax.spines[['top','right']].set_visible(False)
for k in ('left','bottom'):ax.spines[k].set_color('#90a5bb')
ax.tick_params(colors=navy)
ax.axhline(0,color='#a3afbf',lw=.8)
for h,color,offset,style,name in [(hx,teal,11.4,'-','$h_X$'),(hy,rust,10.2,'--','$h_Y$')]:
    a=np.where(h>=max(h)-3)[0]
    assert 14 in a
    ax.plot([a.min(),a.max()],[offset,offset],lw=3,color=color,solid_capstyle='butt')
    ax.text(a.min()-.55,offset,name,ha='right',va='center',color=color,fontsize=11)
    ax.plot(i,h,style,color=color,lw=1.6)
    ax.scatter(14,h[14],color=color,s=32,zorder=4)
ax.plot([14,14],[-4.5,12],color=navy,ls=':',lw=1)
ax.text(14,12.4,'$i=14$',ha='center',va='bottom',color=navy,fontsize=11)
ax.set(xlim=(0,34),ylim=(-4.6,12.6),xticks=[0,5,10,14,20,25,30,34],yticks=range(-4,10,2))
ax.set_xlabel('Prefix length',color=navy,fontsize=11)
ax.set_ylabel('Height',color=navy,fontsize=11)
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=180)
