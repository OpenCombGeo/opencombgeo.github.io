from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D

out=Path(__file__).resolve().parent
colors=['#256975','#d08742','#557d45']
fig, axes=plt.subplots(1,2,figsize=(8.0,2.7),gridspec_kw={'width_ratios':[1,1.9]})
a,b=axes
a.set_aspect('equal')
pts=[(0,0),(1,0),(0,1)]
tri=Polygon(pts,closed=True,facecolor='#e8f0f1',edgecolor='#495a60',linewidth=1.5)
a.add_patch(tri)
for j,(x,y) in enumerate(pts):
    a.scatter([x],[y],s=80,color=colors[j],edgecolor='white',linewidth=.75,zorder=3)
    a.text(x-.08 if j!=1 else x+.12,y-.18 if j==0 else y+.03,('0','e₁','e₂')[j],ha='right' if j!=1 else 'left',fontsize=10,color='#283c43')
a.set_xlim(-.48,1.48); a.set_ylim(-.40,1.42); a.axis('off'); a.set_title('One tile $F$',fontsize=12,color='#253a42',pad=8)
b.set_aspect('equal')
for x in range(-4,5):
    for y in range(-2,3):
        if (x+2*y)%3!=0: continue
        if x+1<=4 and y+1<=2:
            b.add_patch(Polygon([(x,y),(x+1,y),(x,y+1)],closed=True,facecolor='#eef3f2',edgecolor='#8ba4a7',linewidth=.85))
for x in range(-4,5):
    for y in range(-2,3):
        j=(x+2*y)%3
        b.scatter([x],[y],s=27,color=colors[j],edgecolor='white',linewidth=.35,zorder=3)
b.set_xlim(-4.4,4.4); b.set_ylim(-2.35,2.35); b.axis('off'); b.set_title('Translates of $F$ indexed by $T$',fontsize=12,color='#253a42',pad=8)
handles=[Line2D([0],[0],marker='o',color='none',markerfacecolor=colors[j],markeredgecolor='none',markersize=7,label=t) for j,t in enumerate(['$T$','$T+e_1$','$T+e_2$'])]
b.legend(handles=handles,loc='lower center',bbox_to_anchor=(.5,-.21),frameon=False,ncol=3,fontsize=9)
fig.subplots_adjust(left=.03,right=.99,top=.88,bottom=.18,wspace=.10)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',bbox_inches='tight',pad_inches=.05,dpi=180)
