from pathlib import Path
from fractions import Fraction as Q
import datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

p = Path(__file__).resolve().parent
r = Q(8441, 500)
ub = Q(355,113)*r*r/(2*Q(34641,20000))+Q(355,113)*r/2+1
assert r*r == Q(71250481,250000) > 285
assert Q(34641,20000)**2 < 3
assert ub == Q(223894984991,782886600) < 286
print("r² =", r*r, "> 285; Oler upper certificate:", ub, "< 286")

plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans',
                     'svg.hashsalt':'ocg-clique-isodiametric-density'})
fig, ax = plt.subplots(figsize=(7.1,2.4))
L, R = 5, 1
# The two displayed copies touch across the gap.
# Check strict separation within each copy.
pts = [(0,2.6),(2.3,1.0),(5,2.6),(2.3,4.2)]
for i,(x,y) in enumerate(pts):
    for u,w in pts[i+1:]:
        assert (x-u)**2+(y-w)**2 > 4
for shift in (0,L+2*R):
    ax.add_patch(Rectangle((shift,0),L,L,facecolor='#f1f5f9',edgecolor='#64748b',
                           linestyle='--',linewidth=1.2,zorder=1))
    for x,y in pts:
        ax.add_patch(Circle((shift+x,y),R,facecolor='#d9e7f2',edgecolor='#31668f',
                            alpha=.78,lw=1.15,zorder=2))
        ax.plot(shift+x,y,'o',color='#254c68',ms=3,zorder=3)
    ax.text(shift+L/2, L+0.38, 'center cube',ha='center',color='#253748')
ax.annotate('',(L,-.45),(0,-.45),arrowprops={'arrowstyle':'<->','lw':1.1,'color':'#253748'})
ax.text(L/2,-.77,'L',ha='center',va='center',color='#253748')
ax.annotate('',(L+2*R,-.45),(L,-.45),arrowprops={'arrowstyle':'<->','lw':1.1,'color':'#a04b35'})
ax.text(L+R,-.77,'2R',ha='center',va='center',color='#a04b35')
ax.annotate('',(L+2*R,2.6),(L,2.6),arrowprops={'arrowstyle':'<->','lw':1.1,'color':'#a04b35'})
ax.set(xlim=(-1.12,2*L+2*R+1.12),ylim=(-1.05,6.0),aspect='equal')
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
date=datetime.datetime(2026,12,26,tzinfo=datetime.timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
