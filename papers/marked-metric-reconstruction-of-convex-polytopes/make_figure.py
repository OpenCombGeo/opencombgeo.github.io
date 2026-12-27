from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Arc
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1.1,1.]})
ink='#212f38'; teal='#126164'; soft='#e9f2ee'; accent='#a44b2e'
for ax in axs: ax.set_aspect('equal'); ax.axis('off')
a=axs[0]
# Orthographic projection with screen coordinates (x+.26*y, .30*y+.82*z).
project=lambda p:np.array([p[0]+.26*p[1],.30*p[1]+.82*p[2]])
base=np.array([[-1.42,-.45,0],[-.60,-1.23,0],[.88,-1.0,0],[1.27,.51,0],[-.42,1.14,0]])
b=np.array([project(p) for p in base])
top,bot,o=[project(p) for p in ((-.10,.12,1.24),(-.10,.12,-1.24),(-.10,.12,0))]
a.add_patch(Polygon(b,fc=soft,ec=teal,lw=1.15))
a.plot([top[0],bot[0]],[top[1],bot[1]],color=accent,ls=(0,(3,3)),lw=.9,zorder=4)
for i,w in enumerate(b):
 for pole in (top,bot):
  a.plot([w[0],pole[0]],[w[1],pole[1]],color=ink if i not in (4,) else '#91a4a8',ls='--' if i==4 else '-',lw=.83,zorder=2)
a.scatter(*b.T,s=11,c=teal,zorder=5);a.scatter([top[0],bot[0]],[top[1],bot[1]],s=15,c=ink,zorder=5)
a.annotate(r'$M$',top,(6,0),textcoords='offset points');a.annotate(r"$M'$",bot,(5,-6),textcoords='offset points')
a.set(xlim=(-1.8,1.95),ylim=(-1.28,1.35));a.set_title('A face and its reflected mark',fontsize=10)
a=axs[1];t=.58;ep=np.array([np.cos(t),np.sin(t)]);em=np.array([np.cos(t),-np.sin(t)]);O=np.zeros(2);w=np.array([-.62,0.]);Z=1.03*ep
a.add_patch(Polygon([O,1.69*ep,1.69*em],fc=soft,ec='none'))
for e,label,pos in ((ep,r'$e_1$',(3,0)),(em,r'$e_2$',(2,-6))):
 a.plot([0,1.69*e[0]],[0,1.69*e[1]],color=teal,lw=1.4);a.annotate(label,1.64*e,pos,textcoords='offset points',color=teal)
a.plot([w[0],1.45],[0,0],color=ink,lw=.8,ls=(0,(3,3)))
a.plot([w[0],Z[0]],[0,Z[1]],color=accent,lw=1.2)
a.add_patch(Arc((0,0),1.08,1.08,theta1=-t*180/np.pi,theta2=t*180/np.pi,color=teal,lw=.8));a.text(.60,-.18,r'$\theta$',color=teal)
for p,label,off in ((w,r'$w$',(-11,-11)),(O,r'$0$',(-4,-13)),(Z,r'$z$',(-1,5))):
 a.scatter(*p,s=13,c=ink,zorder=5);a.annotate(label,p,off,textcoords='offset points')
a.set(xlim=(-.96,1.9),ylim=(-1.03,1.05));a.set_title('Normal section at a ridge',fontsize=10)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.02,wspace=.22)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(root/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)

