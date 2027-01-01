"""Oriented segments and a three-edge multipartite route."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,axes=plt.subplots(1,2,figsize=(8.6,2.58))
fig.subplots_adjust(left=0,right=1,bottom=0,top=1,wspace=0)
ink='#142f4b'; gray='#687887'; blue='#165ea4'; red='#b23025'
def line(a,b,dashed=False):
    ax.plot(*zip(a,b),color=gray if dashed else ink,lw=1.5 if dashed else 2,ls=(0,(4,2)) if dashed else '-',solid_capstyle='round')
def label(x,y,t,c):
    ax.text(x,y,'$'+t+'$',fontsize=14,ha='center',va='center',color=c)
for ax in axes:
    ax.set(xlim=(0,10),ylim=(0,6),aspect='equal')
    ax.axis('off')
ax=axes[0]
for a,b in [((9,1),(9,2)),((6,5),(4,5)),((1,2),(1,1))]:
    line(a,b,True)
for a,b in [((1,1),(9,1)),((9,2),(6,5)),((4,5),(1,2))]:
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',mutation_scale=16,color=blue,lw=2,shrinkA=0,shrinkB=0))
label(5,.46,'D',blue)
label(5,5.55,'g',gray)
label(8.15,3.98,r'\ell_1',blue)
label(1.85,3.98,r'\ell_2',blue)
ax=axes[1]
x,p,z,y=(2,5),(2,1),(8,4),(8,.8)
line(x,y,True)
line(x,z);line(z,p);line(p,y)
for (u,v),name in zip([x,p,z,y],'xpzy'):
    color = red if u==2 else blue
    ax.scatter(u,v,s=54,color=color,zorder=6)
    label(u+(-.54 if u==2 else .54),v,name,color)
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=200)
