"""The three exterior runs of a subset of nine sites in convex position."""
import os, tempfile
_cache = tempfile.TemporaryDirectory()
os.environ.setdefault('MPLCONFIGDIR', _cache.name)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(5.8,3.55))
theta=np.pi/2-np.arange(9)*2*np.pi/9
p=np.stack((1.6*np.cos(theta),np.sin(theta)),axis=1)
I=[0,3,5,8]
ax.fill(*p[I].T,color='#dbefef')
for j,(a,b) in enumerate([(0,3),(3,5),(5,8)]):
    ax.fill(*p[a:b+1].T,color='#ffe6ca')
    d=p[b]-p[a]
    ax.plot(*np.stack((p[a]-.15*d,p[b]+.15*d)).T,ls='--',lw=1,color='#965120')
ax.plot(*p[list(range(9))+[0]].T,color='#526477',lw=1.3)
ax.plot(*p[I+[0]].T,color='#00696c',lw=2)
for i,(x,y) in enumerate(p):
    col='#00696c' if i in I else '#aa4818'
    ax.scatter(x,y,s=47,color=col,zorder=3,edgecolor='white',linewidth=.75)
    ax.text(1.13*x,1.16*y,str(i+1),ha='center',va='center',color=col,size=13)
ax.text(-.16,.00,'$C$',color='#00696c',ha='center',va='center',size=19)
ax.set(xlim=(-2,2),ylim=(-1.28,1.31),aspect='equal')
ax.axis('off')
fig.subplots_adjust(0,0,1,1)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=220)
