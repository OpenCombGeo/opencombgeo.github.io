from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.lines import Line2D

p = Path(__file__).resolve().parent
b = 2/math.sqrt(19)
w = complex(-0.5, math.sqrt(3)/2)
alpha = 5+2*w
fig, ax = plt.subplots(figsize=(6.4,3.8))
ax.set_aspect('equal')
xmax, ymax = 3.15, 2.0
for i in range(-4,5):
    for j in range(-4,5):
        c = b*alpha*(i+j*w)
        if abs(c.real)>xmax+1 or abs(c.imag)>ymax+1:
            continue
        ax.add_patch(Circle((c.real,c.imag),1,facecolor='#e7efef',
                            edgecolor='#376666',linewidth=.8,zorder=1))
        ax.add_patch(Circle((c.real,c.imag),2*b,fill=False,
                            edgecolor='#658181',linestyle='--',linewidth=.7,zorder=2))
for i in range(-15,16):
    for j in range(-15,16):
        z=b*(i+j*w)
        if abs(z.real)<=xmax and abs(z.imag)<=ymax:
            ax.plot(z.real,z.imag,'.',color='#252d2d',markersize=2.7,zorder=3)
for i in range(-4,5):
    for j in range(-4,5):
        c=b*alpha*(i+j*w)
        if abs(c.real)<=xmax and abs(c.imag)<=ymax:
            ax.plot(c.real,c.imag,'o',mfc='#376666',mec='white',mew=.35,ms=4.5,zorder=4)
ax.set_xlim(-xmax,xmax)
ax.set_ylim(-ymax,ymax)
ax.axis('off')
handles=[Line2D([0],[0],color='#376666',lw=1,label='Unit disk'),
         Line2D([0],[0],color='#658181',lw=1,ls='--',label=r'Interior core, radius $2b$'),
         Line2D([0],[0],color='#252d2d',ls='',marker='.',label='Lattice point')]
ax.legend(handles=handles,loc='upper center',bbox_to_anchor=(.5,-.025),
          frameon=False,fontsize=8,ncol=3,handlelength=2.0)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.15)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
