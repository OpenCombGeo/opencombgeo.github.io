"""Reproduce the exponent-comparison figure (illustrative, not a proof)."""
import math
from decimal import Decimal as D, localcontext
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
p=Path(__file__).resolve().parent
d=2
delta=np.geomspace(.001,.5,1200)
beta=(d-1)/d
j=np.arange(1,80,dtype=float)
c=beta*2.0**(-j)
new=np.max((delta[:,None]-c)/(j-beta+c),axis=1)
# Draw old piecewise choice as separate segments, not crossing discontinuities.
old_pieces=[]
with localcontext() as ctx:
    ctx.prec=60
    prev=D(1)/D(d); eta=D(d-1)/D(d+1)
    while prev < D('.999'):
        de=1-prev; denom=de*eta+2*D(d-1)
        nxt=D(d-1)*(1+prev)/denom
        enxt=de*eta/denom
        lo=max(float(1-nxt),.001); hi=min(float(1-prev),.5)
        if lo<hi:
            xx=np.geomspace(lo,hi,80)
            yy=(1-xx)*float(de*eta/(D(d-1)*(1+prev)))
            old_pieces.append((xx,yy))
        prev,eta=nxt,enxt
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,3.55))
ax.loglog(delta,(2/3)*delta,color='#555555',linewidth=1.5,linestyle=':',label='Known planar upper exponent')
ax.loglog(delta,new,color='#1f6656',linewidth=2.4,label='New explicit lower exponent')
for i,(xx,yy) in enumerate(old_pieces):
    ax.loglog(xx,yy,color='#ab4d13',linewidth=1.6,linestyle='--',label='Earlier displayed lower exponent' if i==0 else None)
ax.set(xlabel=r'$1-\gamma$',ylabel='Exponent',xlim=(.001,.5),ylim=(3e-21,1))
ax.grid(True,which='major',alpha=.25,linewidth=.7)
ax.legend(loc='lower right',frameon=False,fontsize=9)
fig.tight_layout(pad=.8)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','Title':'Spread exponent comparison'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
