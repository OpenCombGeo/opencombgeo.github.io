from pathlib import Path
import numpy as np
from numpy.polynomial.hermite_e import hermeroots
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent

# Largest consecutive Hermite zeros delimit the displayed open steps.
def largest_zero(m):
    coef = np.zeros(m+1)
    coef[m] = 1.0
    return float(np.max(hermeroots(coef).real))

xmax = 4.25
fig, ax = plt.subplots(figsize=(6.1, 3.35))
m = 2
left = 0.0
colors = ['#7b8888', '#17665c']
while left < xmax:
    right = largest_zero(m)
    if not right > left:
        raise RuntimeError("Hermite interlacing failed")
    x2 = min(xmax,right)
    color = colors[int(m>2)]
    ax.plot([left,x2],[m,m],linewidth=2.8,
            color=color,solid_capstyle='butt',zorder=3)
    # Open endpoints: no claim at a preceding polynomial's zero.
    ax.scatter([left],[m],s=27,facecolor='white',edgecolor=color,
               linewidth=1.2,zorder=4)
    if right <= xmax:
        ax.scatter([right],[m],s=27,facecolor='white',edgecolor=color,
                   linewidth=1.2,zorder=4)
        ax.axvline(right,color='#bac5c1',lw=.8,ls=':',zorder=1)
    # Direct sign check at the interval midpoint.
    tau = (left+x2)/2
    h0,h1 = 1.0,tau
    values = [h0,h1]
    for j in range(1,m):
        values.append(tau*values[-1]-j*values[-2])
    if not (all(v>0 for v in values[:-1]) and values[-1]<0):
        raise RuntimeError("Illustrative interval sign check failed")
    left = right
    m += 1
ax.set_xlim(-.075,xmax)
ax.set_ylim(1.5,m-.35)
ax.set_yticks(range(2,m))
ax.set_xlabel(r'Standardized deficit $\tau$',fontsize=11)
ax.set_ylabel(r'First negative index $m$',fontsize=11)
ax.set_xticks([0,1,2,3,4])
ax.grid(axis='y',color='#dfe6e3',linewidth=.65,zorder=0)
ax.tick_params(labelsize=10,colors='#314846')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
for k in ['left','bottom']:
    ax.spines[k].set_color('#8eaaa3')
ax.annotate('Known degree-two window',xy=(.50,2.0),xytext=(.15,4.0),
            xycoords='data',textcoords='data',fontsize=9.5,
            color=colors[0],
            arrowprops=dict(arrowstyle='->',color=colors[0],lw=1.0))
fig.tight_layout(pad=.5)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=250,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
