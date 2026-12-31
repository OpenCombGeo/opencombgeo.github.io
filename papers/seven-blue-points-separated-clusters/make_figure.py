"""Two placements of the Csizmadia–Tóth configuration in its disk coloring."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Polygon
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
fig=plt.figure(figsize=(6.3,2.4))
L=np.array([(2*i+j,np.sqrt(3)*j) for i in range(-4,5) for j in range(-3,4)])
a=2*np.pi*np.arange(7)/7
P=np.vstack(([0,0],.9*np.column_stack((np.cos(a),np.sin(a)))))
for j,C in enumerate([[0,0],[1,1/np.sqrt(3)]]):
    ax=fig.add_axes([.012+.51*j,.015,.466,.97])
    ax.set(aspect='equal',xlim=(-1.72,1.72),ylim=(-1.36,1.36),xticks=[],yticks=[])
    for s in ax.spines.values():s.set(color='#bcccd6',lw=.6)
    for t in L-C:
        ax.add_patch(Circle(t,.5,fc='#f9d6d1',ec='#c44d45',lw=.75,ls=(0,(3,2))))
    red=np.min(np.linalg.norm(P[:,None,:]+C-L,axis=-1),axis=1)<.5
    assert red[0]==(not j) and red.any()
    ax.add_patch(Polygon(P[1:],fill=False,ec='#243c57',lw=1))
    for p,r in zip(P,red):
        ax.plot(*p,marker='o',ms=7.5,mec='white',mew=.85,mfc='#ae201e' if r else '#095da2')
for ext in ['png','pdf']:fig.savefig('figure-1.'+ext,dpi=300)
