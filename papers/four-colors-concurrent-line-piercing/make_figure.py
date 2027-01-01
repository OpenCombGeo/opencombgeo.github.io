"""Half-turn of the initial ray: fixed lines, fixed sector masses, new indices."""
import math, os
from pathlib import Path
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle, FancyArrowPatch
mpl.rcParams.update({'pdf.fonttype':42,'mathtext.fontset':'dejavuserif'})
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(8,4))
fig.subplots_adjust(0,0,1,1)
ax.set(xlim=(-2.33,2.33),ylim=(-1.165,1.165),aspect='equal')
ax.axis('off')
ink='#183440'
colors=['#007875','#2060ad','#b84239','#d58d12']
for j,x in enumerate((-1.22,1.22)):
    def at(a,r): return x+r*math.cos(math.radians(a)),r*math.sin(math.radians(a))
    for k in range(6):
        a=k*60
        ax.add_patch(Wedge((x,0),1,a,a+60,facecolor=['#e0f3f5','#fff0d9'][k%2],edgecolor='none'))
        for m in range(2):
            ax.add_patch(Circle(at(a+18+24*m,.55),.087,fc=colors[2*(k%2)+m],ec='white',lw=1))
        ax.text(*at(a+30,.822),r'$S_{%s}$'%((k+3*j)%6),ha='center',va='center',fontsize=16,color=ink)
    ax.add_patch(Circle((x,0),1,fill=False,ec='#849a9c',lw=1))
    for a in range(0,180,60):
        ax.plot(*zip(at(a,1.085),at(a+180,1.085)),c=ink,lw=1.6)
    ax.add_patch(FancyArrowPatch((x,0),at(180*j,1.11),arrowstyle='-|>',mutation_scale=19,color=ink,lw=2.7,zorder=4))
    ax.add_patch(Circle((x,0),.035,color=ink,zorder=5))
ax.text(0,.28,r'$\pi$',ha='center',fontsize=19,color=ink)
ax.add_patch(FancyArrowPatch((-.153,.117),(.153,.117),connectionstyle='arc3,rad=-0.65',arrowstyle='->',mutation_scale=15,color=ink,lw=1.5))
for ext in ('png','pdf'): fig.savefig(out/('figure-1.'+ext),dpi=210,facecolor='white')
