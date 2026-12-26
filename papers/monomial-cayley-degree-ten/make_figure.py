from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

out = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif', 'font.size':12, 'mathtext.fontset':'stix'})
ink='#23343b'; teal='#176a60'; pale='#d9efea'; slate='#768780'
fig, (a,b) = plt.subplots(1,2,figsize=(7.1,3.2),gridspec_kw={'width_ratios':[1,1.35]})
theta=np.arange(5)*2*np.pi/5
x=np.cos(theta);y=np.sin(theta)
a.add_patch(plt.Circle((0,0),1,fill=False,color=slate,ls=(0,(3,3)),lw=1))
for j in range(5):
    a.plot([0,x[j]],[0,y[j]],color=teal,lw=1.35)
    a.scatter([x[j]],[y[j]],color=teal,s=27,zorder=3)
    a.text(1.19*x[j],1.19*y[j],r'$1$' if j==0 else (r'$\zeta$' if j==1 else rf'$\zeta^{j}$'),color=ink,ha='center',va='center',fontsize=14)
a.scatter([0],[0],s=15,color=ink)
a.set(xlim=(-1.42,1.42),ylim=(-1.33,1.33),aspect='equal');a.axis('off')
a.set_title('Cyclotomic directions',fontsize=12,color=ink,pad=6)

b.set_xlim(-.025,1.025);b.set_ylim(-.12,1.10);b.axis('off')
b.set_title('Separation modulo 1',fontsize=12,color=ink,pad=6)
b.plot([0,1],[.55,.55],color=ink,lw=1.1,zorder=2)
b.plot([1/3,2/3],[.55,.55],color=teal,lw=11,solid_capstyle='butt',alpha=.21,zorder=1)
for pt in [0,1/3,2/3,1]:
    b.plot([pt,pt],[.50,.60],color=ink,lw=1,zorder=3)
for pt,lab in [(0,'$0$'),(1/3,r'$\frac{1}{3}$'),(2/3,r'$\frac{2}{3}$'),(1,'$1$')]:
    b.text(pt,.43,lab,ha='center',va='top',color=ink,fontsize=15)
b.scatter([2/5],[.55],color=teal,s=55,zorder=4)
b.text(2/5,.82,r'$u_j\equiv\frac{2}{5}$',color=teal,ha='center',fontsize=15)
b.annotate('',(2/5,.615),(2/5,.8),arrowprops={'arrowstyle':'-','color':teal,'lw':1.0})
b.plot([1/3,7/15],[.19,.19],color=teal,lw=1.4)
for pt in [1/3,7/15]:
    b.plot([pt,pt],[.16,.22],color=teal,lw=1.2)
b.plot([2/5,2/5],[.15,.23],color=teal,lw=1.25)
b.text(.4,.055,r'$\pm\frac{1}{15}$',ha='center',va='top',fontsize=14,color=teal)
b.text(.69,.70,'allowed arc',ha='center',color=teal,fontsize=11)
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.89,wspace=.16)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.12)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.12)
plt.close(fig)
