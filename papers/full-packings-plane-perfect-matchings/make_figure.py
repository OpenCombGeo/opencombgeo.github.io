"""Section 2, n=8: exact checks before rendering three of seven rounds."""
import itertools as it
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
m=7
p=[(i,i*i) for i in range(m)]+[(0,-49)]
# Orientations computed before drawing; this affine change has determinant 49.
q=[(67*u-3*(v+49),v-6*u) for u,v in p]
def turn(points,i,j,k):
    (a,b),(c,d),(e,f)=[points[t] for t in (i,j,k)]
    return (c-a)*(f-b)-(d-b)*(e-a)
for a in it.combinations(range(m+1),3):
    assert turn(q,*a)==49*turn(p,*a)!=0
for i in range(m):
    assert all(v-2*i*u+i*i>0 for j,(u,v) in enumerate(p[:-1]) if i!=j)
    assert i*i-49<0
    assert turn(p,0,m,i)>=0 and turn(p,m,6,i)>=0 and turn(p,6,0,i)>=0
R=[]
for i in range(m):
    edges=[(m,i)]+[((i-j)%m,(i+j)%m) for j in range(1,4)]
    assert sorted(sum((list(e) for e in edges),[]))==list(range(8))
    for (a,b),(c,d) in it.combinations(edges,2):
        assert turn(p,a,b,c)*turn(p,a,b,d)>0 or turn(p,c,d,a)*turn(p,c,d,b)>0
    R.append(edges)
assert sorted(tuple(sorted(e)) for r in R for e in r)==list(it.combinations(range(8),2))
fig,axs=plt.subplots(1,3,figsize=(7.1,2.38))
fig.subplots_adjust(0,0,1,1,wspace=.06)
for ax,i in zip(axs,[0,2,4]):
    ax.axis('off');ax.set(xlim=(-178,178),ylim=(-58,15))
    ax.fill(*zip(*q[:7]),facecolor='#e9f1f3',edgecolor='#95aeb7',linewidth=.75)
    for a,b in R[i]:
        ax.plot(*zip(q[a],q[b]),color='#bc491b' if a==m else '#00665e',lw=2)
    for j,(u,v) in enumerate(q):
        ax.plot(u,v,'o',color='#193440',ms=4.4)
        if j!=m: ax.plot([u,u],[v,1.3],lw=.6,color='#889da7',ls=':',zorder=1.5)
        ax.text(u,4 if j!=m else v-4,str(j) if j!=m else '$x$',ha='center',va='center',fontsize=10,color='#142e3d')
    ax.text(0,11,'Round '+str(i),ha='center',va='center',fontsize=11,weight='medium',color='#142e3d')
for ext in ['pdf','png']:
    fig.savefig('figure-1.'+ext,dpi=240,metadata={'CreationDate':None} if ext=='pdf' else {})
