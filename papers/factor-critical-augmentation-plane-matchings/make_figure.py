"""Schematic of the two boundary walks in the equality case."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch
mpl.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
fig,ax=plt.subplots(figsize=(7.1,3.15))
fig.subplots_adjust(left=.01,right=.99,top=.96,bottom=.03)
p={'a':(0,0),'r':(-1.6,1.05),'s':(-1.65,-1.05),
   't':(2.35,.2),'b':(3.35,-1.0),'u':(1.35,1.4),'v':(.2,-1.45)}
blue='#24638c'; red='#b6472f'; dark='#222222'
for x,y in [('a','r'),('a','s'),('b','u'),('b','v')]:
    ax.plot([p[x][0],p[y][0]],[p[x][1],p[y][1]],color=dark,lw=2.2,zorder=3)
ax.plot([p['a'][0],p['t'][0]],[p['a'][1],p['t'][1]],color='#555555',lw=1.6,ls='--',zorder=3)
# Boundary walks on each side of the cut, displaced inward for legibility.
for nodes,color in [([(-1.45,1.04),(.09,.18),(2.12,.36),(1.39,1.22)],blue),
                    ([(-1.48,-1.02),(.12,-.17),(2.37,.02),(3.04,-.9),(.45,-1.3)],red)]:
    path=Path(nodes,[Path.MOVETO]+[Path.LINETO]*(len(nodes)-1))
    ax.add_patch(PathPatch(path,fill=False,color=color,lw=2.0,capstyle='round',joinstyle='round',alpha=.86,zorder=2))
for k,(x,y) in p.items():
    c=blue if k in ('r','u') else red if k in ('s','v') else dark
    ax.plot(x,y,'o',color=c,ms=5 if k=='t' else 7,zorder=4)
    dx,dy={'a':(-.10,.09),'r':(-.16,.16),'s':(-.18,-.21),'t':(.04,.21),'b':(.11,-.19),'u':(-.02,.16),'v':(-.15,-.21)}[k]
    ax.text(x+dx,y+dy,'$'+k+'$',fontsize=14,color=c)
ax.text(1.05,.48,'cut',size=11,color='#555555',ha='center')
ax.set(aspect='equal',xlim=(-2.0,3.8),ylim=(-1.8,1.8))
ax.axis('off')
for fmt in ('pdf','png'):
    fig.savefig('figure-1.'+fmt,dpi=180)
