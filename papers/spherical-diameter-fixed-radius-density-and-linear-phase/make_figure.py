"""Reproduce the exact strict-threshold staircase in the example d=11."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fractions import Fraction
from datetime import datetime, timezone
from pathlib import Path
p=Path(__file__).resolve().parent
m=4
bounds=[Fraction(m+j-1,2*(m+j)) for j in range(m)]+[Fraction(1,2)]
fig,ax=plt.subplots(figsize=(6.1,2.4))
blue='#244d68'
for j in range(m):
    l,r=map(float,bounds[j:j+2]); y=j/m
    ax.plot([l,r],[y,y],color=blue,lw=2.1)
    ax.scatter([l],[y],s=38,facecolor='white',edgecolor=blue,zorder=3,linewidth=1.5)
    ax.scatter([r],[y],s=38,facecolor=blue if j<m-1 else 'white',edgecolor=blue,zorder=3,linewidth=1.5)
ax.set_xticks([float(x) for x in bounds],['$'+str(x.numerator)+'/'+str(x.denominator)+'$' for x in bounds])
ax.set_yticks([0,.25,.5,.75],['$0$','$1/4$','$1/2$','$3/4$'])
ax.set_xlim(float(bounds[0])-.008,.508); ax.set_ylim(-.115,.865)
ax.set_xlabel('$R^2$'); ax.set_ylabel('$L/m$')
ax.grid(axis='y',color='#d8dfe3',lw=.6); ax.spines[['right','top']].set_visible(False)
ax.tick_params(length=3,labelsize=10)
fig.tight_layout(pad=.5)
date=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
