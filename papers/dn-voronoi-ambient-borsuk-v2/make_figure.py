"""Repair of the matching of cube vertices along a four-step path."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7,2.1))
fig.subplots_adjust(left=0,right=1,top=1,bottom=0)
ax.set(xlim=(-.75,4.35),ylim=(-.31,1.65))
ax.axis('off')
base=['0000','1000','1100','1110','1111']
holes={(0,1),(4,0)}
edges=[((j,j%2),(j+1,j%2)) for j in range(4)]
assert set(sum(edges,()))=={(i,s) for i in range(5) for s in range(2)}-holes
for (a,s),(b,t) in edges:
    assert s==t and sum(x!=y for x,y in zip(base[a],base[b]))==1
    ax.plot([a,b],[s,t],c='#087973',lw=3)
for i,u in enumerate(base):
    ax.text(i,1.43,u,ha='center',va='center',color='#17354c',fontsize=13)
    ax.plot([i,i],[0,1],c='#b3c5cd',lw=1,ls=(0,(3,3)),zorder=0)
    for s in [0,1]:
        if (i,s) in holes:
            ax.plot(i,s,'o',color='white',mec='#ad4615',ms=12,mew=1.6)
            ax.plot(i,s,'x',color='#ad4615',ms=9,mew=1.6)
        else:
            ax.plot(i,s,'o',color='#17354c',mec='white',ms=10)
for j,t in enumerate(['−','+']):
    ax.text(-.48,j,t,fontsize=16,color='#17354c',ha='center',va='center')
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=240,metadata={'Software':'OpenCombGeo'})
