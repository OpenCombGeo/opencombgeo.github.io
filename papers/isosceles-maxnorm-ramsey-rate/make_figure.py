#!/usr/bin/env python3
"""Generate the explanatory fiber-compression figure; no proof computation."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from pathlib import Path

OUT=Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'serif', 'mathtext.fontset': 'cm',
    'font.size': 11, 'axes.titlesize': 11,
    'pdf.fonttype': 42, 'svg.fonttype': 'none'
})
fig, (ax, bx)=plt.subplots(1,2,figsize=(7.1,2.7),gridspec_kw={'width_ratios':[1.1,1]})
teal='#176c63'; ink='#203e45'; muted='#6e8588'; red='#b56b36'
# Panel A. The coordinate y-axis represents the distance between two tails.
for row, name, heads in [(0,r'$y$',(0,1,3,4)),(2,r'$z$',(0,1,2,4))]:
    ax.hlines(row,-.05,4.05,color='#aebebe',lw=1,linestyle='--',zorder=1)
    ax.scatter(range(5),[row]*5, s=22, facecolors='white',edgecolors='#aebebe',zorder=2)
    ax.scatter(heads,[row]*len(heads),s=35,color=muted,zorder=3)
    ax.text(-.31,row,name,ha='right',va='center',color=ink)
# Triangle vertices (y,0),(y,3),(z,1)
ax.plot([0,3,1,0],[0,0,2,0],color=teal,lw=2.1,zorder=4)
ax.scatter([0,3,1],[0,0,2],s=51,color=teal,edgecolors='white',linewidths=.5,zorder=5)
ax.text(1.5,-.2,r'$3$',ha='center',va='top',color=teal)
ax.text(.42,1.05,r'$2$',ha='right',va='center',color=teal)
ax.text(2.1,1.08,r'$2$',ha='left',va='center',color=teal)
ax.annotate('',xy=(4.35,2),xytext=(4.35,0),arrowprops={'arrowstyle':'<->','lw':1.1,'color':ink})
ax.text(4.46,1,r'$2$',ha='left',va='center',color=ink)
ax.text(2,-.68,'head coordinate',ha='center',va='top',fontsize=9,color=muted)
for i in range(5): ax.text(i,-.45,str(i),ha='center',va='top',fontsize=9,color=muted)
ax.set_xlim(-.75,4.8);ax.set_ylim(-.89,2.45);ax.set_aspect('auto');ax.axis('off')
ax.set_title('(a) A forbidden triangle',loc='left',pad=8,color=ink)
# Panel B. Independent label windows and assigned heads.
for i,chosen in enumerate((0,2,4),start=1):
    y=4-i; start=i-1; end=start+2
    bx.add_patch(Rectangle((start-.02,y-.26),2.04,.52,facecolor='#e3f0ed',edgecolor=teal,lw=.9))
    bx.scatter(range(5),[y]*5,s=22,facecolors='white',edgecolors='#b5c3c4',zorder=2)
    bx.scatter(range(start,end+1),[y]*3,s=25,facecolors='#c9dfd9',edgecolors=teal,zorder=3)
    bx.scatter([chosen],[y],s=64,facecolors=red,edgecolors='white',linewidths=.7,zorder=4)
    bx.text(-.27,y,rf'$W_{i}$',ha='right',va='center',color=ink)
for i in range(5): bx.text(i,.48,str(i),ha='center',va='top',fontsize=9,color=muted)
bx.text(2,.27,'head coordinate',ha='center',va='top',fontsize=9,color=muted)
bx.set_xlim(-.9,4.25);bx.set_ylim(.05,3.55);bx.axis('off')
bx.set_title('(b) Ordered windows',loc='left',pad=8,color=ink)
fig.subplots_adjust(left=.06,right=.985,wspace=.31,bottom=.07,top=.88)
fig.savefig(OUT/'figure-1.pdf',bbox_inches='tight',pad_inches=.07,metadata={'Title':'Fiber compression in the maximum norm'})
fig.savefig(OUT/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.07)
plt.close(fig)
