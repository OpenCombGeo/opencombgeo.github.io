"""One sheet and the two extremal types at the equal-circle switch."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from math import asin, sin, sqrt, pi
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'font.size':12})
def t(a):
    return asin(sqrt((1+sin(a)**2)/2))
lo,hi=0.,pi/4
assert 2*t(hi)**2 < pi*hi
for i in range(60):
    a=(lo+hi)/2
    if 2*t(a)**2 > pi*a: lo=a
    else: hi=a
r=2*t(a)
fig,axs=plt.subplots(1,3,figsize=(9,3.2))
fig.subplots_adjust(left=.055,right=.977,bottom=.115,top=.855,wspace=.23)
for ax,label in zip(axs,['Sheet','Diamond at the switch','Strip at the switch']):
    ticks=[-pi,0,pi]
    ax.set(xlim=(-pi,pi),ylim=(-pi,pi),xticks=ticks,yticks=ticks)
    ax.set_xticklabels(['−π','0','π']);ax.set_yticklabels(['−π','0','π'])
    ax.set_aspect('equal')
    ax.tick_params(length=0,pad=4,labelsize=10,colors='#405160')
    ax.set_title(label,pad=10,color='#162f42')
    ax.axhline(0,color='#a3afbf',lw=.8,zorder=-2)
    ax.axvline(0,color='#a3afbf',lw=.8,zorder=-2)
    for spine in ax.spines.values():
        spine.set_color('#526375');spine.set_linestyle((0,(4,4)))
theta=np.linspace(0,2*pi,601)
axs[0].fill(np.arcsin(sqrt(.75)*np.cos(theta)),np.arcsin(sqrt(.75)*np.sin(theta)),fc='#c7dcf3',ec='#245987',lw=1.8)
axs[1].fill([r,0,-r,0],[0,r,0,-r],fc='#ade2d7',ec='#09655c',lw=1.8)
axs[2].axvspan(-a,a,color='#ade2d7',lw=0)
for x in [-a,a]:axs[2].axvline(x,color='#09655c',lw=1.8)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180)
