"""Finite illustrated part of the exact host from Theorem 2 (D=w=2)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from itertools import combinations, product
from pathlib import Path
import math
P=Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family':'DejaVu Sans','font.size':10,
    'pdf.fonttype':42,'ps.fonttype':42,
    'axes.spines.top':False, 'axes.spines.right':False,
})
fig,(ax,bx)=plt.subplots(1,2,figsize=(8.9,3.3),gridspec_kw={'width_ratios':[.77,1.23]})
colors=['#2b73a6','#c97c33','#41916f']
role_marker=['o','s']
words=[(),(1,),(2,)]
E=[(u,i,u,1-i) for u in words for i in [0]]+[((),i,u,j) for u in words[1:] for i,j in product(range(2),repeat=2)]
# Schematic positions: left panel shows bags and child slots, not the formal drawing.
locs={():complex(0,1.04),(1,):complex(-.8,0),(2,):complex(.8,0)}
for u in words[1:]:
    x,y=locs[u],locs[()]
    ax.plot([x.real,y.real],[x.imag,y.imag],color='#89949b',lw=1.5,zorder=1)
    g=(x+y)/2
    ax.text(g.real+(.08 if u==(2,) else -.08),g.imag+.04,str(u[0]),ha='center',color='#535f66',fontsize=10)
for k,u in enumerate(words):
    c=locs[u]
    ax.add_patch(plt.Circle((c.real,c.imag),.25,ec=colors[k],fc='white',linewidth=2,zorder=3))
    for j in range(2):
        ax.scatter(c.real+(.09 if j else -.09),c.imag,s=37,marker=role_marker[j],color=colors[k],zorder=4,edgecolors='white',linewidth=.6)
    ax.text(c.real,c.imag-.38, r'$u=\varnothing$' if not u else f'$u={u[0]}$',ha='center',fontsize=10)
ax.set(xlim=(-1.12,1.12),ylim=(-.53,1.44),aspect='equal'); ax.axis('off'); ax.set_title('Tree-partition host',weight='medium',pad=10)
# Right panel uses actual numerical coordinates from formula at D=w=2.
beta=2**(1/81)
ps=[complex(beta**(3**(2*i)), beta**(3**(2*i+1))) for i in range(2)]
a=complex(15/17,8/17)
def S(u,p):
    return a**len(u)*p+sum(j*a**k for k,j in enumerate(u))
coords={(u,i):S(u,ps[i]) for u in words for i in range(2)}
for u,i,v,j in E:
    p,q=coords[u,i],coords[v,j]
    if u==v: col=colors[words.index(u)]; lw=2.2
    else: col='#a8b0b4'; lw=1.3
    bx.plot([p.real,q.real],[p.imag,q.imag],color=col,lw=lw,zorder=1,solid_capstyle='round')
for k,u in enumerate(words):
    for i in range(2):
        p=coords[u,i]
        bx.scatter(p.real,p.imag,s=54,marker=role_marker[i],color=colors[k],edgecolors='white',linewidth=.9,zorder=4)
        dr= -.07 if i==0 else .10
        text= (r'$p_'+str(i+1)+'$' if not u else r'$S_'+str(u[0])+r'(p_'+str(i+1)+')$')
        bx.text(p.real+(.01 if i==0 else .02),p.imag+dr,text,ha='center',va='top' if i==0 else 'bottom',fontsize=9,color=colors[k],path_effects=[pe.withStroke(linewidth=2.2,foreground="white")])
bx.set_aspect('equal')
bx.set(xlim=(.76,3.0),ylim=(.83,1.88)); bx.set_title('Common relative isometries',weight='medium',pad=10)
bx.axis('off')
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.9,wspace=.22)
fig.savefig(P/'figure-1.pdf',metadata={'Title':'A tree of two-vertex bags','Author':'','Creator':'Matplotlib'})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Title':'A tree of two-vertex bags'})
