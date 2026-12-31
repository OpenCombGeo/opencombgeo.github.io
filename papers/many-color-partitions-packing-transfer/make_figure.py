"""One period-two packing per color, shown on four adjacent periods."""
from itertools import product,combinations
from math import dist
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
mpl.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
colors=['#175787','#b74725','#007864','#824d89']
shifts=[(.25,.75),(.9375,.3125),(.625,1.25),(1.8125,1.1875)]
cells=[(0,0),(1,0),(0,1),(1,1)]
pairs=[((x+i,y+j),(u+i+.5,v+j+.5),n)
       for i,j in product((0,2),repeat=2)
       for n,((x,y),(u,v)) in enumerate(zip(shifts,cells))]
assert len(set(t for _,t,_ in pairs))==len(set(p for p,_,_ in pairs))==16
assert min(dist(p,q) for (p,_,n),(q,_,m) in combinations(pairs,2) if n==m)==2
assert max(dist(p,t) for p,t,_ in pairs)<.62
fig,axs=plt.subplots(1,3,figsize=(9,3.35))
fig.subplots_adjust(left=.01,right=.99,bottom=.02,top=.88,wspace=.115)
for a,ax in enumerate(axs):
    ax.set(aspect='equal',xlim=(-.05,4.05),ylim=(-.05,4.05))
    ax.axis('off')
    ax.set_title(['Shifted copies','Matching to centers','Grid coloring'][a],size=13,pad=7)
    for p,t,n in pairs:
        if a==2:
            ax.add_patch(Rectangle((t[0]-.5,t[1]-.5),1,1,fc=colors[n],alpha=.28))
        if a==1:
            ax.annotate('',xy=t,xytext=p,arrowprops=dict(arrowstyle='->',color=colors[n],lw=1.5,shrinkA=2,shrinkB=0))
        ax.plot(*(p if a<2 else t),'o',ms=6.5,color=colors[n],zorder=4)
    for j in range(0,5,1 if a else 2):
        opts=dict(lw=.7 if j%2 else 1.15,color='#a3afbf' if j%2 else '#314256',zorder=1)
        ax.plot([0,4],[j,j],**opts)
        ax.plot([j,j],[0,4],**opts)
for fmt in ('pdf','png'):
    fig.savefig('figure-1.'+fmt,dpi=180)
