"""Illustrate the exact first equality spacing and alternating parity sum.
Additional plotted roots are numerical illustrations, not proof certificates.
"""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import brentq
P=Path(__file__).resolve().parent
h=math.sqrt(3)/2
assert abs(math.hypot(.5,h)-1)<1e-14
fig,(ax,bx)=plt.subplots(1,2,figsize=(8.3,3.8),gridspec_kw={'width_ratios':[1,1.3]})
for y in [0,h]: ax.axhline(y,color='#94a3b8',lw=.8,ls='--')
# The opposing pair of intervals has full width 1/2 on each line.
for y in [0,h]:
 ax.plot([-.25,.25],[y,y],color='#147d7a',lw=5,solid_capstyle='butt');ax.scatter([-.25,.25],[y,y],color='#147d7a',s=14,zorder=3)
ax.plot([-.25,.25],[0,h],color='#b23b26',ls=':',lw=1.5)
ax.text(.03,.44,'distance 1',rotation=60,fontsize=8,color='#b23b26',ha='left')
ax.annotate('',xy=(-.53,h),xytext=(-.53,0),arrowprops={'arrowstyle':'<->','color':'#475569','lw':1.1});ax.text(-.58,h/2,r'$h=\sqrt{3}/2$',rotation=90,ha='center',va='center',fontsize=8)
# Other maximum clique translated away so they are not one clique.
ax.plot([.55,1.55],[0,0],color='#3f6da9',lw=5,solid_capstyle='butt');ax.scatter([.55,1.55],[0,0],color='#3f6da9',s=14,zorder=3)
ax.text(1.05,-.13,'width 1',ha='center',fontsize=8,color='#3f6da9');ax.text(0,h+.1,'width 1/2 each',ha='center',fontsize=8,color='#147d7a')
ax.set_xlim(-.77,1.7);ax.set_ylim(-.3,1.15);ax.set_aspect('equal');ax.set_axis_off();ax.set_title('(a) Two optimal clique types',fontsize=10)

def S(x):
 j=np.arange(1,math.floor(1/x+1e-12)+1);return 1+2*np.sum((-1.)**j*np.sqrt(np.maximum(0,1-(j*x)**2)))
xs=np.linspace(1/7,1.04,3000); ys=np.array([S(x) for x in xs]); bx.plot(xs,ys,color='#147d7a',lw=1.4); bx.axhline(0,color='#94a3b8',lw=.7)
for j in range(1,7):
 a,b=1/(j+1),1/j; z=brentq(S,a,b,xtol=1e-13); assert a<z<b and abs(S(z))<1e-9
 bx.axvline(b,color='#cbd5e1',lw=.6,ls=':');bx.plot(z,0,'o',color='#b23b26',ms=4)
 if j<=3: bx.text(z,.06 if j%2==0 else -.08,f'$h_{{{j}}}$',ha='center',fontsize=8,color='#9e3422')
bx.set_xticks([.2,.333333,.5,1.0],['1/5','1/3','1/2','1']);bx.set_xlim(1/7,1.04);bx.set_ylim(-.88,1.12);bx.set_xlabel('line spacing $h$',fontsize=9);bx.set_ylabel('$S(h)=E(h)-O(h)$',fontsize=9);bx.set_title('(b) One root per reciprocal interval',fontsize=10);bx.tick_params(axis='both',labelsize=8);bx.spines[['right','top']].set_visible(False)
fig.subplots_adjust(left=.01,right=.96,top=.88,bottom=.18,wspace=.2)
fig.savefig(P/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None});fig.savefig(P/'figure-1.png',dpi=180,bbox_inches='tight',metadata={'Software':'OpenCombGeo'})
print('First exact spacing and six illustrative roots checked.')
