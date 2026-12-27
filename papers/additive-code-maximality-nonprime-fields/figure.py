"""Schematic of the integer orbit-incidence balancing (not a geometric scale drawing)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(8, 2.6))
ax.set(xlim=(0, 10), ylim=(0, 3.2))
ax.axis('off')
def box(x,y,w,h,fill,edge,title,detail,fs=11):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.05,rounding_size=.07',
                                 facecolor=fill,edgecolor=edge,linewidth=1.2))
    ax.text(x+w/2,y+h-.29,title,ha='center',va='center',color=edge,fontsize=12)
    ax.text(x+w/2,y+.3,detail,ha='center',va='center',color='#233331',fontsize=fs)
def arrow(x1,y1,x2,y2,c):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=12,
                                 linewidth=1.4,color=c,connectionstyle='arc3,rad=0'))
box(.1,1.98,3.8,1.02,'#EAF4F2','#276A64','tangent orbit family',r'$1$ point of $C$, $\theta_m(q)-1$ of $I$')
box(6.1,1.98,3.8,1.02,'#F9EFDA','#956525','supplementary orbit family',r'$\theta_m(q)$ points of $I$')
box(.5,.12,2.7,.98,'#F3F4F4','#626D6D','$D$','incidence $0$')
box(3.65,.12,2.7,.98,'#EAF4F2','#276A64','$C$','final incidence $g$')
box(6.8,.12,2.7,.98,'#EAF4F2','#276A64','$I$','final incidence $g$')
arrow(2.7,1.92,4.62,1.15,'#276A64')
arrow(3.62,1.92,7.36,1.15,'#276A64')
arrow(8.13,1.92,8.13,1.15,'#956525')
ax.text(5.5,1.65,r'$\mathcal{L}_0$',color='#276A64',fontsize=12,ha='center')
ax.text(9.70,1.53,r'$\mathcal{L}_1$',color='#956525',fontsize=12,ha='right')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=230,facecolor='white',bbox_inches='tight',pad_inches=.025)
