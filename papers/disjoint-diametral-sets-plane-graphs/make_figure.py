import os
os.environ['SOURCE_DATE_EPOCH']='1798416000'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'dejavuserif'})
fig,axes=plt.subplots(1,2,figsize=(8.0,3.55),layout='constrained')
term=np.array([(i,0.) for i in range(1,7)])
A=np.array([0.,2.]); B=np.array([0.,-2.])
grey='#55636a'; red='#b23c31'; blue='#286c54'
def seg(a,x,y,c=grey,lw=1.15,**kw):
    a.plot([x[0],y[0]],[x[1],y[1]],color=c,lw=lw,solid_capstyle='round',**kw)
def dots(ax,p,c=grey,s=14,**kw):
    p=np.asarray(p); ax.scatter(p[:,0],p[:,1],s=s,c=c,zorder=6,**kw)
ax=axes[0]
for q in term:
    seg(ax,A,q);seg(ax,B,q)
for i in range(0,6,2):seg(ax,term[i],term[i+1],red,2.4)
dots(ax,[A,B],s=25);dots(ax,term)
ax.text(-.06,2.1,'$A$',ha='right',va='center')
ax.text(-.06,-2.14,'$B$',ha='right',va='center')
for j,(x,y) in enumerate(term):
    ax.text(x, -.21 if j%2==0 else .19, ('a' if j%2==0 else 'b')+r'$_'+str(j//2+1)+'$',ha='center',va='center',color='#283239',bbox={'fc':'white','ec':'none','pad':.4})
ax.set_title('(a) Weighted core',fontsize=11)
ax=axes[1]
def ports(H):
    v=term-H
    return H+.83*v/np.linalg.norm(v,axis=1)[:,None]
pa,pb=ports(A),ports(B)
for i,q in enumerate(term):
    seg(ax,pa[i],q);seg(ax,pb[i],q)
for j in range(5):seg(ax,pa[j],pa[j+1],blue,1.8);seg(ax,pb[j],pb[j+1],blue,1.8)
dots(ax,pa,blue,7);dots(ax,pb,blue,7)
P=[]
for i in range(0,6,2):
    qa,qb=term[i],term[i+1]
    a=qa+np.array([.32,0]);b=qb-np.array([.32,0])
    P.extend((a,b));seg(ax,qa,a);seg(ax,b,qb)
    seg(ax,a,b,red,2)
    # schematic tiny tails in the unobstructed triangles adjacent to the match
    la=a+np.array([0,.17]);lb=b+np.array([-.21,-.10])
    seg(ax,a,la,red,2);seg(ax,b,lb,red,2)
    dots(ax,[la,lb],red,18)
dots(ax,term,s=13);dots(ax,P,red,13)
bounds=[(-.65,-2.35),(6.36,-2.35),(6.36,2.35),(-.65,2.35)]
for i in range(4):seg(ax,bounds[i],bounds[(i+1)%4],grey,1.0,linestyle='--')
top=(pa[-1][0],2.35);seg(ax,pa[-1],top,blue,1.5);dots(ax,[top],blue,14)
ax.text(.97,2.05,'connector',fontsize=8,color=blue,ha='left',va='center')
ax.text(3.5,-2.25,'outer rectangle',fontsize=8,color=grey,ha='center',va='bottom',bbox={'fc':'white','ec':'none','pad':.4})
ax.set_title('(b) Subcubic refinement',fontsize=11)
for ax in axes:
    ax.set(xlim=(-.75,6.52),ylim=(-2.55,2.65),aspect='equal');ax.axis('off')
p=Path(__file__).parent
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
