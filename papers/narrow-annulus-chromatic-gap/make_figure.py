from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Arc
p = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Serif', 'font.size': 9,
    'mathtext.fontset': 'dejavuserif', 'axes.spines.top': False,
    'axes.spines.right': False, 'pdf.fonttype': 42,
})
teal='#116d69'
blue='#36688d'
orange='#a95627'
grey='#626e76'
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.50),gridspec_kw={'width_ratios':[1,1.52]})
# Exact unit chord for r=.70.
r=.70
theta=2*math.asin(1/(2*r))
phi=theta/2
u=np.array([r*math.cos(phi), r*math.sin(phi)])
v=np.array([r*math.cos(phi),-r*math.sin(phi)])
ax.add_patch(Circle((0,0),r,facecolor='#e7f2ef',edgecolor=grey,lw=1))
for w,label,off in [(u,r'$u$', .075),(v,r'$v$',-.09)]:
    ax.plot([0,w[0]],[0,w[1]],color=blue,lw=1.2)
    ax.scatter(*w,s=25,color=blue,zorder=4)
    ax.text(w[0]+.052,w[1]+off,label,color=blue,ha='left',va='center')
ax.plot([u[0],v[0]],[u[1],v[1]],color=orange,lw=1.7)
ax.text(u[0]+.11,0,r'$1$',color=orange,ha='left',va='center')
ax.add_patch(Arc((0,0),.40,.40,theta1=-math.degrees(phi),theta2=math.degrees(phi),ec=teal,lw=1.1))
ax.text(.23,0,r'$\theta$',ha='left',va='center',color=teal)
ax.text(-.06,.02,r'$O$',ha='right',va='bottom',color=grey)
ax.text(.16,.29,r'$r$',color=blue)
ax.text(-.03,-.83,r'$r<1/\sqrt{2},\quad\theta>\pi/2$',ha='center',va='top',color=grey)
ax.set(xlim=(-.87,.94),ylim=(-1.01,.88),aspect='equal'); ax.axis('off')

rr=np.linspace(.5,.704,400)
yy=1/(1-2*rr**2)
crit=1/math.sqrt(2)
bx.plot(rr,yy,lw=1.8,color=teal)
bx.axvline(crit,color=grey,ls='--',lw=1)
bx.scatter([.7],[50],s=28,c=orange,zorder=3)
bx.annotate(r'$B(0.70)=50$',xy=(.7,50),xytext=(.596,47),color=orange,
            arrowprops={'arrowstyle':'->','color':orange,'lw':.85},ha='left',va='center')
bx.set_yscale('log')
bx.set(xlim=(.5,.71),ylim=(1.65,180),xlabel=r'Ball radius $r$',ylabel='Clique upper bound')
bx.set_xticks([.5,.6,.7,crit],['0.50','0.60','0.70',r'$1/\sqrt{2}$'])
bx.get_xticklabels()[-1].set_ha('left')
bx.get_xticklabels()[-2].set_ha('right')
bx.set_yticks([2,5,10,20,50,100],['2','5','10','20','50','100'])
bx.tick_params(length=3,pad=3,labelsize=8)
fig.subplots_adjust(left=.015,right=.96,top=.95,bottom=.22,wspace=.31)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
