"""Reproduce the two explanatory diagrams; no numerical proof is supplied by the figure."""
import datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch

plt.rcParams.update({
    'font.family':'DejaVu Sans','font.size':9,'mathtext.fontset':'dejavusans',
    'pdf.fonttype':42, 'axes.spines.top':False, 'axes.spines.right':False,
    'savefig.facecolor':'white',
})
fig, axes = plt.subplots(1,2,figsize=(8.6,3.0),gridspec_kw={'width_ratios':[1,1.10]})
fig.subplots_adjust(left=.025,right=.985,bottom=.15,top=.88,wspace=.24)
green='#238477'; blue='#345c9e'; orange='#d27a3c'; gray='#7b8795'; purple='#89457b'
def curve(ax,l,r,y,color,label,frac=.52,above=.20,amp=.12,lw=2.2):
    x=np.linspace(l,r,180)
    z=y+amp*np.sin(np.pi*(x-l)/(r-l))
    ax.plot(x,z,c=color,lw=lw,solid_capstyle='round',zorder=3)
    ax.scatter([l,r],[y,y],s=9,c=color,zorder=4)
    tx=l+frac*(r-l);ty=y+amp*np.sin(np.pi*frac)
    ax.text(tx,ty+above,label,fontsize=10,color=color,ha='center',va='bottom',zorder=5)
def arrow(ax,x,y0,y1):
    ax.add_patch(FancyArrowPatch((x,y0),(x,y1),arrowstyle='-|>',mutation_scale=9,linewidth=.9,color=gray,zorder=2))
# Clique source/sink orientation: A,B,C,D all pairwise disjoint; overlap graph A-B-C-A and C-D, no common line.
ax=axes[0]
curve(ax,.1,3.85,.64,green,r'$A$',frac=.19,above=.19)
curve(ax,.85,2.52,1.78,blue,r'$B$',frac=.26)
curve(ax,2.05,5.77,3.05,purple,r'$C$',frac=.62)
curve(ax,4.35,6.35,1.22,orange,r'$D$',frac=.80,above=.20)
arrow(ax,1.58,.85,1.70)
arrow(ax,2.31,1.96,2.96)
arrow(ax,3.05,.84,2.96)
arrow(ax,5.24,1.41,2.96)
ax.set_xlim(-.12,6.58);ax.set_ylim(.15,3.85);ax.set_title('(a) A clique without a common piercing line',fontsize=10,pad=9)
# Nested chain ending in V and other clique members above / disjoint.
ax=axes[1]
curve(ax,.65,4.55,2.05,green,r'$V$',frac=.20,above=.20,amp=.09)
curve(ax,1.52,3.98,1.30,blue,r'$X_2$',frac=.74,above=.14,amp=.07)
curve(ax,2.12,3.43,.57,blue,r'$X_1$',frac=.69,above=.13,amp=.07)
curve(ax,2.82,5.27,3.08,purple,r'$W$',frac=.70,above=.17,amp=.08)
curve(ax,5.08,6.35,1.63,orange,r'$Z$',frac=.72,above=.18,amp=.08)
arrow(ax,2.58,.76,1.22)
arrow(ax,2.58,1.47,1.97)
arrow(ax,3.85,2.19,3.00)
ax.axvline(4.79,ymin=.17,c=gray,ls=(0,(3,3)),lw=.8,zorder=1)
ax.text(4.87,.36,r'$I_V\cap I_Z=\varnothing$',ha='center',va='center',fontsize=8,color='#4a5568')
ax.set_xlim(.08,6.65);ax.set_ylim(.15,3.85);ax.set_title('(b) A nested chain and two clique members',fontsize=10,pad=9)
for ax in axes:
    ax.set_xticks([]);ax.set_yticks([])
    ax.spines[['left','bottom']].set_color('#a0a9b5')
    ax.spines[['left','bottom']].set_linewidth(.7)
    ax.set_xlabel(r'$x$',loc='right',labelpad=1,color='#4a5568')
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':datetime.datetime(2026,12,29,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,29,tzinfo=datetime.timezone.utc)})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
