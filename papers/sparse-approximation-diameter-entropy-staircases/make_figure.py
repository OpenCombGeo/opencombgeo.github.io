"""Illustrate the exact thresholds from the theorem, not numerical optimization."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime, timezone
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.22,'svg.fonttype':'none'})
blue='#285e7e'; green='#397b5e'
R=7
def E(r): return 1. if r==0 else .5/np.sqrt(r)
fig,axs=plt.subplots(1,2,figsize=(8.25,3.15),layout='constrained')
r=np.arange(1,R+1)
a=axs[0]; a.plot(r,[E(i) for i in r],'-o',color=blue,lw=1.6,ms=4)
a.set(xlabel='Polynomial order $r$',ylabel='Normalized diameter level',title='Exact plateau levels',xticks=r,ylim=(.15,.54))
a.annotate('$1/2$',xy=(1,E(1)),xytext=(1.3,.515),color=blue)
a.annotate('$1/(2\\sqrt{r})$',xy=(3,E(3)),xytext=(3.9,.37),color=blue,arrowprops={'arrowstyle':'-','color':blue,'lw':.8})
a=axs[1]
# Noninteger limits only: open interval endpoints are not assigned a value.
for j in range(R):
 y=E(j); a.plot([j+.025,j+.975],[y,y],color=green,lw=2.2,solid_capstyle='butt')
 a.plot([j,j+1],[y,y],linestyle='none',marker='o',ms=4,markerfacecolor='white',markeredgewidth=1.1,markeredgecolor=green)
a.set(xlabel='$b=k/\\log_2 m$',ylabel='Limiting ball radius',title='Entropy-number limit',xticks=np.arange(0,R+1),ylim=(.12,1.08))
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Exact sparse approximation thresholds'})
