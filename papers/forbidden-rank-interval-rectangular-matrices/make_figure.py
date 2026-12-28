"""Schematic only: the exact proof does not depend on this graphic."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, FancyArrowPatch
import numpy as np
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,3,figsize=(10.2,2.7),layout='constrained')
blue='#245781';teal='#13776b'; gray='#687985';pale='#edf5f8'
def arrow(ax,x,y,x2,y2,**kw):
    ax.add_patch(FancyArrowPatch((x,y),(x2,y2),arrowstyle='-|>',mutation_scale=12,color=gray,lw=1.1,**kw))
for ax,title in zip(axs,[r'(a) Fixed right line $w$',r'(b) Fixed left line $u\notin T$',r'(c) Fixed left line $u\in T$']):
    ax.set(xlim=(0,1),ylim=(0,1));ax.set_aspect('equal'); ax.axis('off');ax.set_title(title,pad=3,fontweight='medium',fontsize=10)
ax=axs[0]
for y,c in [(.72,blue),(.39,teal)]:
    ax.add_patch(FancyBboxPatch((.03,y-.10),.37,.20,boxstyle='round,pad=.02',ec=c,fc=pale,lw=1.2))
    for x,dy in [(0.11,.03),(.22,.03),(.32,.03),(.17,-.05),(.27,-.05)]:
        ax.plot(x,y+dy,'o',c=c,ms=4)
    arrow(ax,.44,y,.77,y)
    ax.plot(.84,y,'o',c=c,ms=8)
ax.text(.23,.94,r'cosets of $T$',ha='center',color=gray)
ax.text(.84,.94,'quotient',ha='center',color=gray)
ax.text(.5,.12,r'$|S+T|/t$ images',ha='center')
for ax,collapse in [(axs[1],False),(axs[2],True)]:
    ys=np.linspace(.78,.32,4)
    for i,y in enumerate(ys):
        ax.plot(.17,y,'o',c=blue,ms=6)
        arrow(ax,.24,y,.75,.55 if collapse else y)
    if collapse:
        ax.plot(.83,.55,'o',c=teal,ms=8)
    else:
        for y in ys: ax.plot(.83,y,'o',c=teal,ms=6)
    ax.text(.17,.94,r'vary $z$',ha='center',color=gray)
    ax.text(.83,.94,'quotient',ha='center',color=gray)
    ax.text(.5,.12,'one image' if collapse else 'injective',ha='center')
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo schematic'})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo schematic'})
