"""Draw two exact four-coordinate sign fibers; schematic only."""
import itertools, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig, ax=plt.subplots(figsize=(7.1,3.0)); ax.set_xlim(0,12); ax.set_ylim(0,5); ax.axis('off')
colors=['#157A74','#B5523B']; fill=['#E2F3EF','#FBEFEA']
# Actual projective sign words, first coordinate positive.
words=[(1,)+w for w in itertools.product((1,-1),repeat=3)]
for j, weights in enumerate(((.25,.25,.25,.25),(.6,.2,.1,.1))):
    x0=0.15+6*j
    ax.add_patch(FancyBboxPatch((x0,0.2),5.7,4.55,boxstyle='round,pad=.05,rounding_size=.12',fc='#F7F9F9',ec='#A6B4B5',lw=1))
    ax.text(x0+2.85,4.4,'Equal weights' if j==0 else 'Unequal weights',ha='center',weight='bold',color='#173C42')
    ax.text(x0+2.85,4.03, r'$w=(1/4,1/4,1/4,1/4)$' if j==0 else r'$w=(3/5,1/5,1/10,1/10)$',ha='center')
    groups=[[s for s in words if sum(a<0 for a in s)%2==p] for p in (0,1)]
    pts={}
    for p,g in enumerate(groups):
        cx=x0+1.5+2.7*p
        pos=[(cx-.8,2.95),(cx+.8,2.95),(cx-.8,1.05),(cx+.8,1.05)]
        pts.update(dict(zip(g,pos)))
        if j==0: ax.text(cx,.53,'even parity' if p==0 else 'odd parity',ha='center',fontsize=8,color=colors[p])
    for s,t in itertools.combinations(words,2):
        if abs(sum(w for si,ti,w in zip(s,t,weights) if si!=ti)-.5)<1e-10:
            a,b=pts[s],pts[t]; ax.plot([a[0],b[0]],[a[1],b[1]],color=colors[sum(v<0 for v in s)%2],alpha=.72,lw=1.2,zorder=1)
    for s,(x,y) in pts.items():
        p=sum(v<0 for v in s)%2
        ax.add_patch(Circle((x,y),.39,fc=fill[p] if j==0 else '#FFFFFF',ec=colors[p] if j==0 else '#62777A',lw=1.2,zorder=2))
        ax.text(x,y,''.join('+' if v>0 else '−' for v in s),ha='center',va='center',fontsize=7.6,zorder=3)
    if j==1: ax.text(x0+2.85,.53,'no weighted mismatch of one half',ha='center',fontsize=8,color='#62777A')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
