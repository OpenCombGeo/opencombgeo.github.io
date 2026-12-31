"""Generate and check Figure 1: the join on ten vertices."""
from itertools import product,combinations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
T=range(4);B=range(4,7);C=range(7,10)
tree=[(0,1),(1,2),(2,3)]
cross=[edge for parts in combinations((T,B,C),2) for edge in product(*parts)]
edges=tree+cross
assert len(set(edges))==len(edges)==(10**2+10-2)//3==36
assert sum(1 for edge in cross)==33
assert [sum(v in e for e in edges) for v in range(10)]==[7,8,8,7]+[7]*6
assert (len(T)-1)==len(B)==len(C)==3
ink='#132f4d';teal='#00726f';rust='#ad511e'
fig,ax=plt.subplots(figsize=(8,3.05));fig.subplots_adjust(0,0,1,1)
ax.set(xlim=(0,8),ylim=(0,3.05),aspect='equal');ax.axis('off')
def plot(points,full):
 for u,v in (cross if full else [])+tree:
  x,y=zip(points[u],points[v]);dark=(u,v) in tree
  ax.plot(x,y,color=ink if dark else '#8299a8',lw=3.0 if dark else .85,zorder=3 if dark else 1)
 for i,(x,y) in enumerate(points):
  ax.scatter(x,y,s=125,facecolors=ink if i in T else teal if i in B else rust,edgecolors='white',linewidth=1,zorder=4)
def label(x,y,t,col=ink):
 ax.text(x,y,t,ha='center',va='center',fontsize=15,color=col)
plot([(.35,1.19),(1.05,1.86),(2.02,1.86),(2.72,1.19)],False)
label(1.535,2.63,r'$S_{1,1}$')
for x,y,t in [(.35,.8,'D(u)'),(1.05,1.46,'A(0)'),(2.02,1.46,'D(0)'),(2.72,.8,'A(t)')]:label(x,y,'$'+t+'$')
ax.axvline(3.21,.13,.87,color='#c8d1d6',lw=1)
plot([(4.24,2.14),(5.09,2.46),(6.09,2.46),(6.94,2.14),(3.68,1.51),(3.86,.87),(4.57,.32),(7.5,1.51),(7.32,.87),(6.61,.32)],True)
label(5.59,2.82,r'$S_{1,1}$');label(3.65,.36,r'$E_3$',teal);label(7.53,.36,r'$E_3$',rust)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=220)
