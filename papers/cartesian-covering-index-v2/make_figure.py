"""Generate the disk cover and its extremal arc. Requires Matplotlib."""
from pathlib import Path
from math import cos, sin, pi, sqrt
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Arc
plt.rcParams.update({'mathtext.fontset':'stix','font.family':'DejaVu Sans','pdf.fonttype':42})
fig=plt.figure(figsize=(6.3,2.4))
navy,teal,rust='#193658','#00796d','#ad4418'
r=sqrt(3)/2
for i in range(2):
    ax=fig.add_axes([.5*i,0,.5,1])
    ax.set(xlim=(-1.27,1.48),ylim=(-1.12,1.12),aspect='equal')
    ax.axis('off')
    edge=Circle((0,0),1,ec=navy,fc='none',lw=1.35,zorder=3)
    ax.add_patch(edge)
    for j in range(1 if i else 6):
        x,y=r*cos(j*pi/3),r*sin(j*pi/3)
        p=Circle((x,y),.5,ec=teal,fc=(0,.56,.45,.11),lw=1.05)
        if i==0: p.set_clip_path(edge)
        ax.add_patch(p)
        ax.scatter(x,y,c=teal,s=16,zorder=5)
    ax.scatter(0,0,c=rust,s=21,zorder=6)
    if i==0:
        ax.add_patch(Circle((0,0),.5,ec=rust,fc=(.7,.3,.1,.06),lw=1.3))
    else:
        ax.plot([r,0,r],[-.5,0,.5],'--',color=navy,lw=1)
        ax.plot([r,r],[0,.5],color=teal,lw=1)
        ax.add_patch(Arc((0,0),2,2,theta1=-30,theta2=30,color=rust,lw=3,zorder=5))
        ax.text(.565,0,r'$60^\circ$',ha='center',va='center',fontsize=12,color=navy)
        ax.text(.82,.23,r'$\frac{1}{2}$',ha='right',va='center',fontsize=14,color=teal)
for ext in ('pdf','png'):
    fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=240,metadata={'CreationDate':None,'ModDate':None} if ext=='pdf' else {})
