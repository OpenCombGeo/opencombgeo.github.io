"""Generate the test placements at x=2 in the coordinates (q,t)."""
import os
from pathlib import Path
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'pdf.fonttype':42,'mathtext.fontset':'stix','font.family':'DejaVu Serif'})
navy,sea,rust='#193650','#00766e','#b63a1e'
x,T,h=2,8/5,4/3
fig,axes=plt.subplots(1,4,figsize=(10,2.52))
fig.subplots_adjust(left=.01,right=.99,top=.89,bottom=.07,wspace=.04)
for j,ax in enumerate(axes):
    kite=j<2
    pts=[(0,0),(x/2,T/4),(0,T),(-x/2,T/4)] if kite else [(0,0),(0,T),(-x,T/2)]
    ax.fill(*zip(*pts),ec=navy,fc='#edf3f7',lw=1.6)
    def draw(vertices,color,dash=False):
        ax.plot(*zip(*vertices),ls=(0,(4,2)) if dash else '-',color=color,lw=2.05,
                marker='o',ms=4.2,solid_capstyle='round')
    if j%2==0:
        draw([pts[3],pts[1]] if kite else [(-x,T/2),(0,T/2)],navy)
        draw([(-h/2,T-h),(0,T)],sea)
        draw([(h/2,T-h),(0,T)] if kite else [(0,0),(-h/2,h)],rust,True)
    else:
        z=1 if kite else T-T/(2*x)
        for flip in [False,True]:
            q=0 if kite else -.5
            top,base=(T-z+1,T-z) if flip else (z-1,z)
            draw([(q,top),(q-.5,base),(q+.5,base),(q,top)],rust if flip else sea,flip)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(['Kite: segments','Kite: triangles','Triangle: segments','Triangle: triangles'][j],
                 fontsize=13,pad=6,color=navy)
for ext in ['png','pdf']:
    fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=240)
